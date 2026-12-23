# Pipeline de tradução (EN → pt-BR)

Traduz automaticamente os Markdown em inglês para português do Brasil, usando GitHub Actions, um script Python e a API Free do DeepL.

> **Status:** script e workflow prontos e tradução aprovada em uma amostra. Falta a carga inicial (seção 5) e a publicação na `main`.

## Checklist

- [ ] 1. Criar conta no DeepL API Free
- [ ] 2. Gerar a chave da API
- [ ] 3. Testar a chave localmente
- [ ] 4. Cadastrar a chave como secret no GitHub
- [ ] 5. Fazer a carga inicial, revisar e publicar

## Dependências

| Dependência | Versão | Para que serve |
|---|---|---|
| Conta DeepL **API Free** | - | Tradução, até 500.000 caracteres por mês |
| [uv](https://docs.astral.sh/uv/) | 0.13 ou mais recente | Gerenciar o Python e as dependências |
| Python | 3.14, definido em `.python-version` | Executar o script; o uv instala se faltar |
| [`deepl`](https://pypi.org/project/deepl/) | 2.2.0, fixado no `uv.lock` | Biblioteca oficial do DeepL |
| [`actions/checkout`](https://github.com/actions/checkout) | v7 | Baixar o repositório no runner |
| [`astral-sh/setup-uv`](https://github.com/astral-sh/setup-uv) | v10.4.2 | Instalar o uv no runner |

As dependências Python ficam em `pyproject.toml` e as versões exatas em `uv.lock`; os dois arquivos são versionados. No GitHub Actions, tudo será instalado pela própria pipeline.

## 1. Criar conta no DeepL API Free

1. Acesse <https://www.deepl.com/pro-api#api-pricing>.
2. Escolha o plano **API Free**. A conta comum do tradutor (site ou aplicativo) é outro produto e não serve.
3. Conclua o cadastro e confirme o e-mail, se solicitado.

O DeepL informa que o plano gratuito não exige cartão de crédito.

## 2. Gerar a chave da API

1. Acesse <https://www.deepl.com/your-account/keys>.
2. Clique em **Create key** e dê um nome, por exemplo `kubernetes-certifications`.
3. Copie a chave.

A chave do plano gratuito termina em `:fx`. Se a sua não terminar assim, ela não é do plano Free.

> **Nunca** coloque a chave em um arquivo do repositório, que é público. Se ela vazar, desative-a nessa mesma página e crie outra.

## 3. Testar a chave localmente

Na raiz do repositório, instale as dependências com o [uv](https://docs.astral.sh/uv/). Ele cria o ambiente em `.venv/`, que não é versionado:

```bash
uv sync
```

Informe a chave. O `read -s` evita que ela apareça na tela ou fique no histórico:

```bash
read -s DEEPL_AUTH_KEY && export DEEPL_AUTH_KEY
```

Execute o teste:

```bash
uv run - <<'EOF'
import os
import deepl

client = deepl.DeepLClient(os.environ["DEEPL_AUTH_KEY"])

result = client.translate_text(
    "Run <x>kubectl get pods</x> to list the Pods on the worker node.",
    source_lang="EN",
    target_lang="PT-BR",
    tag_handling="xml",
    ignore_tags=["x"],
)
print(result.text)

usage = client.get_usage()
print(f"Uso: {usage.character.count} de {usage.character.limit} caracteres")
EOF
```

O resultado esperado é a frase em português, com `kubectl get pods` intacto, e o limite de 500.000 caracteres.

## 4. Cadastrar a chave no GitHub

1. No repositório, abra **Settings** > **Secrets and variables** > **Actions**.
2. Na aba **Secrets**, clique em **New repository secret**.
3. Preencha:
   - **Name:** `DEEPL_AUTH_KEY`
   - **Secret:** a chave copiada na seção 2
4. Clique em **Add secret**.

Não é preciso criar um token do GitHub. O commit usará o `GITHUB_TOKEN`, gerado automaticamente a cada execução, com a permissão `contents: write` declarada no workflow.

Se a branch `main` tiver alguma regra de proteção que bloqueie push direto, o commit da pipeline será recusado.

## 5. Carga inicial

A primeira tradução é feita na sua máquina, para você revisar antes de publicar. Na raiz do repositório:

```bash
read -s DEEPL_AUTH_KEY && export DEEPL_AUTH_KEY
export FOLDERS_TRANSLATE='["CKA/cheatsheet", "CKA/learning", "CKA/simulated"]'
uv run scripts/translate_markdown.py
```

Faça o commit das traduções **junto** com a pasta `.translation/`. É ela que evita traduzir e pagar a cota de novo.

## 6. Como a pipeline funciona

O workflow `.github/workflows/translate.yml` roda a cada push na `main` que altere um Markdown original ou o script. Também pode ser iniciado em **Actions** > **Traduzir Markdown** > **Run workflow**, com a opção de informar um único arquivo.

| Etapa | O que faz |
|---|---|
| 1. Checkout | Baixa o estado atual da `main` |
| 2. Testes | Executa os testes do script |
| 3. Traduzir e validar | Compara o hash de cada original, envia ao DeepL só os trechos novos e confere arquivos, comandos, tabelas, títulos e links |
| 4. Commit e push | Publica as traduções. Se a validação falhar, nada é publicado |

As pastas são definidas somente em `FOLDERS_TRANSLATE`, no início do workflow:

```yaml
FOLDERS_TRANSLATE: '["CKA/cheatsheet", "CKA/learning", "CKA/simulated"]'
```

Dois arquivos ajustam a tradução:

- `scripts/translation-terms.txt`: termos que ficam em inglês, um por linha.
- `scripts/translation-overrides.json`: traduções fixas, com prioridade sobre o DeepL. É aqui que se corrige uma tradução ruim. A chave é o texto exato em inglês, sem `#` ou marcador:

  ```json
  { "Check": "Verificar" }
  ```

> A pipeline faz commits na `main`. Execute `git pull` antes do próximo push.

### Nomes dos arquivos

| Original | Tradução |
|---|---|
| `etcd-backup.en.md` | `etcd-backup.pt-BR.md` |
| `k8s.md` | `k8s.pt-BR.md` |

Edite sempre o original em inglês. Alterações feitas à mão em um `*.pt-BR.md` podem ser sobrescritas; para corrigir uma tradução, use o arquivo de traduções fixas.

Os links do `README.md` continuam fixos. A pipeline apenas verifica se eles apontam para arquivos existentes.

## 7. O que é traduzido

| Conteúdo | Traduz? |
|---|---|
| Texto, títulos e tabelas fora de blocos de código | Sim |
| Comentários `#` explicativos dentro de blocos | Sim |
| Linhas com `•` ou `👉` dentro de blocos | Sim |
| Blocos `text` | Sim, preservando nomes de recursos, imagens e caminhos |
| Comandos, YAML, JSON e resultados | **Não** |
| Comandos ou YAML comentados (`# kubectl get pods`) | **Não** |
| Conteúdo de `cat <<EOF` | **Não** |
| Código inline, URLs e variáveis | **Não** |
| Termos técnicos (Pod, Node, taint, control plane) | **Não** |

Texto solto dentro de um bloco `bash`, sem `#` nem marcador, permanece em inglês. Para que ele seja traduzido, coloque `#` no início da linha.

## 8. Consumo da cota

- A carga inicial envia cerca de **149 mil** dos 500 mil caracteres mensais, segundo o próprio script.
- Para ver quanto seria enviado, sem traduzir nem precisar da chave:

  ```bash
  export FOLDERS_TRANSLATE='["CKA/cheatsheet", "CKA/learning", "CKA/simulated"]'
  uv run scripts/translate_markdown.py --dry-run
  ```

- Depois dela, somente os trechos alterados consomem a cota.
- O consumo aparece em <https://www.deepl.com/your-account/usage>.

## 9. Problemas comuns

| Erro | Causa provável | O que fazer |
|---|---|---|
| `403` / `AuthorizationException` | Chave incorreta, desativada ou secret ausente | Refazer as seções 2 e 4 |
| `456` / cota esgotada | Cota mensal esgotada | Aguardar o próximo período e executar de novo; os trechos já traduzidos são aproveitados |
| `429` / `TooManyRequestsException` | Muitas requisições seguidas ou DeepL sobrecarregado | O script já espera e tenta de novo por alguns minutos. Se mesmo assim falhar, execute mais tarde; o progresso fica salvo |
| Push recusado | Regra de proteção na `main` ou falta de `contents: write` | Revisar a regra da branch e as permissões do workflow |

## Referências

- [DeepL: primeiros passos](https://developers.deepl.com/docs/getting-started/quickstart)
- [DeepL: gerenciar chaves](https://developers.deepl.com/docs/getting-started/managing-api-keys)
- [DeepL: limites de uso](https://developers.deepl.com/docs/resources/usage-limits)
- [GitHub: uso de secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)
- [GitHub: `GITHUB_TOKEN`](https://docs.github.com/en/actions/concepts/security/github_token)
