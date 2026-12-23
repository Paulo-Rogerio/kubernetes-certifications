# Design

## Context

Motivação em `proposal.md`; comportamento em `specs/markdown-translation/spec.md`. O que condiciona a abordagem:

- **O texto está dentro dos blocos de código.** No `k8s.md`, ~97% do conteúdo fica em blocos `bash` que misturam explicação, comandos, YAML e resultados. Um tradutor de Markdown comum ignoraria quase tudo ou estragaria os comandos.
- **Medição heurística do `k8s.md`:** ~2.120 comentários explicativos, 230 marcadores, ~150 comentários que lembram comando ou YAML, 3 comentários em heredoc e ~36 frases soltas.
- **Cota:** 500 mil caracteres por mês no DeepL Free. A carga inicial é estimada em 149 mil, então ainda cabem até duas retraduções completas no mesmo mês.
- **Limites do DeepL:** requisição de até 128 KiB. A API não recebe instruções livres como um LLM, portanto as regras precisam estar no script.
- **Repositório:** público, sem workflows e sem proteção na `main` (verificado em 23/12/2026).

## Goals / Non-Goals

**Goals:**

- Garantir por construção, e não por confiança no tradutor, que comandos não mudem.
- Gastar cota apenas com texto novo.
- Permitir trocar o serviço de tradução alterando um único ponto.

**Non-Goals:**

- Suportar outros idiomas ou vários tradutores ao mesmo tempo.
- Interpretar todo o CommonMark: basta cobrir as construções usadas no repositório.
- Detectar frases soltas em blocos `bash`.
- Traduzir comentários no fim de uma linha de comando. A linha inteira é preservada.

## Decisions

### 1. Um job com vários steps

`checkout -> setup-uv -> testes -> traduzir e validar -> commit e push`

Jobs separados não compartilham o workspace e exigiriam artifacts sem benefício. Estrutura:

```text
.github/workflows/translate.yml
scripts/translate_markdown.py
pyproject.toml, uv.lock            dependencias, gerenciadas pelo uv
.python-version                    versao do Python usada pelo uv
scripts/translation-terms.txt     termos protegidos, um por linha
scripts/translation-overrides.json traducoes fixas, texto exato -> traducao
tests/test_translate_markdown.py  unittest, sem rede
.translation/manifest.json        original -> hashes e destino
.translation/cache.json           trecho -> traducao
```

O uv é a ferramenta já usada pelo dono do repositório e substitui `requirements.txt`: o `uv.lock` fixa as versões, e o workflow usa `uv run --locked` para falhar se ele estiver desatualizado. O projeto não é um pacote (`package = false`).

As pastas vêm da variável `FOLDERS_TRANSLATE`, uma lista JSON definida no `env` do workflow e lida para `folders_translate`. O filtro `paths` do Actions não aceita variáveis, então ele observa `**/*.md` (exceto `**/*.pt-BR.md`), `scripts/**` e o próprio workflow. Assim a lista de pastas existe em um só lugar; um Markdown de outra pasta apenas gera uma execução rápida e sem efeito.

### 2. Classificador de linhas próprio

O script percorre o arquivo linha a linha e classifica cada trecho como **traduzível** ou **protegido**. Só os traduzíveis são substituídos, e o restante é copiado como está.

```text
linha
  |
  +-- fora de bloco --> titulo, paragrafo, lista, citacao, celula --> traduz
  |
  +-- dentro de bloco
        +-- heredoc ou shebang ----------------> protege
        +-- # + parece comando ou YAML --------> protege
        +-- # + texto -------------------------> traduz
        +-- marcador (ponto ou seta) ----------> traduz
        +-- bloco text, nao parece comando ----> traduz
        +-- qualquer outra coisa --------------> protege
```

- **"Parece comando ou YAML"** combina uma lista de executáveis conhecidos (`kubectl`, `k`, `etcdctl`, `helm`...) com sintaxe (`chave: valor` em minúsculas, `- chave:`, flags, pipes, caminhos). Rótulos como `NOTE:` e `Backend:` são texto. Em caso de dúvida, protege.
- **Alternativa: parser CommonMark** (`markdown-it-py`). Descartada: não ajuda dentro dos blocos, onde está o problema, e regravar a partir da árvore altera a formatação.
- **Alternativa: upload do `.md` no DeepL.** Descartada: não aplica as regras para comentários dentro dos blocos e impede o cache por trecho.

### 3. Frases quebradas em várias linhas são unidas

Muitos comentários dividem uma frase em duas ou mais linhas, e traduzir cada uma isoladamente prejudica o sentido. Linhas consecutivas do mesmo tipo e indentação são unidas quando a anterior não termina em pontuação final e a seguinte começa com minúscula. O resultado é quebrado novamente com o mesmo prefixo e largura próxima à original.

Por isso o número de linhas pode mudar. A validação compara a **sequência de linhas protegidas**, não a contagem total.

### 4. Elementos literais protegidos com tags XML

Dentro de um trecho, código inline, URLs, variáveis, caminhos, `<placeholders>`, identificadores (com hífen, barra, dígitos ou CamelCase) e termos da lista são envolvidos em `<x>`, com `tag_handling="xml"` e `ignore_tags=["x"]`. O restante é escapado como XML na ida e revertido na volta.

Em blocos `text` há duas regras extras, porque nomes simples não têm formato reconhecível: o valor único de `Campo: valor` e a palavra após `named` ou `called` também são protegidos.

Depois da resposta, o script confere se todos os elementos protegidos voltaram, nas mesmas quantidades. Também desfaz artefatos do DeepL vistos no piloto: letra repetida junto da tag (`DaemonSetss`, `vv1.18`), crases e aspas curvas que não estavam no original. Se faltar algum, ou se restar texto colado a um termo (`Podo`, `clustere`) ou uma frase em laço, o trecho é reenviado uma vez com menos tags: só comandos, caminhos e outros valores literais. Se essa segunda resposta também falhar, ele fica em inglês com um aviso. As respostas danificadas ficam no cache para não serem pagas de novo.

- **Alternativa: glossário do DeepL.** Descartada por ora: criaria um recurso remoto a sincronizar. É a primeira opção se as tags prejudicarem a fluência no piloto.

Palavras isoladas não têm contexto e o DeepL as erra (`Check` virou "Marcar"). As traduções fixas resolvem esses casos e são o meio de corrigir uma frase de forma durável, já que edições no `*.pt-BR.md` são sobrescritas. A comparação é pelo texto exato, sem marcador, e ignora negrito em volta.

### 5. Manifesto para detectar, cache para economizar

- **Manifesto:** para cada original, guarda o hash do conteúdo, o hash da configuração (script e termos) e o destino. Um arquivo é processado se algum hash mudou ou se o destino não existe. Também identifica traduções órfãs que podem ser removidas.
- **Cache:** a chave é o hash do trecho **já com as tags** e o idioma de destino. Mudar a lista de termos invalida apenas os trechos que contêm o termo. Entradas não usadas são removidas ao final de uma execução completa e bem-sucedida.

Uma mudança no script reprocessa todos os arquivos, mas usa o cache e praticamente não consome cota.

- **Alternativa: `git diff` do push.** Descartada: perde mudanças quando uma execução falha.
- **Alternativa: `actions/cache`.** Descartada: expira, e perder o cache custaria uma retradução completa.

### 6. Âncoras por posição do título

As âncoras são calculadas com a regra do GitHub (minúsculas, sem pontuação e emoji, espaços viram hífen, sufixo numérico em repetidos). O título de posição N do original corresponde ao de posição N da tradução, o que gera o mapa `âncora antiga -> nova`. O mapa é calculado para todos os arquivos antes de reescrever links, inclusive entre documentos.

Itens de menu (linhas que são só um link) são enviados sem a marcação do link. Assim usam a mesma entrada de cache do título correspondente e os dois textos ficam iguais.

### 7. Gravar só depois de validar

O script gera tudo em memória, valida e só então grava. Os casos de falha:

| Situação | Publica traduções | Publica cache |
|---|---|---|
| Sucesso | Sim | Sim |
| Erro de validação | Não | Não |
| Cota esgotada | Não | Sim |
| DeepL indisponível ou sobrecarregado | Não | Sim |
| Chave ausente ou inválida | Não | Não |

Ao traduzir um único arquivo, links do `README.md` ou entre documentos cujo destino ainda não foi traduzido geram aviso, e não erro. Sem isso, o piloto seria impossível antes da carga completa.

Na cota esgotada ou na falha do DeepL, o script grava apenas o cache e termina com um código de saída próprio (`3`). O workflow faz o commit do cache e encerra a execução como falha.

O script consulta o uso da conta antes de começar e registra no log quantos caracteres pretende enviar.

### 8. Publicação

- `concurrency` sem cancelamento, para enfileirar execuções.
- Checkout explícito da ponta da `main`: uma execução que esperou na fila não pode usar o SHA antigo do evento.
- Commit com `github-actions[bot]` e `GITHUB_TOKEN`, que não dispara novos workflows. `permissions: contents: write` apenas nesse workflow.
- Se o push for recusado porque a `main` avançou, faz `git pull --rebase` e tenta de novo, sem `--force`. Originais que mudaram nesse meio-tempo são detectados pelo hash na execução seguinte.
- `DEEPL_AUTH_KEY` é exposta somente no step de tradução.

### 9. Chamada ao DeepL isolada

Uma única função recebe uma lista de trechos e devolve as traduções. Os testes a substituem por uma versão falsa, e a troca por outro serviço fica restrita a ela. O parâmetro `context`, que não conta na cota, recebe o título da seção.

Como cada seção gera uma requisição, o script faz uma pausa de 0,5 s entre elas. Se o DeepL responder `429`, espera 15, 30, 60 e 120 s antes de desistir, além das tentativas curtas da própria biblioteca.

### 10. Piloto antes da carga completa

A qualidade do DeepL neste conteúdo ainda não foi testada. O `etcd-backup.en.md` é traduzido e avaliado pelo dono do repositório antes da carga completa e antes de o workflow chegar à `main`. Também se avalia um trecho do `k8s.md`, já que o arquivo do piloto quase não tem comentários em blocos.

## Risks / Trade-offs

- [Qualidade insuficiente do DeepL] → Piloto com aprovação; a alternativa avaliada é a OpenAI paga, restrita à decisão 9.
- [Comentário que é comando ser traduzido] → Na dúvida, protege; testes com linhas reais do `k8s.md`.
- [Comentário explicativo ficar em inglês por excesso de cautela] → Aceito; o relatório da execução lista os comentários protegidos para ajuste da regra.
- [Tags prejudicarem concordância ou ordem das palavras] → Avaliar no piloto; reduzir a lista de termos ou adotar glossário.
- [Cota insuficiente após muitas retraduções] → Cache por trecho e estimativa no log. A opção de ignorar o cache não será oferecida; para refazer um arquivo, basta remover suas entradas.
- [Commits automáticos divergirem do clone local] → Documentar o `git pull` no `pipeline.md`.
- [Cache aumentar o repositório] → Estimado em poucas centenas de KB; entradas sem uso são removidas.

## Migration Plan

1. Corrigir os dois originais.
2. Implementar o script com testes, sem rede.
3. Executar o piloto localmente e obter aprovação.
4. Executar a carga completa localmente, revisar o diff e fazer o commit das traduções com manifesto e cache.
5. Publicar o workflow e confirmar que a primeira execução não gera mudanças.

**Rollback:** desativar o workflow na aba Actions e reverter os commits de tradução. Os originais em inglês não são alterados pela pipeline.
