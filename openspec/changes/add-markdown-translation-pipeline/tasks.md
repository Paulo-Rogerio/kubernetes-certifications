# Tasks

## 1. Preparação

- [x] 1.1 Corrigir `CKA/learning/questions-cka-reforce-content.md` (bloco `text` aberto e fechado) e verificar que o número de cercas do arquivo é par
- [x] 1.2 Corrigir os 3 links de `CKA/cheatsheet/exam-guide.md` para `../learning/k8s.md` e verificar com `grep` que `kubernetes.md` não aparece mais
- [x] 1.3 Criar o projeto uv (`pyproject.toml` com `deepl`, `uv.lock` e `.python-version`) e `scripts/translation-terms.txt` com a lista inicial de termos, e verificar que `uv sync --locked` conclui sem erro

## 2. Seleção de arquivos e classificação

- [x] 2.1 Implementar a leitura de `FOLDERS_TRANSLATE`, a seleção dos originais e os nomes de destino, e verificar com testes os cenários de pasta inexistente, `.en.md`, `.md`, `.pt-BR.md` e conflito de destino
- [x] 2.2 Implementar o classificador para texto fora de blocos (títulos, parágrafos, listas, citações, tabelas) e verificar com testes que remontar o arquivo sem traduzir produz bytes idênticos para todos os Markdown das pastas configuradas
- [x] 2.3 Implementar o classificador dentro de blocos (comentários, marcadores, heredoc, shebang, comandos comentados, blocos `text`) e verificar com testes baseados em linhas reais do `k8s.md` e do `simulated-01.md`
- [x] 2.4 Implementar a união e a quebra de frases em várias linhas e verificar com testes que prefixo e indentação são mantidos
- [x] 2.5 Gerar um relatório dos comentários protegidos do `k8s.md`, revisar os falsos positivos e verificar que nenhum comando conhecido está classificado como traduzível

## 3. Tradução

- [x] 3.1 Implementar a proteção de elementos literais e termos com tags, o escape XML e a restauração, e verificar com testes que incluam `<placeholders>`, `&`, URLs, `Campo: valor` e nomes após `named`
- [x] 3.2 Implementar a chamada isolada ao DeepL com lotes abaixo de 128 KiB, `PT-BR` e contexto, e verificar com um cliente falso a divisão dos lotes e o erro de chave ausente
- [x] 3.3 Implementar o descarte de respostas que percam elementos protegidos e verificar com testes que o trecho é reenviado com menos tags e, se falhar de novo, fica em inglês, gera aviso e não é enviado outra vez
- [x] 3.4 Implementar as traduções fixas (`scripts/translation-overrides.json`) e verificar com testes a prioridade sobre o DeepL, o texto exato e o arquivo inválido

## 4. Atualização incremental

- [x] 4.1 Implementar o manifesto e o cache em `.translation/` e verificar com testes que uma segunda execução sem mudanças faz zero chamadas ao tradutor
- [x] 4.2 Verificar com testes que alterar um parágrafo ou um termo da lista envia somente os trechos afetados
- [x] 4.3 Implementar a remoção de traduções órfãs registradas no manifesto e verificar com testes a renomeação e a preservação de arquivos não gerados pelo sistema

## 5. Links e validação

- [x] 5.1 Implementar o cálculo de âncoras no padrão do GitHub e a reescrita de links, e verificar com testes que incluam emoji, títulos repetidos, `[Menu](#-menu)` e links entre documentos
- [x] 5.2 Implementar a validação de linhas protegidas, títulos, blocos, tabelas e links, inclusive os do `README.md`, e verificar com testes que cada tipo de divergência causa falha com arquivo e motivo
- [x] 5.3 Implementar a gravação somente após a validação, com código de saída `3` e gravação apenas do cache na cota esgotada, e verificar com testes cada linha da tabela da decisão 7 do `design.md`
- [x] 5.4 Implementar a espera e as novas tentativas na sobrecarga do DeepL e verificar com testes que uma falha persistente grava somente o cache e que a execução seguinte continua dele

## 6. Piloto e carga inicial

Requer `DEEPL_AUTH_KEY` no ambiente local (seções 1 a 3 do `pipeline.md`).

- [x] 6.1 Traduzir somente `CKA/learning/etcd-backup.en.md` e um trecho de amostra do `k8s.md`, e verificar que o dono do repositório aprovou a qualidade antes de prosseguir
- [x] 6.2 Ajustar a lista de termos conforme a avaliação e verificar o resultado nos mesmos trechos
- [x] 6.3 Executar a carga completa e verificar que a validação passa, que todos os links pt-BR do `README.md` apontam para arquivos existentes e que o consumo registrado cabe na cota

## 7. Workflow

- [x] 7.1 Criar `.github/workflows/translate.yml` com gatilhos, `concurrency`, permissões, `setup-uv`, testes e execução manual com arquivo opcional, e verificar que o YAML é válido no hook `check-yaml`
- [x] 7.2 Implementar o commit e push com `git pull --rebase` em caso de recusa e o commit apenas do cache na saída `3`, e verificar os dois casos em um repositório local de teste
- [x] 7.3 Atualizar o `pipeline.md` (status, checklist, pastas em `FOLDERS_TRANSLATE`, execução manual e necessidade de `git pull`) e verificar que os comandos documentados funcionam como escritos

## 8. Verificação integrada no GitHub

Requer o secret `DEEPL_AUTH_KEY` cadastrado e autorização do dono do repositório para o push.

- [ ] 8.1 Publicar na `main` e verificar que a primeira execução termina com sucesso e sem criar commit
- [ ] 8.2 Alterar um parágrafo de um original e verificar que só a tradução correspondente muda e que o commit automático não dispara nova execução
- [ ] 8.3 Conferir no GitHub que os menus dos arquivos traduzidos levam às seções corretas e que a chave não aparece nos logs
