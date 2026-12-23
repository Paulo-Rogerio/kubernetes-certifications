# Spec Delta

## Purpose

Manter versões em português do Brasil dos Markdown escritos em inglês, atualizadas automaticamente e sem alterar comandos, manifestos ou resultados de execução.

## ADDED Requirements

### Requirement: Pastas configuráveis
O sistema SHALL traduzir somente os arquivos Markdown contidos, em qualquer nível, nas pastas informadas em uma lista configurável, definida em um único lugar.

#### Scenario: Arquivo em pasta configurada
- **WHEN** a lista contém `CKA/learning` e existe `CKA/learning/k8s.md`
- **THEN** o arquivo é considerado para tradução

#### Scenario: Arquivo fora das pastas
- **WHEN** a lista contém apenas `CKA/cheatsheet`, `CKA/learning` e `CKA/simulated`
- **THEN** `CKA/02-etcd/etcd-manager/cluster/staticPod/README.md` não é traduzido

#### Scenario: Pasta inexistente
- **WHEN** a lista contém uma pasta que não existe no repositório
- **THEN** a execução falha informando o nome da pasta, sem publicar nada

### Requirement: Nome do arquivo traduzido
O sistema SHALL gravar a tradução na mesma pasta do original, com o sufixo `.pt-BR.md`, e MUST NOT tratar arquivos `*.pt-BR.md` como originais.

#### Scenario: Original com sufixo de idioma
- **WHEN** o original é `etcd-backup.en.md`
- **THEN** a tradução é gravada em `etcd-backup.pt-BR.md`

#### Scenario: Original sem sufixo de idioma
- **WHEN** o original é `k8s.md`
- **THEN** a tradução é gravada em `k8s.pt-BR.md`

#### Scenario: Dois originais com o mesmo destino
- **WHEN** existem `guia.md` e `guia.en.md` na mesma pasta
- **THEN** a execução falha informando o conflito, sem publicar nada

### Requirement: Tradução incremental
O sistema SHALL traduzir novamente apenas o que mudou desde a última tradução publicada, independentemente de quantos commits ou execuções com falha ocorreram nesse intervalo.

#### Scenario: Original sem mudanças
- **WHEN** o conteúdo do original e a configuração de tradução não mudaram
- **THEN** nenhum texto desse arquivo é enviado ao serviço de tradução e a tradução não é modificada

#### Scenario: Um parágrafo alterado
- **WHEN** um único parágrafo de `k8s.md` é alterado
- **THEN** somente os trechos afetados são enviados ao serviço de tradução

#### Scenario: Execução anterior falhou
- **WHEN** a execução de um push falhou e um push posterior altera outro arquivo
- **THEN** a nova execução traduz as mudanças dos dois pushes

#### Scenario: Tradução ausente
- **WHEN** o arquivo `*.pt-BR.md` de um original não existe
- **THEN** ele é gerado, mesmo que o original não tenha mudado

### Requirement: Original em inglês como fonte única
O sistema SHALL tratar o arquivo em inglês como fonte da verdade, podendo sobrescrever edições manuais feitas na tradução.

#### Scenario: Tradução editada à mão
- **WHEN** um `*.pt-BR.md` foi editado manualmente e seu original é alterado depois
- **THEN** a tradução é regenerada a partir do original

### Requirement: Remoção de traduções órfãs
O sistema SHALL remover a tradução que ele próprio gerou quando o original correspondente deixar de existir.

#### Scenario: Original renomeado
- **WHEN** `etcd-data.en.md` é renomeado para `etcd-dados.en.md`
- **THEN** `etcd-data.pt-BR.md` é removido e `etcd-dados.pt-BR.md` é criado

#### Scenario: Arquivo não gerado pelo sistema
- **WHEN** existe um `*.pt-BR.md` sem original e que o sistema nunca gerou
- **THEN** o arquivo não é removido

### Requirement: Tradução do texto Markdown
O sistema SHALL traduzir para português do Brasil os títulos, parágrafos, listas, citações e células de tabela fora de blocos de código, preservando a estrutura Markdown.

#### Scenario: Tabela
- **WHEN** o original contém uma tabela
- **THEN** a tradução mantém o mesmo número de linhas, de colunas e a mesma linha separadora

#### Scenario: Elementos literais em um parágrafo
- **WHEN** um parágrafo contém código inline, URL ou variável de ambiente
- **THEN** esses elementos aparecem idênticos na tradução

### Requirement: Preservação de comandos e resultados
O sistema SHALL manter idênticos ao original comandos, YAML, JSON e resultados de execução dentro de blocos de código, sem enviá-los ao serviço de tradução.

#### Scenario: Comando e resultado
- **WHEN** um bloco `bash` contém `kubectl get pods` seguido da tabela de resultado
- **THEN** o comando e o resultado aparecem idênticos na tradução

#### Scenario: Frase solta sem marcador
- **WHEN** um bloco `bash` contém uma frase sem `#`, `•` ou `👉` no início
- **THEN** a frase permanece em inglês

### Requirement: Tradução de comentários e marcadores em blocos
O sistema SHALL traduzir, dentro de blocos de código, as linhas iniciadas por `#` com texto explicativo e as linhas iniciadas por `•` ou `👉`, preservando indentação e marcador.

#### Scenario: Comentário explicativo
- **WHEN** um bloco `bash` contém `# Prevents new Pods from being scheduled`
- **THEN** o texto é traduzido e a linha continua iniciada por `# `

#### Scenario: Comando ou manifesto comentado
- **WHEN** um bloco contém `# k port-forward pod/<pod-name> 8080:80` ou `# - weight: 1`
- **THEN** a linha permanece idêntica

#### Scenario: Conteúdo de heredoc ou shebang
- **WHEN** uma linha iniciada por `#` está dentro de um `cat <<EOF` ou é um shebang
- **THEN** a linha permanece idêntica

#### Scenario: Linha ambígua
- **WHEN** não é possível determinar se um comentário é texto ou comando
- **THEN** a linha permanece idêntica

### Requirement: Tradução de blocos text
O sistema SHALL traduzir as frases dos blocos marcados como `text`, mantendo idênticos os valores literais que o leitor precisa digitar.

#### Scenario: Enunciado de simulado
- **WHEN** um bloco `text` contém `Create a Pod named data-pod using the nginx image that mounts at /usr/share/nginx/html.`
- **THEN** a frase é traduzida e `data-pod`, `nginx` e `/usr/share/nginx/html` permanecem idênticos

#### Scenario: Campo com valor
- **WHEN** um bloco `text` contém `- Storage Class: standard`
- **THEN** o valor `standard` permanece idêntico

#### Scenario: Comando dentro de bloco text
- **WHEN** um bloco `text` contém uma linha que é um comando ou trecho YAML
- **THEN** a linha permanece idêntica

### Requirement: Termos técnicos protegidos
O sistema SHALL manter em inglês os termos de uma lista configurável no repositório.

#### Scenario: Termo da lista
- **WHEN** a lista contém `taint` e o original traz `Add a taint to the node`
- **THEN** a palavra `taint` aparece sem tradução

#### Scenario: Lista alterada
- **WHEN** um termo é adicionado à lista
- **THEN** na próxima execução apenas os trechos que contêm esse termo são enviados novamente ao serviço de tradução

### Requirement: Traduções fixas
O sistema SHALL usar, com prioridade sobre o serviço de tradução, as traduções definidas em um arquivo configurável no repositório para textos exatos, sem enviá-los ao serviço.

#### Scenario: Texto com tradução fixa
- **WHEN** o arquivo define `Check` como `Verificar` e um comentário contém somente `# Check`
- **THEN** a tradução contém `# Verificar` e o texto não é enviado ao serviço de tradução

#### Scenario: Texto que apenas contém a palavra
- **WHEN** o arquivo define `Check` e o original contém `# Check the logs`
- **THEN** a frase é traduzida normalmente pelo serviço de tradução

#### Scenario: Arquivo inválido
- **WHEN** o arquivo não é um JSON válido ou contém uma tradução vazia
- **THEN** a execução falha informando o problema, sem publicar nada

### Requirement: Links válidos na tradução
O sistema SHALL ajustar as âncoras internas aos títulos traduzidos e apontar links entre documentos traduzidos para a versão pt-BR.

#### Scenario: Menu do documento
- **WHEN** o original contém um link de menu para um título do próprio documento
- **THEN** na tradução o link leva ao título traduzido correspondente

#### Scenario: Link para outro documento traduzido
- **WHEN** o original contém um link para `../learning/k8s.md`
- **THEN** na tradução o link aponta para `../learning/k8s.pt-BR.md`

#### Scenario: Imagem ou link externo
- **WHEN** o original referencia uma imagem ou um site externo
- **THEN** o endereço permanece idêntico

### Requirement: Validação antes de publicar
O sistema SHALL validar todas as traduções antes de publicar e MUST NOT publicar nenhuma tradução da execução quando houver erro de validação, informando arquivo e motivo.

#### Scenario: Conteúdo protegido divergente
- **WHEN** um comando, manifesto ou resultado da tradução difere do original
- **THEN** a execução falha e nada é publicado

#### Scenario: Estrutura divergente
- **WHEN** a quantidade de títulos, blocos de código ou linhas de tabela difere do original
- **THEN** a execução falha e nada é publicado

#### Scenario: Link do README sem arquivo
- **WHEN** o `README.md` da raiz aponta para um `*.pt-BR.md` deste repositório que não existe após a tradução
- **THEN** a execução falha informando o link

#### Scenario: Link já quebrado no original
- **WHEN** um link interno já está quebrado no arquivo em inglês
- **THEN** a execução registra um aviso e não falha por esse motivo

### Requirement: Cota esgotada
O sistema SHALL, quando a cota do serviço de tradução se esgotar, encerrar com falha sem publicar traduções e preservar os trechos já traduzidos para a próxima execução.

#### Scenario: Cota acaba durante a tradução
- **WHEN** a cota se esgota após parte dos trechos ter sido traduzida
- **THEN** nenhum `*.pt-BR.md` é publicado e a execução termina com falha explicando a causa

#### Scenario: Retomada
- **WHEN** uma nova execução ocorre após a renovação da cota
- **THEN** os trechos já traduzidos não são enviados novamente

### Requirement: Serviço de tradução indisponível
O sistema SHALL aguardar e tentar novamente quando o serviço de tradução limitar as requisições e, se a falha persistir, encerrar com falha sem publicar traduções, preservando os trechos já traduzidos.

#### Scenario: Sobrecarga temporária
- **WHEN** o serviço recusa uma requisição por excesso de carga e a aceita em uma tentativa seguinte
- **THEN** a execução continua normalmente

#### Scenario: Falha persistente
- **WHEN** o serviço continua falhando após parte dos trechos ter sido traduzida
- **THEN** nenhum `*.pt-BR.md` é publicado e a próxima execução não envia novamente os trechos já traduzidos

### Requirement: Execução automática e manual
O sistema SHALL executar a cada push na `main` que altere arquivos Markdown originais ou a configuração de tradução, e SHALL permitir execução manual com opção de limitar a um arquivo.

#### Scenario: Push com Markdown alterado
- **WHEN** um push na `main` altera `CKA/learning/k8s.md`
- **THEN** a pipeline é executada

#### Scenario: Execução manual de um arquivo
- **WHEN** a execução manual informa `CKA/learning/etcd-backup.en.md`
- **THEN** somente esse arquivo é traduzido

### Requirement: Publicação segura
O sistema SHALL publicar as traduções em um commit na `main`, sem disparar nova execução da pipeline e sem descartar commits feitos por outras pessoas.

#### Scenario: Nada mudou
- **WHEN** a execução não produz diferença em nenhum arquivo
- **THEN** nenhum commit é criado

#### Scenario: Pushes seguidos
- **WHEN** um push ocorre enquanto a pipeline está em execução
- **THEN** a nova execução aguarda a anterior terminar e usa o estado mais recente da `main`

#### Scenario: Main avançou durante a execução
- **WHEN** a `main` recebe commits antes da publicação
- **THEN** o commit de tradução é aplicado sobre eles, sem sobrescrevê-los

### Requirement: Proteção da chave de acesso
O sistema SHALL obter a chave do serviço de tradução do ambiente de execução e MUST NOT gravá-la no repositório nem exibi-la nos logs.

#### Scenario: Chave ausente
- **WHEN** há trechos a traduzir e a chave não está configurada
- **THEN** a execução falha informando o nome da variável esperada, sem publicar nada
