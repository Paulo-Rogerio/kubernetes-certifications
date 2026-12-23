# 🚀 Configuração, atalhos e os primeiros 5 minutos


- [Página inicial](https://github.com/Paulo-Rogerio/kubernetes-certifications)

---

## ⏰ Estatísticas rápidas (CKA v1.35)

| Item | Detalhes |
|------|--------|
| **Duração** | 2 horas |
| **Tarefas** | 15–20 com base no desempenho |
| **Nota de aprovação** | 66% |
| **Versão do Kubernetes** | v1.35 |
| **Resultados** | Enviado por e-mail em até 24 horas |
| **Validade** | 2 anos |
| **Nova tentativa** | 1 repetição gratuita incluída |

---

## ✅ Lista de verificação do ambiente pré-exame

Verifique estes itens no dia anterior ao seu exame:

- [ ] Execute [a verificação do sistema PSI](https://syscheck.bridge.psiexams.com/) na sua máquina de exame
- [ ] Apenas um monitor;  dois monitores **NÃO** são compatíveis
- [ ] Tamanho da tela ≥ 15", resolução de 1080p recomendada
- [ ] É preferível **uma conexão à internet com fio** em vez de Wi-Fi
- [ ] Feche aplicativos que consomem muita largura de banda (Dropbox, BitTorrent, videochamadas)
- [ ] Desative o firewall ou o proxy corporativo (podem bloquear o PSI Secure Browser)
- [ ] Desative a verificação do antivírus durante o período do exame
- [ ] Laptop **conectado à tomada** (a bateria não deve acabar no meio da prova)
- [ ] SE POSSÍVEL, **NÃO** utilize um computador da empresa (as políticas de segurança podem interferir no PSI)
- [ ] **NÃO** utilize uma máquina virtual para fazer o exame
- [ ] Teste o microfone — ele deve estar funcionando antes do início da prova
- [ ] A webcam deve ser móvel (para fazer uma panorâmica da sala durante o check-in)
- [ ] Ter em mãos um documento de identidade válido com foto emitido pelo governo (válido, original e físico)
- [ ] O nome no documento de identificação deve corresponder **exatamente** ao seu nome verificado no portal da LF

### Requisitos da sala
- [ ] Mesa organizada 👉 sem papéis, aparelhos eletrônicos ou outros objetos
- [ ] Paredes livres 👉  sem papéis/impressões (quadros são permitidos)
- [ ] Sala bem iluminada 👉  o fiscal precisa ver seu rosto, suas mãos e sua área de trabalho
- [ ] Espaço privado e silencioso (sem cafeterias, escritórios abertos etc.)
- [ ] Você deve permanecer dentro do enquadramento da câmera durante todo o tempo

---

## 🖥️ Referência rápida da interface de exame

### Atalhos de teclado (Área de Trabalho Remota)

| Ação | Atalho |
|--------|----------|
| **Fechar aba (Chrome)** | Use `Ctrl+Alt+W` (**NÃO** `Ctrl+W`) |
| **Copiar** (Terminal) | `Ctrl+Shift+C` |
| **Colar** (Terminal) | `Ctrl+Shift+V` |
| **Copiar** (outros aplicativos na área de trabalho remota) | `Ctrl+C` |
| **Colar** (outros aplicativos na área de trabalho remota) | `Ctrl+V` |
| **Pesquisar no Firefox** | `Ctrl+F` |
| **Localizar o cursor** | `Ctrl+Alt+K` |
| **Modo INSERT do Vim** | `i` (a tecla INSERT está desativada) |
| **Sair do modo INSERT (Vim)** | `Esc` |


## 🚀 Quais atalhos do navegador preciso saber para a prova do CKA?

Use `Ctrl+Alt+W` para fechar abas (NÃO `Ctrl+W` — isso fecha o terminal).

Copie com `Ctrl+Shift+C` e cole com `Ctrl+Shift+V` no terminal.

## 🚀 Privilégios elevados no Linux

```bash
sudo -i
```

### 🚀 Ferramentas pré-instaladas (em todos os hosts SSH)

> [!IMPORTANT]
> Cada tarefa do exame indica em qual nó você deve trabalhar. Conclua a tarefa nesse nó e, em seguida, use o comando `exit` para voltar à base. **O SSH aninhado não é suportado.**


| Ferramenta | Descrição |
|------|-------------|
| `kubectl` | CLI do Kubernetes |
| `k` | Alias para `kubectl` (com autocompletamento do bash) |
| `do` | Alias para o uso de `--dry-run=client -o yaml`: `k run pod1 --image=nginx $do` |
| `now` | Alias para o uso de `--force --grace-period 0`: `k delete pod x $now` |
| `yq` | Processador YAML |
| `curl` | Solicitações HTTP |
| `wget` | Downloads via HTTP |
| `man` | Páginas de manual |


### Recursos permitidos durante a prova

Você pode abrir **uma aba adicional no navegador** acessando:
- `https://kubernetes.io/docs`
- `https://kubernetes.io/blog`
- `https://helm.sh/docs`

## 📚 Marcadores da documentação do Kubernetes

É permitido apenas uma aba no navegador. Conheça estes caminhos:

| Tópico | Caminho da URL |
|-------|----------|
| Guia rápido do kubectl | `/docs/reference/kubectl/quick-reference/` |
| RBAC | `/docs/reference/access-authn-authz/rbac/` |
| Políticas de rede | `/concepts/services-networking/network-policies/` |
| PersistentVolumes | `/concepts/storage/persistent-volumes/` |
| Agendamento | `/concepts/scheduling-eviction/` |
| Instalação do kubeadm | `/setup/production-environment/tools/kubeadm/install-kubeadm/` |
| Ingress | `/concepts/services-networking/ingress/` |

Use `Ctrl+F` no Firefox para pesquisar em qualquer página da documentação.

Não são permitidos outros sites, anotações ou livros.

## ⚡⚡⚡ Os primeiros 5 minutos da prova ⚡⚡⚡

## 🚀 1) Verifique se o alias e o preenchimento automático estão funcionando (pré-configurados nos nós de exame)

```bash
source <(kubectl completion bash)
complete -F __start_kubectl k
alias k=kubectl
k version
```

```bash
export do="--dry-run=client -o yaml"
# Uso: k run pod1 --image=nginx $do

export now="--force --grace-period 0"
# Execução: k delete pod x $now
```

## 🚀 2) Aprendendo a usar o Vim

Definir a entrada no arquivo **.vimrc**

```bash
cat > ~/.vimrc <<EOF
set tabstop=2
set expandtab
set shiftwidth=2
syntax on
EOF
```

Exemplos:

| Ação | Comando |
| ------ | ------- |
| **Salvar + Sair** | `:wq` |
| **Sair sem salvar** | `:q!` |
| **Copiar linha** | `yy` |
| **Apagar linha** | `dd` |
| **Colar** | `p` |
| **Desfazer** | `u` |
| **Encontrar** | `/` |
| **Substituir** | `:%s/x/y/g` |
| **Identificar** | `>` ou `<`  |
| **Primeira linha** | `gg` |
| **Última linha** | `G` |
| **Selecionar** | `v` |
| **Selecionar linha** | `V` |
| **Selecionar bloco** | `Ctrl+v` |
| **Comentar** | `:s/^/# /` |
| **Descreva** | `:s/# //` |


> 📖 [Aprenda Kubernetes](../learning/k8s.pt-BR.md)

## 🚀 3) Gerenciar contexto

```bash
k config current-context
k config get-contexts
k config use-context <cluster-name>
```

> 📖 [Aprenda Kubernetes](../learning/k8s.pt-BR.md)

## ⚙️ Referência rápida aos comandos imperativos

```bash
# Pods
k run nginx --image=nginx
k run busybox --image=busybox --restart=Never -- sleep 3600
k exec -it busybox -- sh

# Deployments
k create deploy app --image=nginx --replicas=3

# Services
# --targe-port => Porta que o contêiner expõe, definida no Dockerfile da imagem.
# --port       => Porta na qual o serviço ficará à escuta
# --tcp        => <Porta que o service vai escutar>:<Porta que container expoe>
k expose deploy app --port=8080 --target-port=80
k create svc clusterip app --tcp=8080:80

# Depuração
k port-forward svc/app 8181:8080

# ConfigMaps & Secrets
k create configmap cm --from-literal=key=value
k create secret generic sec --from-literal=key=value --from-file=./file

# RBAC
k create role r --verb=get,list --resource=pods
k create rolebinding rb --role=r --user=r
k create clusterrole cr --verb=get,list --resource=pods
k create clusterrolebinding crb --clusterrole=cr --user=r

openssl req -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout /tmp/r.key \
  -out /tmp/r.csr \
  -subj '/CN=r/O=prgs/O=corp' \
  -addext 'subjectAltName = DNS:r.prgs.corp'

cat <<EOF | k apply -f -
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: r-csr
spec:
  request: $(cat /tmp/r.csr | base64 -w 0)
  signerName: kubernetes.io/kube-apiserver-client
  usages:
  - client auth
EOF

k certificate approve r-csr
k get csr
k get csr r-csr -o json | jq -r '.status.certificate' | base64 -d > /tmp/r.crt

k config set-credentials r --client-certificate=/tmp/r.crt --client-key=/tmp/r.key
k config set-context r --cluster kind-prgs --namespace default --user r
k auth can-i get pods --as=r
k auth can-i list pods --as=r
k config get-contexts
k config use-context r
k auth whoami

base64_cert=$(base64 -w 0 <<< $(cat /tmp/r.crt))
base64_key=$(base64 -w 0 <<< $(cat /tmp/r.key))
sed -i "s/client-certificate: \/tmp\/r.crt/client-certificate-data: ${base64_cert}/" ~/.kube/config
sed -i "s/client-key: \/tmp\/r.key/client-key-data: ${base64_key}/" ~/.kube/config

k get clusterrole cr -o yaml

k delete role r
k delete rolebinding rb
k delete clusterrole cr
k delete clusterrolebinding crb

# Escala / Atualização de imagem
k scale deploy app --replicas=5
k set image deploy/app nginx=nginx:1.26

# Gerar YAML sem aplicar
k run nginx --image=nginx $do > pod.yaml
k create deploy app --image=nginx $do > deploy.yaml
```

> 📖 [Aprenda Kubernetes](../learning/k8s.pt-BR.md)

## 🔑 Comandos de uma linha essenciais do kubectl para agilidade

```bash
# Exclusão rápida (sem período de carência)
k delete pod my-pod $now

# Alternar rapidamente entre namespaces
k config set-context --current --namespace=my-namespace

# Alterar o contexto do cluster (necessário para cada tarefa!)
k config use-context <context-name>

# Obter todos os recursos em um namespace
k get all -n my-namespace

# Verificar eventos (ótimo para depuração)
k get events --sort-by='.lastTimestamp' -n my-namespace

# Explicar campos de recursos sem consultar a documentação
k explain pod.spec.containers.livenessProbe
k explain deployment.spec.strategy
k explain networkpolicy.spec

# Verifique o RBAC
k auth can-i create pods --as=<user> -n <ns>

# Verificar as versões da API disponíveis para um recurso
k api-resources | grep ingress
k api-versions | grep networking
```

## 🕐 Estratégia de gerenciamento de tempo

A prova tem duração de 2 **horas** e consiste em 15 a 20 tarefas.

| Estratégia | Detalhes |
|----------|--------|
| **Orçamento por tarefa** | ~6 a 8 minutos, em média |
| **Pular e voltar** | Marque as questões difíceis e volte a elas depois de responder às mais fáceis |
| **Crédito parcial** | Existe — respostas incompletas ainda rendem pontos |
| **Tarefas de alta prioridade** | Faça isso primeiro se estiver confiante |
| **Atualização do cluster** | Demorado — planeje com cuidado |
| **Verifique seu trabalho** | Sempre execute `kubectl get` ou `describe` para confirmar |

### Alocação de tempo por peso do domínio

| Domínio | Peso | Tempo sugerido |
|--------|--------|---------------|
| Solução de problemas | 30% | ~36 min |
| Arquitetura de cluster | 25% | ~30 min |
| Services e redes | 20% | ~24 min |
| Workloads e agendamento | 15% | ~18 min |
| Armazenamento | 10% | ~12 min |

**Abordagem em 3 passagens:**
1. **Primeira rodada (60 min):** Resolva tudo o que puder em menos de 5 min — pule o restante
2. **Segunda etapa (45 min):** Retorne às questões marcadas e utilize a documentação
3. **Reserva (15 min):** Verificação final

---

## 🧠 Erros comuns em provas que devem ser evitados

| Erro | Prevenção |
|---------|-----------|
| namespace incorreto | Sempre verifique o contexto da tarefa; use `-n <namespace>` |
| Contexto incorreto do cluster | Execute `k config use-context <ctx>` antes de cada tarefa |
| Esquecer de digitar `sudo -i` | Sempre eleve os privilégios nos nós de trabalho |
| Não verificar o trabalho | Após cada tarefa, execute `k get` ou `describe` para confirmar |
| Editar o arquivo errado | Verifique novamente os caminhos: `/etc/kubernetes/manifests/` |
| Fechar a aba acidentalmente | Use `Ctrl+Alt+W` — consulte a tabela de atalhos de teclado acima |
| Ficar sem tempo | Pule, marque, volte depois — pontuação parcial é melhor do que nada |
| Tabulações no YAML | Sempre use 2 espaços, nunca tabulações |
| Esquecer de especificar `--restart=Never` | Necessário para pods de uso único: `k run test --image=busybox --restart=Never` |

---

## 📞 Suporte

Caso você tenha alguma dificuldade durante o check-in ou durante a prova:
- Faça login em [trainingsupport.linuxfoundation.org](https://trainingsupport.linuxfoundation.org) com sua conta da LF
- O fiscal pode ajudar com problemas técnicos durante o check-in

[Configuração de atalhos nos primeiros 5 minutos](#-configuração-atalhos-e-os-primeiros-5-minutos)
