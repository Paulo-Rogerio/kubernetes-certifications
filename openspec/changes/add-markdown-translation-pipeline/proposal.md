# Proposal

## Why

O material de estudo é escrito em inglês, e o `README.md` já aponta para versões pt-BR que não existem: todos esses links internos retornam 404. Traduzir e manter as cópias à mão não é viável, pois só o `k8s.md` tem mais de 15 mil linhas e muda com frequência.

## What Changes

- Nova pipeline no GitHub Actions que traduz os Markdown de inglês para pt-BR a cada push na `main`, ou por execução manual, e publica o resultado na própria `main`.
- Novo script Python que recebe a lista de pastas a traduzir e usa a API Free do DeepL.
- Tradução incremental: só trechos novos ou alterados são enviados ao DeepL.
- Tradução seletiva em blocos de código: apenas comentários explicativos, marcadores e blocos `text`. Comandos, YAML e resultados permanecem originais.
- Traduções fixas, em um arquivo editável, para textos que o DeepL não acerta.
- Validação antes de publicar. Se falhar, nenhuma tradução é publicada.
- Novos arquivos `*.pt-BR.md` ao lado dos originais.
- Correções nos originais:
  - `CKA/learning/questions-cka-reforce-content.md`: bloco `bash` que nunca é fechado passa a ser um bloco `text` fechado.
  - `CKA/cheatsheet/exam-guide.md`: 3 links para `../learning/kubernetes.md`, inexistente, passam a apontar para `../learning/k8s.md`.
- `pipeline.md` atualizado para refletir o que foi implementado.

Fora do escopo: traduzir o `README.md` da raiz ou Markdown fora das pastas configuradas, reestruturar o `k8s.md` e resolver a divergência de versão do exame (v1.37 no `README.md`, v1.35 no `exam-guide.md`).

## Capabilities

### New Capabilities

- `markdown-translation`: geração, atualização, validação e publicação automática das versões pt-BR dos Markdown em inglês.

### Modified Capabilities

Nenhuma.

## Impact

- **Código novo:** `.github/workflows/`, `scripts/` e `tests/`, com dependências gerenciadas pelo uv (`pyproject.toml`, `uv.lock`, `.python-version`).
- **Dados novos versionados:** manifesto e cache de tradução em `.translation/`.
- **Dependência externa:** DeepL API Free, com cota de 500 mil caracteres por mês. A carga inicial é estimada em 149 mil.
- **Segredo novo:** `DEEPL_AUTH_KEY` nos secrets do GitHub Actions.
- **Permissão:** o workflow precisa de `contents: write`.
- **Histórico:** a `main` passa a receber commits automáticos, o que exige `git pull` antes do próximo push local.
