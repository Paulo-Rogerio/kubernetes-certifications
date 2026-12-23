#!/usr/bin/env bash

cd $(dirname $0)

source .venv/bin/activate

read -sp "Digite o Token: " DEEPL_AUTH_KEY && export DEEPL_AUTH_KEY
export FOLDERS_TRANSLATE='["CKA/cheatsheet", "CKA/learning", "CKA/simulated"]'

uv sync

# Arquivo específico
# uv run scripts/translate_markdown.py --file CKA/learning/etcd-backup.en.md

# Carga completa
uv run scripts/translate_markdown.py
