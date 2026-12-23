#!/usr/bin/env bash
# Publica o resultado de translate_markdown.py na main.
# Uso: publish_translations.sh <código de saída da tradução>
set -euo pipefail

code="${1:?informe o código de saída da tradução}"

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

if [ "$code" = "3" ]; then
  message="chore: salvar cache de traducao (traducao incompleta)"
  paths=(.translation/cache.json)
else
  message="docs: atualizar traducoes pt-BR"
  # Inclui as traduções removidas; originais nunca entram neste commit.
  paths=(.translation ':(glob)**/*.pt-BR.md')
fi

git ls-files -z --modified --deleted --others --exclude-standard -- "${paths[@]}" |
  xargs -0 --no-run-if-empty git add --all --

if git diff --cached --quiet; then
  echo "Nada a publicar."
  exit 0
fi

git commit --quiet -m "$message"

for attempt in 1 2 3; do
  if git push origin HEAD:main; then
    exit 0
  fi
  echo "Push recusado (tentativa $attempt): aplicando sobre a main atual."
  git pull --rebase --autostash origin main
done

echo "Não foi possível publicar após 3 tentativas." >&2
exit 1
