# 🚀 Menu

- [Arquitetura do Kubernetes – Componentes](#-arquitetura-do-kubernetes--componentes)
- [Arquitetura do Kubernetes – Terminologia](#-arquitetura-do-kubernetes--terminologia)
- [Arquitetura do Kubernetes – Configuração](#-arquitetura-do-kubernetes--configuração)
- [Linha de comando - Contextos](#-linha-de-comando---contextos)
- [Linha de comando - Nodes](#-linha-de-comando---nodes)
- [Linha de comando – Explorando a API](#-linha-de-comando--explorando-a-api)
- [Linha de comando – Rótulos x Anotações](#-linha-de-comando--rótulos-x-anotações)
- [Linha de comando - Charts do Helm](#-linha-de-comando---charts-do-helm)
- [Linha de comando - Kustomize](#-linha-de-comando---kustomize)
- [Criar objeto - Pod / StaticPod](#-criar-objeto---pod--staticpod)
- [Criar objeto - Pod/Contêineres de inicialização](#-criar-objeto---podcontêineres-de-inicialização)
- [Criar objeto - Pod / Prioridade e preempção](#-criar-objeto---pod--prioridade-e-preempção)
- [Criar objeto - Pod / Substituir ponto de entrada](#-criar-objeto---pod--substituir-ponto-de-entrada)
- [Criar objeto - Pod / Pods com vários contêineres](#-criar-objeto---pod--pods-com-vários-contêineres)
- [Criar objeto - Pod / Acessando um Pod sem o kubectl, usando o nsenter](#-criar-objeto---pod--acessando-um-pod-sem-o-kubectl-usando-o-nsenter)
- [Criar objeto - Pod / Ciclo de vida](#-criar-objeto---pod--ciclo-de-vida)
- [Criar objeto - Pod / Depuração com contêineres efêmeros](#-criar-objeto---pod--depuração-com-contêineres-efêmeros)
- [Criar objeto - Namespace](#-criar-objeto---namespace)
- [Criar objeto - Deployment](#-criar-objeto---deployment)
- [Criar objeto - Escalar Deployment](#-criar-objeto---escalar-deployment)
- [Criar objeto - Solicitações de recursos](#-criar-objeto---solicitações-de-recursos)
- [Criar objeto - Limites de recursos](#-criar-objeto---limites-de-recursos)
- [Criar objeto - ReplicaSet](#-criar-objeto---replicaset)
- [Criar objeto - Implementação do ReplicaSet](#-criar-objeto---implementação-do-replicaset)
- [Criar objeto - Rollout maxSurge / maxUnavailable](#-criar-objeto---rollout-maxsurge--maxunavailable)
- [Criar objeto - Sondas de Liveness/Readiness](#-criar-objeto---sondas-de-livenessreadiness)
- [Criar objeto - DaemonSet](#-criar-objeto---daemonset)
- [Criar objeto - StatefulSet](#-criar-objeto---statefulset)
- [Criar objeto - PDB / PodDisruptionBudget](#-criar-objeto---pdb--poddisruptionbudget)
- [Criar objeto - Jobs](#-criar-objeto---jobs)
- [Criar objeto - CronJobs](#-criar-objeto---cronjobs)
- [Criar objeto - Services ClusterIP](#-criar-objeto---services-clusterip)
- [Criar objeto - Services NodePort](#-criar-objeto---services-nodeport)
- [Criar objeto - Services LoadBalancer](#-criar-objeto---services-loadbalancer)
- [Criar objeto - Services ExternalName](#-criar-objeto---services-externalname)
- [Criar objeto - Services Headless Service](#-criar-objeto---services-headless-service)
- [Criar objeto - kubectl proxy](#-criar-objeto---kubectl-proxy)
- [Criar objeto - Controlador de Ingress](#-criar-objeto---controlador-de-ingress)
- [Criar objeto — Ingress: múltiplos caminhos](#-criar-objeto--ingress-múltiplos-caminhos)
- [Criar objeto – Erro 503 do Ingress](#-criar-objeto--erro-503-do-ingress)
- [Criar objeto - TLS do Ingress](#-criar-objeto---tls-do-ingress)
- [Criar objeto - API do Gateway](#-criar-objeto---api-do-gateway)
- [Criar objeto - Service Mesh](#-criar-objeto---service-mesh)
- [Criar objeto - IPVS x iptables](#-criar-objeto---ipvs-x-iptables)
- [Criar objeto - Política de tráfego](#-criar-objeto---política-de-tráfego)
- [Criar objeto - Estratégias de Deployment](#-criar-objeto---estratégias-de-deployment)
- [Criar objeto - Implantar Canary](#-criar-objeto---implantar-canary)
- [Criar objeto - Implantar Blue-Green](#-criar-objeto---implantar-blue-green)
- [Criar objeto – ConfigMap x Secrets](#-criar-objeto--configmap-x-secrets)
- [Criar objeto - ConfigMap](#-criar-objeto---configmap)
- [Criar objeto - ConfigMap, Vhost e Ingress](#-criar-objeto---configmap-vhost-e-ingress)
- [Criar objeto - Secrets](#-criar-objeto---secrets)
- [Criar objeto - PV de armazenamento](#-criar-objeto---pv-de-armazenamento)
- [Criar objeto - Volumes efêmeros de armazenamento local](#-criar-objeto---volumes-efêmeros-de-armazenamento-local)
- [Criar objeto - PVC para armazenamento](#-criar-objeto---pvc-para-armazenamento)
- [Criar objeto - ResourceQuota de PVC de armazenamento](#-criar-objeto---resourcequota-de-pvc-de-armazenamento)
- [Criar objeto - Armazenamento (StorageClass)](#-criar-objeto---armazenamento-storageclass)
- [Criar objeto - Modos de acesso ao armazenamento](#-criar-objeto---modos-de-acesso-ao-armazenamento)
- [Criar objeto - Armazenamento CSIDriver](#-criar-objeto---armazenamento-csidriver)
- [Criar objeto – Armazenamento / Exclusão de política vs. Política de Retain](#-criar-objeto--armazenamento--exclusão-de-política-vs-política-de-retain)
- [Criar objeto - Armazenamento / Política de retenção usando PV e PVC manualmente](#-criar-objeto---armazenamento--política-de-retenção-usando-pv-e-pvc-manualmente)
- [Criar objeto - Armazenamento / Política de retenção usando StorageClass](#-criar-objeto---armazenamento--política-de-retenção-usando-storageclass)
- [Criar objeto - Armazenamento / Recuperar PVC / Anexar PVC a um PV existente](#-criar-objeto---armazenamento--recuperar-pvc--anexar-pvc-a-um-pv-existente)
- [Criar objeto - Armazenamento / Recriar PV e anexar PVC aos dados existentes](#-criar-objeto---armazenamento--recriar-pv-e-anexar-pvc-aos-dados-existentes)
- [Criar objeto - HPA / VPA](#-criar-objeto---hpa--vpa)
- [Criar objeto - CNI](#-criar-objeto---cni)
- [Criar objeto - DNS](#-criar-objeto---dns)
- [Criar objeto - RBAC / CRB / RB](#-criar-objeto---rbac--crb--rb)
- [Criar objeto - RBAC / Criar usuário](#-criar-objeto---rbac--criar-usuário)
- [Criar objeto - RBAC / Criar contexto](#-criar-objeto---rbac--criar-contexto)
- [Criar objeto - RBAC / Configurar autorização](#-criar-objeto---rbac--configurar-autorização)
- [Criar objeto - RBAC / Role ServiceAccount + RoleBindings](#-criar-objeto---rbac--role-serviceaccount--rolebindings)
- [Criar objeto - Rótulos de afinidade / seletor de nós](#-criar-objeto---rótulos-de-afinidade--seletor-de-nós)
- [Criar objeto - Afinidade / Afinidade de nó](#-criar-objeto---afinidade--afinidade-de-nó)
- [Criar objeto - Afinidade / Afinidade de pod](#-criar-objeto---afinidade--afinidade-de-pod)
- [Criar objeto - Afinidade / PodAntiAffinity](#-criar-objeto---afinidade--podantiaffinity)
- [Criar objeto - Afinidade/Tolerations](#-criar-objeto---afinidadetolerations)
- [Criar objeto — Restrições de distribuição da topologia de afinidade/Pod](#-criar-objeto--restrições-de-distribuição-da-topologia-de-afinidadepod)
- [Criar objeto - CRD](#-criar-objeto---crd)
- [Criar objeto - API agregada](#-criar-objeto---api-agregada)
- [Criar objeto - Operador](#-criar-objeto---operador)
- [Segurança do Kubernetes - Métodos de autenticação](#-segurança-do-kubernetes---métodos-de-autenticação)
- [Segurança do Kubernetes - Autorização](#-segurança-do-kubernetes---autorização)
- [Segurança do Kubernetes - RBAC](#-segurança-do-kubernetes---rbac)
- [Segurança do Kubernetes - Controladores de admissão](#-segurança-do-kubernetes---controladores-de-admissão)
- [Segurança do Kubernetes - Contextos de segurança](#-segurança-do-kubernetes---contextos-de-segurança)
- [Segurança do Kubernetes - Políticas de rede](#-segurança-do-kubernetes---políticas-de-rede)
- [Segurança do Kubernetes - Alta Disponibilidade](#-segurança-do-kubernetes---alta-disponibilidade)
- [Atualização do cluster — Ferramentas e melhores práticas](#-atualização-do-cluster--ferramentas-e-melhores-práticas)
- [Atualização do cluster — Control Plane/Masters](#-atualização-do-cluster--control-planemasters)
- [Atualização do cluster — Plano de dados / Trabalhadores](#-atualização-do-cluster--plano-de-dados--trabalhadores)
- [Atualização do cluster – Manutenção nos membros do cluster](#-atualização-do-cluster--manutenção-nos-membros-do-cluster)
- [Dicas - CrashLoopBackOff](#-dicas---crashloopbackoff)
- [Dicas - ImagePullBackOff](#-dicas---imagepullbackoff)
- [Dicas - Node NotReady](#-dicas---node-notready)
- [Explorando a documentação - Kubectl](#-explorando-a-documentação---kubectl)
- [Plug-ins](#-plug-ins)

# 🚀 Arquitetura do Kubernetes – Componentes

![alt text](assets/architecture/kubernetes-architecture.png "kubernetes architecture")

[Menu](#-menu)

# 🚀 Arquitetura do Kubernetes – Terminologia

```bash

👉 Control Plane
# O control plane hospeda vários componentes essenciais, incluindo o servidor de API, o scheduler, os gerenciadores de controladores e um
# sistema de armazenamento responsável por manter o estado persistente do cluster, as configurações dos contêineres e as configurações de
# rede.

👉 Node
# Cada nó do Kubernetes, seja ele um nó do plano de controle (control plane) ou um nó de trabalho (worker), executa três componentes principais:
# - o kubelet
# - kube-proxy
# - um ambiente de execução de contêineres, como o containerd ou o CRI-O.
#
# Observação:
# O serviço Konnectivity, lançado como um recurso beta no Kubernetes v1.18, aumenta a eficiência
# da rede ao separar o tráfego iniciado pelo usuário do tráfego iniciado pelo servidor.
#
# Principais responsabilidades do kubelet:

• Processa PodSpecs: Aceita e interpreta PodSpecs do kube-apiserver.

• Monitora a disponibilidade de recursos: garante que o armazenamento, os Secrets e os ConfigMaps estejam corretamente provisionados antes da implantação.

• Montagem de Volumes: Garante que volumes de armazenamento persistentes ou efêmeros sejam montados no Pod conforme especificado.

• Gerencia Secrets e ConfigMaps: recupera e injeta dados de configuração e segredos de forma segura no ambiente do Pod.

• Comunica-se com o ambiente de execução do contêiner: transmite as instruções necessárias ao mecanismo de execução do contêiner
  (e.g., containerd or CRI-O) to start and manage containers.

👉 Pod
# Um pod consiste em um ou mais contêineres que compartilham um endereço IP, acesso ao armazenamento e um namespace.
# Um Pod pode conter vários contêineres que estão intimamente interligados e precisam compartilhar volumes de armazenamento, rede ou contexto de execução.
# Todos os contêineres em um Pod são iniciados em paralelo, o que significa que a ordem de inicialização deles não é garantida.
# A rede dentro de um Pod também é compartilhada. A cada Pod é atribuído um único endereço IP, que é usado por todos os contêineres dentro dele.
#
# Como ocorre a reserva de IP?
# Assim como em todos os Pods, há também um contêiner de pausa oculto, responsável por reservar o endereço IP do
# Pod e configurar seu namespace de rede antes que os contêineres do aplicativo e do sidecar sejam iniciados.

👉 Servidor de API
# O servidor de API é a principal interface para interagir com o Kubernetes.
# Os usuários podem se comunicar com ele usando o kubectl (um cliente local), desenvolvendo clientes personalizados ou executando comandos curl.
# O kube-apiserver, no control plane, atua como front-end do cluster e único gateway para o etcd, garantindo que todas as alterações passem por ele para manter a consistência.
# Nos nós de worker, o kubelet aplica configurações, gerencia pods e reporta o status ao control plane.
# Ele processa todas as solicitações de API, as valida e configura os dados para objetos de API, como Pods, Services e Deployments.
# Todas as atualizações no etcd passam pelo kube-apiserver, que serializa as solicitações para evitar conflitos.
#
# Por exemplo, se duas solicitações simultâneas tentarem atualizar o mesmo valor, a primeira será
# bem-sucedida, enquanto a segunda receberá um erro HTTP 409 devido a uma incompatibilidade de
# versão.

👉 Kube-Scheduler
# Quando uma solicitação para executar um contêiner é recebida, o kube-scheduler processa a especificação do
# pod (podSpec) e atribui a carga de trabalho a um nó worker adequado. Resumindo: ele escolhe em qual nó o
# Pod será executado.
# O kube-scheduler determina a localização ideal dos Pods nos nós de worker.
# Ela avalia fatores como disponibilidade de recursos (por exemplo, CPU, memória ou volumes de
# armazenamento), rótulos de nós, taints e tolerations, além de restrições de cota, para atribuir Pods aos
# nós.

• Etapa de pontuação

# Assim que o agendador (scheduler) obtém uma lista de nós elegíveis, ele os classifica para determinar o melhor nó para o Pod.
# Cada nó recebe uma pontuação com base na configuração padrão do scheduler ou em políticas personalizadas.

• Plug-ins

# Para implementar a lógica de agendamento nesses pontos de extensão, o Kubernetes utiliza plug-ins.
# Um plug-in oferece um comportamento específico de agendamento (por exemplo, filtrar nós com base na
# disponibilidade de recursos ou classificar nós com base em regras de afinidade).
# Ao ativar ou desativar plug-ins em diferentes pontos de extensão, é possível ajustar com precisão a forma como os Pods são distribuídos entre os nós.

• Perfil

# Um perfil define como o kube-scheduler deve se comportar, especificando quais plug-ins
# são executados em diferentes pontos de extensão no processo de agendamento.
# Cada perfil permite que você personalize o processo de agendamento para cargas de trabalho específicas, ativando, desativando ou ajustando plug-ins.

The modern scheduler is essentially a pipeline of plugins.

Pod
 │
 ▼
QueueSort
 │
 ▼
PreFilter
 │
 ▼
Filter
 │
 ▼
PostFilter
 │
 ▼
PreScore
 │
 ▼
Score
 │
 ▼
Reserve
 │
 ▼
Permit
 │
 ▼
PreBind
 │
 ▼
Bind

• queueSort – Organiza os Pods na fila de agendamento (apenas um plug-in pode estar ativo).

• preFilter – Realiza verificações iniciais nos Pods ou no cluster, podendo marcar os Pods como não agendáveis.

• filter – Elimina os nós que não podem executar um Pod.

Example (Filter stage):

Pod
 │
 ├── NodeResourcesFit
 │       CPU/memory available?
 │
 ├── NodeAffinity
 │       does the node match the affinity rules?
 │
 ├── TaintToleration
 │       does the Pod tolerate the taints?
 │
 └── ...
       │
       ▼
   Eligible node

• postFilter – Lida com casos em que nenhum nó passa pela etapa de filtragem, possibilitando a preempção.

• preScore – Prepara os dados para os nós de pontuação.

• score – Atribui pontuações aos nós para determinar a melhor opção para um Pod.

• reserve – Reserva recursos no nó selecionado antes da vinculação.

• permit – Aprova ou rejeita decisões de agendamento com base em políticas personalizadas.

• preBind – Executa tarefas antes de vincular um Pod a um nó.

• bind – Realiza a vinculação efetiva do Pod ao nó.

• postBind – Executa tarefas após a vinculação de um Pod.

• multiPoint – Permite que os plug-ins operem em vários pontos de extensão para personalização avançada.

apiVersion: kubescheduler.config.k8s.io/v1
kind: KubeSchedulerConfiguration
profiles:
  - schedulerName: default-scheduler
  - schedulerName: custom-scheduler
    plugins:
      preFilter:
        disabled:
        - name: '*'
      filter:
        disabled:
        - name: '*'
      postFilter:
        disabled:
        - name: '*'

profiles:
  - schedulerName: tenant-scheduler
    plugins:
      filter:
        enabled:
          - name: MyCustomFilter
        disabled:
          - name: '*'

kube-scheduler --config=/path/to/scheduler-config.yaml

# Um Pod pode selecionar esse perfil por meio de schedulerName.

apiVersion: v1
kind: Pod
metadata:
  name: teste
spec:
  schedulerName: custom-scheduler
  containers:
    - name: nginx
      image: nginx

# Filtrar

Pod A ── schedulerName: default-scheduler ──> profile default
                                                │
                                                └─ default plugins

Pod B ── schedulerName: custom-scheduler ──> profile custom
                                               │
                                               └─ modified plugins

Default Kubernetes plugins
       ↓
     OFF

MyCustomFilter
       ↓
      ON

# Todos os perfis são executados no mesmo processo do scheduler e compartilham sua infraestrutura.
# Cada Pod indica qual perfil de scheduler deve processá-lo.

👉 Kube-controller-manager
# O kube-controller-manager é um daemon do ciclo de controle central que monitora continuamente o estado do cluster por meio do kube-apiserver.

👉 Kubelet

# Trata-se de um processo do sistema (geralmente gerenciado pelo systemd), e não de um contêiner, responsável por
# receber as especificações do pod, baixar os recursos necessários e coordenar com o ambiente de execução de
# contêineres local (por exemplo, o containerd ou outro mecanismo compatível) para gerenciar a execução do
# contêiner.

👉 Kube-proxy

# Ele atua em conjunto com o plug-in de rede para estabelecer e gerenciar regras de rede, possibilitando a
# comunicação entre contêineres dentro do cluster e facilitando o acesso externo quando necessário.

👉 Operadores

# Os operadores aumentam a capacidade do cluster de lidar com cargas de trabalho complexas de maneira eficiente.
# Elas permitem que você gerencie aplicativos ou recursos com o mesmo modelo declarativo que o Kubernetes aplica aos objetos nativos.
# Eles estendem a API do cluster.
# Um Operador é um controlador personalizado que monitora recursos personalizados (CRDs) e executa ações automaticamente para manter um aplicativo no estado desejado.
# Exemplo:
# Você implantou um novo aplicativo no Kubernetes, mas seus Pods não correspondem ao número de réplicas desejado definido na sua Deployment.
# Qual componente do Kubernetes é responsável por corrigir isso automaticamente?
# R: O controlador de Deployment. Ele gerencia os ReplicaSets, que, por sua vez, gerenciam a criação e o dimensionamento dos Pods com base em um PodSpec compartilhado.

👉 Contêineres de inicialização
# Os contêineres de inicialização são contêineres especializados que são executados até o fim antes que os contêineres principais do aplicativo sejam iniciados.
# Elas têm como objetivo realizar tarefas de configuração ou verificar as condições necessárias para que o aplicativo funcione corretamente.

👉 Services
# Eles oferecem uma maneira estável de expor aplicativos em execução no cluster, seja para outros aplicativos dentro do cluster, seja para usuários externos.
# Cada Service recebe um endereço IP virtual persistente que encaminha o tráfego para os Pods apropriados nos bastidores.
# Essa abstração garante que os clientes não precisem rastrear os endereços IP dos Pods individuais, que estão em constante mudança.

👉 Namespaces e cotas
# Os Namespaces no Kubernetes servem para isolar objetos, visando o controle de recursos e a multilocação.
# Alguns objetos existem no nível do cluster, enquanto outros estão restritos a um único namespace.
# Como os namespaces segmentam os recursos, os Pods devem usar os Services para se comunicarem entre namespaces.
#
# Os Namespaces oferecem uma maneira de organizar recursos dentro de um cluster do Kubernetes, permitindo que você divida um único cluster em clusters virtuais.
# Isso é particularmente útil para ambientes multilocatários ou para separar cargas de trabalho de desenvolvimento, teste e produção.
#
# As cotas de recursos, aplicadas dentro dos namespaces, permitem limitar a quantidade de CPU, memória ou outros recursos que podem
# ser consumidos, garantindo uma alocação justa de recursos e evitando que qualquer carga de trabalho isolada sobrecarregue o
# cluster.
#
# Uma ResourceQuota pode ser aplicada no nível do namespace para definir limites rígidos para vários tipos de
# recursos, incluindo CPU, memória, armazenamento e contagem de objetos (por exemplo, o número de Pods, Services ou
# PersistentVolumeClaims).
# Isso é muito útil para ambientes multilocatários, nos quais são necessárias equidade e isolamento de recursos.

👉 Redes e políticas
# O Kubernetes define os seguintes requisitos-chave de rede para a comunicação entre pods:

• Todos os Pods devem poder se comunicar entre si entre os nós, sem restrições.

• Todos os nós devem ser capazes de se comunicar com todos os Pods do cluster.

• Não deve ser utilizada a tradução de endereços de rede (NAT).

#
# As políticas de rede aumentam ainda mais a segurança e o controle ao definirem regras sobre como os Pods se
# comunicam entre si, permitindo que você restrinja o tráfego com base em rótulos, namespaces ou outros critérios.

• O Cilium é uma plataforma de rede e segurança baseada em eBPF que oferece recursos avançados de rede, segurança e observabilidade.

• O Flannel oferece uma rede overlay simples para conectividade básica entre pods.

• O Calico oferece suporte a políticas de rede robustas e implantações em nuvem híbrida.

• O Multus permite várias interfaces de rede por pod para casos de uso complexos.

| CNI         | Pod-to-Pod Connectivity | NetworkPolicy    | Notes                                                                                |
| ----------- | ----------------------- | ---------------- | ------------------------------------------------------------------------------------ |
| **Cilium**  |  ✅                     | ✅               | eBPF-based implementation with advanced security and observability features.         |
| **Calico**  |  ✅                     | ✅               | One of the most established NetworkPolicy implementations; can use iptables or eBPF. |
| **Flannel** |  ✅                     | ❌ (not native)  | Focused on providing a simple overlay network.                                       |
| **Multus**  | Not a primary CNI       | No               | Meta-plugin: only lets you attach multiple network interfaces to a Pod.              |

👉 StorageClass
# O Kubernetes oferece opções flexíveis de armazenamento para dar suporte a aplicativos com estado.
# O armazenamento persistente é gerenciado por meio de conceitos como Persistent Volumes (PVs) e Persistent Volume
# Claims (PVCs), que permitem que os Pods acessem recursos de armazenamento dinamicamente.

👉 Gerenciador de controladores em nuvem
# O cloud-controller-manager foi introduzido para lidar com tarefas específicas da nuvem, anteriormente gerenciadas pelo
# kube-controller-manager, permitindo uma integração mais rápida com provedores de nuvem externos sem modificar a lógica
# central do Kubernetes.
# Observação:
# Para habilitar o cloud-controller-manager, cada kubelet deve usar o sinalizador --cloud-provider=external.
# O kube-controller-manager inclui vários controladores integrados, e funcionalidades
# adicionais podem ser introduzidas por meio de Definições de Recursos Personalizados
# (CRDs).


👉 ReplicaSet
# O operador padrão e mais completo para gerenciar contêineres é o Deployment, que
# não controla pods diretamente, mas sim gerencia ReplicaSets.
# Um ReplicaSet garante que o número necessário de pods seja mantido, criando-os ou encerrando-os com base no PodSpec.

```

[Menu](#-menu)

# 🚀 Arquitetura do Kubernetes – Configuração

- [Um único nó de control plane](https://github.com/Paulo-Rogerio/kubernetes-certifications/blob/main/CKA/learning/k8s-singleMaster.pt-BR.md)
- [Vários nós de control plane (HA)](https://github.com/Paulo-Rogerio/kubernetes-certifications/blob/main/CKA/learning/k8s-multiMaster.pt-BR.md)

```bash
# Configuração manual (para fins de aprendizado)

apt install -y apt-transport-https tree software-properties-common ca-certificates socat

swapoff -a
modprobe overlay
modprobe br_netfilter

cat << EOF | tee /etc/sysctl.d/kubernetes.conf
net.bridge.bridge-nf-call-ip6tables = 1
net.bridge.bridge-nf-call-iptables = 1
net.ipv4.ip_forward = 1
EOF
sysctl --system

mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
  https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

apt update && apt install -y containerd.io

containerd config default | tee /etc/containerd/config.toml
sed -e 's/SystemdCgroup = false/SystemdCgroup = true/g' -i /etc/containerd/config.toml
systemctl restart containerd

curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.34/deb/Release.key \
| sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg

echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] \
  https://pkgs.k8s.io/core:/stable:/v1.34/deb/ /" \
  | sudo tee /etc/apt/sources.list.d/kubernetes.list

apt update
apt install -y kubeadm=1.34.2-1.1 kubelet=1.34.2-1.1 kubectl=1.34.2-1.1
apt-mark hold kubelet kubeadm kubectl

sed -i "/Environment=/a Environment="KUBELET_EXTRA_ARGS=--node-ip="10.100.100.11" /usr/lib/systemd/system/kubelet.service.d/10-kubeadm.conf
systemctl daemon-reload
systemctl restart kubelet

crictl config runtime-endpoint unix:///run/containerd/containerd.sock
crictl config image-endpoint unix:///run/containerd/containerd.sock

kubeadm config images pull

cat >> /etc/hosts <<EOF
10.100.100.11 master01.k8s.local master01
10.100.100.20 worker01.k8s.local worker01
127.0.0.1 localhost
EOF

cat > kubeadm-config.yaml <<EOF
apiVersion: kubeadm.k8s.io/v1beta4
kind: ClusterConfiguration
kubernetesVersion: 1.34.4
controlPlaneEndpoint: "master01:6443"
networking:
  podSubnet: 10.244.0.0/16
  serviceSubnet: 10.96.0.0/12
EOF

kubeadm init \
--config=kubeadm-config.yaml \
--upload-certs \
--node-name=master01 \
| tee kubeadm-init.out

mkdir -p /root/.kube
cp -i /etc/kubernetes/admin.conf /root/.kube/config
chown $(id -u):$(id -g) /root/.kube/config
less /root/.kube/config

#*************** Salve essas informações para conectar os nós ****************
You can now join any number of control-plane nodes running the following command on each as root:

  kubeadm join master01:6443 --token xqduas.meddzymtzxt5463p \
	--discovery-token-ca-cert-hash sha256:3987a5d6a4a67526867eb23f588904942b59b157f2d91cf05084c372b33bf925 \
	--control-plane --certificate-key 0633f8cc3769bd99775b9fc68ef7f6434e861b74602c5ac383c24af5e9cf585d

Please note that the certificate-key gives access to cluster sensitive data, keep it secret!
As a safeguard, uploaded-certs will be deleted in two hours; If necessary, you can use
"kubeadm init phase upload-certs --upload-certs" to reload certs afterward.

Then you can join any number of worker nodes by running the following on each as root:

kubeadm join master01:6443 --token xqduas.meddzymtzxt5463p \
	--discovery-token-ca-cert-hash sha256:3987a5d6a4a67526867eb23f588904942b59b157f2d91cf05084c372b33bf925

#******************************************************

helm repo add cilium https://helm.cilium.io/
helm repo update
helm search repo -l cilium/cilium
helm template cilium cilium/cilium --version 1.19.5 --namespace kube-system > cilium.yaml

find . -name cilium-cni.yaml
kubectl apply -f ./LFS258/SOLUTIONS/s_03/cilium-cni.yaml
sudo apt install -y bash-completion
source <(kubectl completion bash)
echo "source <(kubectl completion bash)" >> $HOME/.bashrc
bash

kubectl help
kubeadm config print init-defaults
```

[Menu](#-menu)

# 🚀 Linha de comando - Contextos

```bash
k config get-contexts
k config set-context <name-context> --namespace='<namespace>'
k config set-context kubernetes-admin@kubernetes --namespace='metallb-system'
k config set-context kubernetes-admin@kubernetes --namespace=''
k config use-context estagiario

# Aplica-se ao contexto atual
k config set-context --current --namespace=default

# Mostrar qual usuário está autenticado
k auth whoami


# SelfSubjectAccessReview
# Esta API verifica as permissões do usuário solicitante, o que é útil para verificar seu próprio acesso ou delegar tarefas.
k auth can-i get pods

# LocalSubjectAccessReview
# Esta API avalia as permissões de um usuário ou grupo específico dentro de um único namespace, sendo ideal para verificações específicas de namespace.
# Verifique se o usuário r tem permissão para visualizar os pods
k auth can-i get pods --as=r
k auth can-i list pods --as=r

# Para verificar as permissões de outro usuário, como bob, use o sinalizador --as.
kubectl auth can-i create deployments
kubectl auth can-i create deployments --as bob
kubectl auth can-i create deployments --as bob --namespace developer

# SelfSubjectRulesReview
# Esta API lista todas as ações permitidas para um usuário dentro de um namespace especificado, fornecendo uma visão abrangente de suas permissões.
# Listar permissões
kubectl auth can-i --list --namespace dev


# Exibir kubeconfig
kubectl config view

# Mesclar dois arquivos kubeconfig
KUBECONFIG=~/.kube/config:~/.kube/kube_outro_cluster_config kubectl config view --flatten > ~/.kube/kube-merge

# AWS (EKS)
aws eks update-kubeconfig --dry-run --name paulo --region us-east-2

# Kubeconfig
• apiVersion
Specifies the API version used by the configuration. Like all Kubernetes objects, this must be set so the kube-apiserver knows how to interpret the file.

• clusters
Defines cluster connection details, including each cluster’s name, the API server URL (e.g., https://10.128.0.3:6443), and the certificate authority (certificate-authority-data) used to authenticate secure connections.

• contexts
Enables switching between clusters, users, and namespaces. Each context links a cluster, user, and optional namespace (e.g., default).

• current-context
Identifies which context is active. This tells kubectl which cluster and user credentials to use by default, unless you override them in a specific command.

• kind
Specifies the object type being defined, in this case, Config. This field is required for all Kubernetes configuration objects.

• preferences
Stores optional client-side settings for kubectl (for example, output formatting or colorization). This field is currently unused in most setups but reserved for future enhancements.

• users
Defines user credentials. These may include a client certificate and key, a token, or a username/password combination. Token and username/password are mutually exclusive. These can be configured via the kubectl config set-credentials command.

```
[Menu](#-menu)

# 🚀 Linha de comando - Nodes

```bash
k get nodes

# IPs dos Nodes
k get nodes -o wide

# Manifestos de Nodes (YAML)
k get nodes -o yaml

# Requer o Metrics Server.
# Com o MetalLB implantado, você pode usar o ExternalIP
k top nodes

helm repo add metrics-server https://kubernetes-sigs.github.io/metrics-server/
helm repo update
helm upgrade \
  --install \
  --namespace kube-system \
  --create-namespace metrics-server metrics-server/metrics-server \
  --set-string args[0]=--kubelet-insecure-tls \
  --set-string args[1]="--kubelet-preferred-address-types=InternalIP\,Hostname\,ExternalIP"

# Definir um rótulo
nodes=$(k get nodes --no-headers | awk '$3 == "<none>" {print $1}')
for i in ${nodes[@]}
do
  k label node ${i} node-role.kubernetes.io/worker=""
done

# Interromper o agendamento de novos Pods no worker (cordon) e, em seguida, permitir novamente (uncordon)
k cordon worker01
k uncordon worker01
```
[Menu](#-menu)

# 🚀 Linha de comando – Explorando a API

```bash
# Nível máximo de detalhamento
k get pods -A -v9

# Visualizando os certificados
k config view --raw -o jsonpath='{.users[?(@.name=="kind-prgs")].user.client-certificate-data}' \
| base64 -d \
| openssl x509 -text -noout

# Extraição de certificados
base64 -d <<< $(k config view --raw -o jsonpath='{.users[?(@.name=="kind-prgs")].user.client-key-data}') > prgs.key

base64 -d <<< $(k config view --raw -o jsonpath='{.users[?(@.name=="kind-prgs")].user.client-certificate-data}') > prgs.crt

base64 -d <<< $(k config view --raw -o jsonpath='{.clusters[?(@.name=="kind-prgs")].cluster.certificate-authority-data}') > ca.crt

port=$(docker inspect prgs-control-plane \
  --format='{{(index (index .NetworkSettings.Ports "6443/tcp") 0).HostPort}}')

curl --cacert ca.crt --cert prgs.crt --key prgs.key  "https://127.0.0.1:${port}/api/v1/pods?limit=500"

# Consultando a API
k config view --raw -o jsonpath='{.users[0].user.client-certificate-data}' | base64 -d > /tmp/cert.crt
k config view --raw -o jsonpath='{.users[0].user.client-key-data}' | base64 -d > /tmp/cert.key
curl \
  -k \
  --cert /tmp/cert.crt \
  --key /tmp/cert.key \
  --cacert /etc/kubernetes/pki/ca.crt \
  https://127.0.0.1:6443/api/v1/pods?limit=500

openssl x509 -in /tmp/cert.crt -text

# Criar um Pod usando o curl

cat > curlpos.json <<EOF
{
    "kind": "Pod",
    "apiVersion": "v1",
    "metadata":{
        "name": "curlpod",
        "namespace": "default",
        "labels": {
            "name": "examplepod"
        }
    },
    "spec": {
        "containers": [{
            "name": "nginx",
            "image": "nginx",
            "ports": [{"containerPort": 80}],
            "imagePullPolicy": "IfNotPresent"
        }]
    }
}
EOF


curl \
  -i \
  -k \
  --cert /tmp/cert.crt \
  --key /tmp/cert.key \
  --cacert /etc/kubernetes/pki/ca.crt \
  https://127.0.0.1:6443/namespaces/default/pods \
  -XPOST -H'Content-Type: application/json' \
  -d@curlpod.json

HTTP/2 201
audit-id: cc2e76a9-e39f-4ead-a7cd-48c17ef28976
cache-control: no-cache, private
content-type: application/json
x-kubernetes-pf-flowschema-uid: 52c6213f-ee94-411c-ab55-409bc94b4a67
x-kubernetes-pf-prioritylevel-uid: a425759f-6b62-4900-a792-0936fca17193
content-length: 3913
date: Tue, 07 Jul 2026 10:52:15 GMT

{
  "kind": "Pod",
  "apiVersion": "v1",
  "metadata": {
    "name": "curlpod",
...
...

# Consultando rotas anônimas
curl -k https://127.0.0.1:6443/version
curl -k https://127.0.0.1:6443/healthz
curl -k https://127.0.0.1:6443/livez
curl -k https://127.0.0.1:6443/readyz

# Verifique se o cluster aceita solicitações anônimas
cat /etc/kubernetes/manifests/kube-apiserver.yaml | grep anonymous

# Listar Pods
k get pod

# Listar todos os Pods
k get pod -A

# Extrair manifestos
k get pods -n kube-system etcd-master01 -o json
k get pods -n kube-system etcd-master01 -o yaml

# Rótulos
k get pod -A --show-labels
k get pod -n kube-system etcd-master01
k get pod -A -l <label>=<value>
k get pod -A -l component=etcd

# Endereços IP dos Pods
k get pod -A -o wide

# Observar as alterações em tempo real.
k get pod -A -w

k edit pod -n kube-system etcd-master01
k describe pod -n kube-system etcd-master01
k delete pod -n kube-system etcd-master01

# Logs
k logs -n <namespace> <pod>
k logs -n kube-system etcd-master01

# Ative a saída detalhada, exibindo as chamadas de API subjacentes
kubectl -v
kubectl --v=10 get pods firstpod

# Abrir um shell em um contêiner
k exec -it -n <namespace> <pod> -- bash
k exec -it -n kube-flannel kube-flannel-ds-77m55 -- bash
k exec -it -n kube-flannel kube-flannel-ds-77m55 -- bash -c "pwd; ls"

# Instale o strace
sudo apt install -y strace
kubectl get endpoints
strace -e openat kubectl get endpoints

# Os resultados são armazenados em cache em /home/paulo/.kube/cache/discovery/<cluster-name>
cd /home/paulo/.kube/cache/discovery/master01
ls
find .

# Explorando a estrutura da API
cat v1/serverresources.json | jq
cat v1/serverresources.json | jq | grep kind

# Níveis de versionamento da API
# Alfa:
👉 Os recursos são considerados experimentais, estão desativados por padrão e podem conter erros significativos.
👉 Não há garantia de compatibilidade com versões anteriores, e as funcionalidades podem sofrer alterações ou desaparecer completamente entre as versões.

# Versão beta:
👉 Espera-se que elas ofereçam compatibilidade com versões anteriores à medida que evoluem, embora ainda possam surgir problemas e bugs ocasionais.

# Versão estável:
👉 As APIs estáveis são identificadas apenas por um número de versão, como v1. Essas APIs são consideradas prontas para produção e contam com suporte completo.

kubectl get --raw /apis

# Ela apenas lista:
# - Grupos de API
# - versões disponíveis
# - a versão preferida de cada grupo

# Em seguida, para descobrir os recursos de um grupo específico, você consulta outro endpoint:
kubectl get --raw /apis/apps/v1

# Gere um JSON Web Token (JWT), emitido pelo servidor da API, para a conta de serviço padrão (ServiceAccount) do namespace atual.
export token=$(kubectl create token default)

curl https://localhost:6443/apis --header "Authorization: Bearer $token" -k

base64 -d <<< $token
{"alg":"RS256","kid":"QKfMtxXyVfRFlBa9QSFO2TMxfcM_6qhd5QT6A3Rz_dw"}

curl https://k8scp:6443/apis --header "Authorization: Bearer $token" -k
curl https://k8scp:6443/api/v1 --header "Authorization: Bearer $token" -k
curl https://k8scp:6443/api/v1/namespaces --header "Authorization: Bearer $token" -k

# Usando o kubectl proxy
kubectl proxy -h
kubectl proxy --api-prefix=/ &
curl http://127.0.0.1:8001/api/

```

[Menu](#-menu)

# 🚀 Linha de comando – Rótulos x Anotações

```bash
# As anotações no Kubernetes são metadados na forma de pares chave-valor, usados para armazenar
# informações adicionais que não servem para filtrar ou selecionar objetos.
#
# Principais recursos:
- Flexible content: allows long, structured, human-readable text.

# Dados comuns:
- Records versions, history, timestamps and contacts (such as the creator's email).

# Integração:
- Stores links and references to systems outside Kubernetes.

# Diferença em relação às etiquetas:
- Labels: short identifiers used to search, filter and organize resources.
- Annotations: detailed information used by tools, automation and teams, with no effect on selection.

# Observação: o uso eficaz de anotações ajuda a melhorar a observabilidade e torna a automação mais poderosa,
and supports smoother integration with external tools.

End users do not query by annotations, but Prometheus uses them internally for automation and target discovery (Service Discovery).

Example: Automatic Target Discovery (Scraping)
prometheus.io/scrape: "true" Tells Prometheus: "Metrics can be scraped from this Pod"
prometheus.io/port: "8080" Specifies the port where the metrics are exposed.
prometheus.io/path: "/metrics" Specifies the HTTP path of the metrics endpoint.

Example:
kubectl annotate pods --all description='Production Pods' -n prod

# Para atualizar uma anotação existente, inclua o sinalizador --overwrite para evitar erros.

kubectl annotate --overwrite pod webpod description="Old Production Pods" -n prod

kubectl create deploy ghost --image=ghost
kubectl annotate deployment/ghost kubernetes.io/change-cause="kubectl create deploy ghost --image=ghost"


```

[Menu](#-menu)

# 🚀 Linha de comando - Charts do Helm

```bash
#
# Um Chart é um conjunto de arquivos para implantar um aplicativo.
# Trata-se de uma coleção de manifestos do Kubernetes agrupados com metadados e modelos.
# Um bom ponto de partida é o Artifact Hub https://artifacthub.io/packages/search, com charts fornecidos por fornecedores, ou você pode criar os seus próprios.
# Pesquise nos Charts atuais do Artifact Hub por servidores echo estáveis disponíveis.
# Os repositórios mudam com frequência, portanto, a saída a seguir pode ser diferente do que você vê.
#

# Em quais cenários não é recomendável usar um Helm Chart?
#
# Exemplo: criação automática de PersistentVolumes em todo o cluster

# Um PersistentVolume representa um recurso físico ou lógico do cluster (NFS, iSCSI, Fibre Channel, disco local, Ceph etc.)
# O aplicativo deve solicitar armazenamento apenas por meio de um PersistentVolumeClaim (PVC).
# Um PV é um recurso compartilhado do cluster.
#
# Um PV pode ser utilizado por diferentes cargas de trabalho (dependendo do modo de acesso).
#
# Imagine um Chart que crie:

kind: PersistentVolume
metadata:
  name: nfs-pv

Error: persistentvolumes "nfs-pv" already exists

# O provisionamento dinâmico existe justamente para evitar isso.

StorageClass
        │
        ▼
PVC --------> CSI Driver
                  │
                  ▼
             PersistentVolume

# O aplicativo deve criar apenas:
kind: PersistentVolumeClaim

backend/
├── Chart.yaml
├── values.yaml
└── templates/
    ├── deployment.yaml
    ├── service.yaml
    ├── secret.yaml
    └── _helpers.tpl

#--------------------------
# Templates
templates/_helpers.tpl
{{- define "fullname" -}}
{{ .Release.Name }}-{{ .Chart.Name }}
{{- end -}}

#--------------------------
# Chart
backend/Chart.yaml
name: backend

#--------------------------
# Values
backend/values.yaml
environment: development

#--------------------------
# templates/secret.yaml
apiVersion: v1
kind: Secret
metadata:
    name: {{ include "fullname" . }}-{{ .Values.environment }}

# NOTAS:

# Qual é a diferença entre "template" e "include"?

{{ template "fullname" . }} => Template executes a named template and writes the result directly to the output.

{{ include "fullname" . }} => Include does exactly the same rendering, but returns a string. This means you can pipe this string to other functions.

# Exemplo:
{{ include "fullname" . | upper }}
{{ include "fullname" . | lower }}
{{ include "fullname" . | replace "-" "_" }}
{{ include "fullname" . | quote }}

#--------------------------
# Compilação
.Release.Name       = api
<CHART_PATH>        = backend
.Chart.Name         = backend (comes from Chart.yaml, not from the folder name)
.Values.environment = production

# Como usar
helm install <RELEASE_NAME> <CHART_PATH>
helm install api backend --set environment=production

#--------------------------
Rendered result:

metadata:
  name: api-backend-production

#********************************************
# Pesquise charts nos repositórios adicionados
helm search repo gitlab

# Pesquise charts do Redis no Artifact Hub
helm search hub redis

# Adicionar repositórios
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo add gitlab https://charts.gitlab.io
helm repo add ealenn https://ealenn.github.io/charts

# Depois de adicionar um repositório, execute a atualização.
helm repo update

# Listar repositórios existentes
helm repo list

# Pesquisar um chart específico
helm search repo gitlab/gitlab-runner

# Gerar o YAML localmente
helm template frontend -n production .

# Baixar
helm pull gitlab/gitlab-runner --untar
cd gitlab-runner
ls

# A opção --debug irá gerar uma grande quantidade de saída. Normalmente, essa saída sugerirá maneiras de acessar o software.
helm upgrade -i tester ealenn/echo-server --debug
helm upgrade -i tester ealenn/echo-server --dry-run --debug

# Remover
helm uninstall tester

find $HOME -name *echo*
~/.cache/helm/repository/echo-server-0.5.0.tgz

# Adicione o repositório do Metrics Server
helm repo add metrics-server https://kubernetes-sigs.github.io/metrics-server/

# Baixar
helm pull metrics-server/metrics-server --untar

# Opção 1
#
# Editar o arquivo values.yaml
# Valores padrão para o metrics-server.
# Este é um arquivo no formato YAML.
# Declare as variáveis a serem passadas para seus modelos.
image:
  repository: registry.k8s.io/metrics-server/metrics-server
##
defaultArgs:
  - --cert-dir=/tmp
  - --kubelet-preferred-address-types=InternalIP,ExternalIP,Hostname
  - --kubelet-use-node-status-port
  - --metric-resolution=15s
  - --kubelet-insecure-tls    # <---- add this line

# Opção 2
#
# Passe os valores na linha de comando
helm install \
  --namespace kube-system \
  --create-namespace metrics-server metrics-server/metrics-server \
  --set-string args[0]=--kubelet-insecure-tls \
  --set-string args[1]="--kubelet-preferred-address-types=InternalIP\,Hostname\,ExternalIP"

kubectl get pods -n kube-system | grep metrics
```

[Menu](#-menu)

# 🚀 Linha de comando - Kustomize

```bash
#
# Para visualizar o YAML gerado após aplicar o Kustomize, você pode usar algo como:
#
kubectl kustomize ./dir

# Para aplicar os recursos personalizados diretamente ao seu cluster, você pode fazer o seguinte:
kubectl apply -k ./dir

# O arquivo kustomization.yaml define os recursos (manifestos do Kubernetes, como deployment.yaml ou service.yaml) que você deseja gerenciar e as
# modificações (instruções para personalizar esses recursos) que deseja aplicar a eles.

# O Kustomize promove a modularidade ao organizar as configurações em bases e sobreposições.

# Base
# Esses são diretórios que contêm a configuração compartilhada e comum de um aplicativo.
# Por exemplo, uma definição de Deployment que deve ser consistente em todos os ambientes.

# Overlays
# Elas permitem que você aplique alterações específicas para cada ambiente sem duplicar ou editar os arquivos base.
# Por exemplo, uma sobreposição de desenvolvimento pode aumentar o número de réplicas ou atualizar as tags das imagens, enquanto uma sobreposição de produção as mantém estáveis.

# Para modificar recursos, o Kustomize oferece vários mecanismos poderosos.

# Patches
# Elas permitem alterações detalhadas em recursos específicos, como adicionar uma nova variável de ambiente ou modificar um único campo.
# O Kustomize suporta dois tipos de patches:
# patches de mesclagem estratégica (eles permitem que você modifique campos específicos em um recurso, como atualizar réplicas ou adicionar variáveis de ambiente).
# Patches JSON (JSON 6902) (eles permitem aplicar alterações precisas e de baixo nível usando a sintaxe de patch JSON).

# Transformers
# Elas aplicam modificações amplas e consistentes em vários recursos, como inserir um rótulo ou uma anotação em todos os objetos de uma implantação.

# Geradores
# Eles criam recursos dinamicamente, como ConfigMaps ou Secrets, geralmente a partir de valores literais ou arquivos externos no momento da implantação. Isso garante que dados confidenciais ou específicos do ambiente possam ser gerenciados sem a necessidade de codificá-los diretamente no YAML.

# Para garantir a facilidade de manutenção e a escalabilidade, organize seus arquivos do Kustomize em uma hierarquia clara, com diretórios separados para base e overlay.
#
         Base
          │
          │
     deployment.yaml
     service.yaml
          │
          ▼
   Selected overlay
          │
   changes namespace
    changes image
   changes replicas
  generates ConfigMap
          │
          ▼
    Final manifest


mkdir -p k8s/base k8s/overlays/{production,sandbox}

myapp
├── base
│   ├── deployment.yaml
│   ├── kustomization.yaml
│   └── service.yaml
└── overlays
    ├── sandbox
    │   ├── deployment.yaml
    │   ├── kustomization.yaml
    │   └── service.yaml
    └── production
        ├── deployment.yaml
        ├── kustomization.yaml
        └── service-patch.yaml

# base     -> fornece a estrutura compartilhada de que todo ambiente precisa, ou
#             seja, o que é comum a todas as implantações.

# overlays -> oferece alterações específicas para cada ambiente.
#
# A entrada (name: goapp) no arquivo base/kustomization.yaml é um alias (goapp)
# que é referenciado pelo arquivo kustomization de cada ambiente.

# As sobreposições definem o que será substituído durante a compilação.
# Neste exemplo, um recurso completo é adicionado (o namespace), enquanto apenas
# parte de outro recurso é atualizada (a implantação).


#-----------------------------------
# Deployment base
#-----------------------------------
cat > k8s/base/deployment.yaml <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: goapp
spec:
  selector:
    matchLabels:
      app: goapp
  template:
    metadata:
      labels:
        app: goapp
    spec:
      containers:
      - name: goapp
        image: goapp
        ports:
        - containerPort: 80
EOF

#-----------------------------------
# Service base
#-----------------------------------
cat > k8s/base/service.yaml <<EOF
apiVersion: v1
kind: Service
metadata:
  name: goapp
spec:
  selector:
    app: goapp
  ports:
  - port: 80
    targetPort: 80
EOF

#-----------------------------------
# Kustomization base
#-----------------------------------
cat > k8s/base/kustomization.yaml <<EOF
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
- deployment.yaml
- service.yaml

images:
- name: goapp
EOF

#-----------------------------------
# Personalização de sobreposição - Sandbox
#-----------------------------------
cat > k8s/overlays/sandbox/kustomization.yaml <<EOF
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization

resources:
- ../../base
- namespace.yaml

namespace: sandbox

images:
- name: goapp
  newName: nginx
  newTag: "1.31"

patches:
- path: deployment.yaml
EOF

#-----------------------------------
# Deployment de Overlay - Sandbox
#-----------------------------------
cat > k8s/overlays/sandbox/deployment.yaml <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: goapp
spec:
  replicas: 1
EOF

#-----------------------------------
# Namespace de sobreposição - Sandbox
#-----------------------------------
cat > k8s/overlays/sandbox/namespace.yaml <<EOF
apiVersion: v1
kind: Namespace
metadata:
  name: sandbox
  labels:
    environment: sandbox
EOF

#-----------------------------------
# Personalização de sobreposições - Produção
#-----------------------------------
cat > k8s/overlays/production/kustomization.yaml <<EOF
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization

resources:
- ../../base
- namespace.yaml

namespace: production

images:
- name: goapp
  newName: nginx
  newTag: "1.29"

patches:
- path: deployment.yaml
EOF

#-----------------------------------
# Deployment de Overlay - Produção
#-----------------------------------
cat > k8s/overlays/production/deployment.yaml <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: goapp
spec:
  replicas: 5
EOF

#-----------------------------------
# Namespace de sobreposição - Produção
#-----------------------------------
cat > k8s/overlays/production/namespace.yaml <<EOF
apiVersion: v1
kind: Namespace
metadata:
  name: production
  labels:
    environment: production
EOF

#+++++++++++++++++++++++++++++++++++
# Compilação - Somente exibição
#+++++++++++++++++++++++++++++++++++
kubectl kustomize k8s/overlays/sandbox

apiVersion: v1
kind: Namespace
metadata:
  labels:
    environment: sandbox
  name: sandbox
---
apiVersion: v1
kind: Service
metadata:
  name: goapp
  namespace: sandbox
spec:
  ports:
  - port: 80
    targetPort: 80
  selector:
    app: goapp
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: goapp
  namespace: sandbox
spec:
  replicas: 1
  selector:
    matchLabels:
      app: goapp
  template:
    metadata:
      labels:
        app: goapp
    spec:
      containers:
      - image: nginx:1.31
        name: goapp
        ports:
        - containerPort: 80


#+++++++++++++++++++++++++++++++++++
# Compilar e aplicar
#+++++++++++++++++++++++++++++++++++
k apply -k k8s/overlays/sandbox
namespace/sandbox created
service/goapp created
deployment.apps/goapp created

k get po -n sandbox
NAME                    READY   STATUS    RESTARTS   AGE
goapp-79645885b-nbtrq   1/1     Running   0          2m8s

k apply -k k8s/overlays/production
k get po -n production
NAME                     READY   STATUS    RESTARTS   AGE
goapp-7558f999d9-9tklq   1/1     Running   0          46s
goapp-7558f999d9-fnkjq   1/1     Running   0          46s
goapp-7558f999d9-l697l   1/1     Running   0          46s
goapp-7558f999d9-pq9jd   1/1     Running   0          46s
goapp-7558f999d9-r7bz9   1/1     Running   0          46s

# Em um pipeline de CI/CD, como posso substituir a imagem?
# Editando diretamente o arquivo kustomization.yaml da sobreposição
#
cd overlays/sandbox
export tag=1.34
kustomize edit set image goapp=nginx:${tag}

# Excluir os recursos implantados
k delete -k myapp/overlays/dev/
```

[Menu](#-menu)

# 🚀 Criar objeto - Pod / StaticPod

```bash
# Criar recursos
k apply -f <file-name.yml>

# Aplicar todos os manifestos no diretório atual.
k apply -f .
k apply -f ./<dir>

# Aplicar um manifesto a partir de uma URL
k apply -f https://<url>

# Listar os tipos de recursos e indicar se eles têm escopo de cluster ou de namespace
kubectl api-resources

# Crie o Pod e exclua-o ao final da sessão
k run <pod-name> --image=<image-name> --rm
# Exemplo:
k run demo --image alpine --rm -it -- sh

# Gerar o YAML para um Pod e um Service do tipo ClusterIP
# Por padrão, a opção --expose cria apenas ClusterIP Services
k run demo --image nginx --port=80 --expose --dry-run=client -o yaml

# E se eu quiser um Service do tipo NodePort?
# Após criá-lo, aplique um patch para definir uma porta alta específica.
# Intervalo padrão: 30000-32767
#
k run demo --image nginx --port=80
k expose pod demo --port=80 --target-port=80 --type=NodePort
k patch svc demo -p '{"spec":{"ports":[{"port":80,"targetPort":80,"nodePort":30007}]}}'

# E se eu precisar alterar o intervalo?
# kubectl get pods -n kube-system kube-apiserver-master01 -o yaml
# Adicione esta entrada:
- --service-node-port-range=20000-40000

# Adicionar um rótulo a um pod
k label pod <pod-name> <label-key>=<label-value>

# Listar pods com seus rótulos
k get po --show-labels

# Listar pods com um rótulo específico
k get po --selector <label-key>=<label-value>

# Remover um rótulo de um pod
k label po <pod-name> <label-key>-

```
[Menu](#-menu)

# 🚀 Criar objeto - StaticPod

```bash

# Todo Pod cujo manifesto YAML esteja neste caminho é um Pod estático
ls /etc/kubernetes/manifests/

# Os Static Pods não são gerenciados pelo scheduler (servidor de API); eles são administrados exclusivamente pelo kubelet.
# O kubelet (o componente que é executado em cada nó) é o agente que controla o nó.

systemctl list-units --type=service --state=active
systemctl status kubelet

# O kubelet está configurado para ler qualquer manifesto em /etc/kubernetes/manifests
# Observe que, nos nós de trabalho, esse diretório está vazio.

# Se colocarmos um manifesto neste diretório em um worker, o Pod é iniciado imediatamente.
# Se você tentar excluí-lo, ele será recriado.

# Utilizado principalmente pelo control plane. Por estar vinculado a um único nó, NÃO É ESCALÁVEL.

# Na inicialização, o kubelet lê os arquivos YAML no diretório staticPodPath e cria os Pods definidos neles sem
# envolver o scheduler. Esses são chamados de Pods estáticos e são usados para inicializar o control plane.
# Os quatro arquivos YAML a seguir, localizados em /etc/kubernetes/manifests/, iniciam os principais componentes do control plane:

• kube-apiserver.yaml
# Inicia o Pod do servidor de API, que lida com todas as solicitações de API.

• etcd.yaml
# Inicia o Pod etcd, o armazenamento distribuído de chave-valor para dados do cluster.

• kube-controller-manager.yaml
# Inicia o Pod do gerenciador de controladores, que executa controladores como o controlador ReplicaSet.

• kube-scheduler.yaml
# Inicia o Pod do scheduler, que atribui Pods aos nós.

```
[Menu](#-menu)

# 🚀 Criar objeto - Pod/Contêineres de inicialização

```bash

# O que são init containers?
# Os contêineres de inicialização não fazem parte do processo principal do Pod; eles geralmente executam tarefas pré-requisitos (por exemplo, clonar um repositório).

# Como podemos simular isso?
# A imagem do busybox contém os binários essenciais do Linux, mas não é uma distribuição na qual você possa executar o apt/yum/apk.

k run --image busybox --rm -it demo sh

# Continue repetindo o ciclo até que o nome seja resolvido
until ping -c 1 mymysql; do echo "Trying to resolve..."; echo; sleep 1; done

ping: bad address 'mymysql'
Trying to resolve...

ping: bad address 'mymysql'
Trying to resolve...

ping: bad address 'mymysql'
Trying to resolve...

ping: bad address 'mymysql'
Trying to resolve...

...
...

PING mymysql (10.97.106.196): 56 data bytes

# Crie o Service em outro terminal.
# Depois disso, o loop acima recebe uma resposta.

k create service clusterip mymysql --tcp=80:80
k delete svc mymysql


# Aplicando o cenário acima:

cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  containers:
  - name: nginx
    image: nginx
    ports:
    - containerPort: 80
  initContainers:
  - name: waitfordns
    image: busybox
    command: [ "/bin/sh", "-c", "--" ]
    args: [ "echo 'Clone repo....'; sleep 40;" ]
EOF

# Um Pod pode ter vários init containers; o contêiner da aplicação só é iniciado depois que todos eles forem concluídos com sucesso.

k get pods
nginx   0/1     Init:0/1   0          25s

k logs nginx
Defaulted container "nginx" out of: nginx, waitfordns (init)
Error from server (BadRequest): container "nginx" in pod "nginx" is waiting to start: PodInitializing

# Aqui, dois contêineres são criados no mesmo Pod (nginx => o aplicativo e waitfordns => minha etapa de pré-implantação).
# Para ler os logs do contêiner de "pre-deploy", chamado waitfordns:

k logs nginx -c waitfordns -f
Clone repo....
```

[Menu](#-menu)

# 🚀 Criar objeto - Pod / Prioridade e preempção

```bash
#
# Verifique o priorityClassName de cada Pod

kubectl get pods -A -o custom-columns=\
NAMESPACE:.metadata.namespace,\
POD:.metadata.name,\
PRIORITYCLASS:.spec.priorityClassName

NAMESPACE            POD                                                         PRIORITYCLASS
argocd               argo-cd-argocd-application-controller-0                     <none>
argocd               argo-cd-argocd-applicationset-controller-65f795bdf4-cpb6j   <none>
argocd               argo-cd-argocd-dex-server-76c9c5f56b-6r5p4                  <none>
argocd               argo-cd-argocd-notifications-controller-7d746d6f96-mj5s4    <none>
argocd               argo-cd-argocd-redis-9c859c655-ft58t                        <none>
argocd               argo-cd-argocd-repo-server-6d9f79976f-8lwtn                 <none>
argocd               argo-cd-argocd-server-66b994c4fd-k9npx                      <none>
argocd               gateway-nginx-5b4796c957-lzdfv                              <none>
kube-system          coredns-66bc5c9577-6w98g                                    system-cluster-critical
kube-system          coredns-66bc5c9577-jqhx4                                    system-cluster-critical
kube-system          etcd-prgs-control-plane                                     system-node-critical
kube-system          kindnet-m5v9f                                               system-node-critical
kube-system          kube-apiserver-prgs-control-plane                           system-node-critical
kube-system          kube-controller-manager-prgs-control-plane                  system-node-critical
kube-system          kube-proxy-gtbpx                                            system-node-critical
kube-system          kube-scheduler-prgs-control-plane                           system-node-critical
kube-system          metrics-server-76f9c96799-flfwk                             system-cluster-critical
local-path-storage   local-path-provisioner-7b8c8ddbd6-9xs62                     <none>
metallb-system       metallb-controller-67448dd556-662qd                         <none>
metallb-system       metallb-frr-k8s-rp7rt                                       <none>
metallb-system       metallb-frr-k8s-statuscleaner-f54cb5894-vrmpd               <none>
metallb-system       metallb-speaker-9rcz4                                       <none>
nginx-gateway        ngf-nginx-gateway-fabric-6695c7bb9-rb2xv                    <none>

k get deployments.apps -n kube-system metrics-server -o jsonpath='{.spec.priority}'
# Não retornou nada?
# Isso ocorre porque o campo "prioridade" não existe no objeto Deployment. No Kubernetes, a prioridade é uma propriedade do Pod, e não do Deployment.
# Um Deployment contém apenas um modelo de Pod (.spec.template.spec) que será usado para criar os Pods.
#
# O fluxo é o seguinte:
#
# 1. O Deployment possui o campo priorityClassName dentro de .spec.template.spec.
# 2. O ReplicaSet cria os Pods.
# 3. Quando um Pod é criado, o controlador de admissão Priority determina a PriorityClass.
# 4. O Pod recebe um valor numérico em .spec.priority.

k get pod -n kube-system metrics-server-76f9c96799-flfwk -o jsonpath='{.spec.priority}'
2000000000


# Como faço para verificar as PriorityClasses existentes?
k get priorityclass
NAME                      VALUE        GLOBAL-DEFAULT   AGE   PREEMPTIONPOLICY
system-cluster-critical   2000000000   false            41m   PreemptLowerPriority
system-node-critical      2000001000   false            41m   PreemptLowerPriority

# Criação: se você não definir uma política de preempção (preemptionPolicy), o padrão é PreemptLowerPriority
cat <<EOF | k apply -f -
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: critical-app-prgs
value: 100000
globalDefault: false
description: "Critical apps PRGS"
EOF

# Criando uma com preemptionPolicy explícito
cat <<EOF | k apply -f -
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority-no-preempt-prgs
value: 100000
preemptionPolicy: Never
globalDefault: false
description: "High priority without preemption PRGS"
EOF

k get priorityclass
NAME                            VALUE        GLOBAL-DEFAULT   AGE   PREEMPTIONPOLICY
critical-app-prgs               100000       false            90s   PreemptLowerPriority
high-priority-no-preempt-prgs   100000       false            29s   Never
system-cluster-critical         2000000000   false            47m   PreemptLowerPriority
system-node-critical            2000001000   false            47m   PreemptLowerPriority


👉 A PreemptionPolicy não é um objeto do Kubernetes.

👉 Você não cria um recurso chamado PreemptionPolicy.

👉 Trata-se apenas de um campo dentro da definição de uma PriorityClass.

k get priorityclass high-priority-no-preempt-prgs -o yaml
k get priorityclass system-cluster-critical -o jsonpath='{.preemptionPolicy}'


# Resumo
| Object        | Field                                    |
| ------------- | ---------------------------------------- |
| Deployment    | .spec.template.spec.priorityClassName    |
| Pod           | .spec.priorityClassName                  |
| Pod           | .spec.priority  (resolved numeric value) |
| PriorityClass | .value                                   |


# PriorityClass
#
# Uma PriorityClass permite definir quais Pods são mais importantes quando o cluster fica sem recursos.
#
# A PriorityClass determina quem tem maior prioridade.
#
# Uma PriorityClass não significa que o Pod não possa ser removido.
#
# Uma PriorityClass apenas atribui um valor numérico de prioridade aos Pods.
#
# Com a política de preempção (preemptionPolicy) definida como "Never", isso significa apenas que:
#
# O Pod é colocado à frente na fila do scheduler,
#
# mas ele não preemptará lower-priority Pods para obter recursos.

| Pod         | PriorityClass | Value  |
| ----------- | ------------- | ------ |
| coredns     | critical      | 100000 |
| prometheus  | high          | 50000  |
| gitlab      | medium        | 10000  |
| jenkins-dev | low           | 100    |


| PriorityClass           | Value      |
| ----------------------- | ---------- |
| low                     | -100       |
| default                 | 0          |
| medium                  | 1000       |
| high                    | 10000      |
| system-cluster-critical | 2000000000 |

# Se os Pods disputarem recursos:

# O system-cluster-critical prevalece.
# high                    supera medium.
# medium                  supera default.
# default                 supera low.

# Quando o cluster não consegue agendar novos pods, o Kubernetes pode remover os pods menos importantes para liberar espaço para os mais importantes.

What does the scheduler do?

👉 Existe algum nó com recursos disponíveis?
    ↓
No
    ↓
👉 Existem pods com prioridade mais baixa?
    ↓
Yes
    ↓
👉 Se eu remover alguns deles, o Pod caberá?
    ↓
Yes
    ↓
👉 Preemptar Pods de menor prioridade

#************************************************************************
# Se eu não definir uma PriorityClass em cada Pod, o que acontece?
#************************************************************************

# Criar um Deployment sem um priorityClassName não significa que o Pod não tenha prioridade:
# O Pod recebe a prioridade: 0 (a menos que uma PriorityClass tenha globalDefault: true).
k create deployment --image=nginx nginx-paulo

k get pod nginx-paulo-78455bbb4-9pmsn -o jsonpath='{.spec.priority}'
0

# Onde isso está especificado?

metadata:
  name: prometheus
spec:
  replicas: 2
  selector:
    matchLabels:
      app: prometheus
  template:
    metadata:
      labels:
        app: prometheus
    spec:
      priorityClassName: critical-app
      containers:
      - name: prometheus
        image: prom/prometheus


# Como é o fluxo de remoção de um Pod?
#
# O Deployment controla o ReplicaSet, que sabe quantas réplicas são desejadas.
# Se um Deployment muito crítico usar uma PriorityClass, por exemplo, (100000),
# o scheduler localiza os Pods com prioridade = 0 e encerra esses Pods de baixa
# prioridade para liberar recursos de computação suficientes para que o Pod de
# alta prioridade seja executado.
#
# A pergunta é:
# Se o Pod (nginx-paulo) for controlado por um Deployment, assim que ele for encerrado, o Deployment tentará reativá-lo,
# já que a contagem atual de réplicas caiu para 0. Como isso é tratado?
#

# Cenário:
# Você tem:

Pod A (nginx-paulo)
priority = 0

Pod B (app-critica)
priority = 100000

# O cluster não possui recursos suficientes para agendar o Pod B.

👉 Etapa 1 — O agendador (scheduler) detecta uma falta de recursos

# O Agendador tenta alocar o Pod B em algum nó:
# 0/3 nós disponíveis:
# Insufficient cpu
# Insufficient memory

👉 Etapa 2 – O agendador (scheduler) procura vítimas

# Como o Pod B tem uma prioridade muito maior:

100000 > 0

# o scheduler procura por Pods de lower-priority que possam ser removidos.
# O resultado é:

nginx-paulo
priority = 0

👉 Etapa 3 – Preempção

# O Agendador marca o Pod nginx-paulo para remoção.
# Você verá eventos semelhantes a:

Preempting pod nginx-paulo

or

Preempted by higher priority pod

👉 Etapa 4 – O Deployment percebe a perda

# Suponha que o Deployment seja:

replicas: 1

Before:

Desired: 1
Current: 1

# Após a preempção:

Desired: 1
Current: 0

# O Deployment (por meio de seu ReplicaSet) cria imediatamente um novo Pod.

👉 Etapa 5 – O novo Pod permanece em Pending

The new Pod inherits:

priority = 0

and tries to get scheduled.

# Mas agora o Pod crítico já ocupou os recursos liberados.

Result:

nginx-paulo-new    Pending
Final state
app-critica        Running
priority=100000

nginx-paulo-new    Pending
priority=0

# O Deployment ainda precisa de:

replicas: 1

# mas não é possível atingir esse estado porque não há recursos disponíveis.
# Como isso funciona na prática:

Deployment:

k get deploy nginx-paulo

# Será exibido algo como:

READY   UP-TO-DATE   AVAILABLE
0/1     1            0

ReplicaSet:

k get rs

It will show:

DESIRED   CURRENT   READY
1         1         0

Pod:

k get pods
nginx-paulo-xxxxx   Pending

# Quando o Pod voltará a ser executado?
# Quando ocorrer qualquer uma das seguintes situações:

# O Pod crítico foi removido.
# Um novo nó entra no cluster.
# Os recursos são liberados.
# O cluster ganha mais nós.

# Nesse momento, o Agendador tentará novamente:

Pending -> Running


#***********************************************************************
# Como o agendador (scheduler) escolhe quais Pods serão preemptados
#***********************************************************************

# O mecanismo que determina se os Pods devem ser "mortos" é a preempção, realizada pelo agendador
# quando um Pod de alta prioridade não pode ser agendado devido à falta de recursos.
#
# A preempção é o que remove os Pods menos importantes.
#
# O scheduler remove simplesmente quaisquer Pods de lower-priority?
# Não.
# Ele tenta encontrar o menor conjunto possível de pods para liberar recursos.

# Observações:

# Node:
👉 CPU livre = 500m

# Novo Pod:
👉 CPU = 2 núcleos
👉 Prioridade = 100000

# Pods existentes:
Pod1 Priority=0 CPU=500m
Pod2 Priority=0 CPU=500m
Pod3 Priority=0 CPU=1000m

# O agendador percebe que:
👉 Somente o Pod3 libera 1 CPU
Not enough.

👉 Pod1 + Pod2 + Pod3
Frees 2 CPUs
Enough.

# Scheduler → PriorityClass / Preempção (quem entra no nó).
# Kubelet → QoS/Expulsão (quem sai do nó quando a memória fica escassa).

#************************************************************************
# Como implementar
#************************************************************************
Example:

cat <<EOF | k apply -f -
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: critical-app
value: 100000
globalDefault: false
description: "Critical applications"
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: prometheus
spec:
  replicas: 2
  selector:
    matchLabels:
      app: prometheus
  template:
    metadata:
      labels:
        app: prometheus
    spec:
      priorityClassName: critical-app
      containers:
      - name: prometheus
        image: prom/prometheus
EOF

#***********************************************************************
👉 Existem Pods que não podem ser preemptados?
#***********************************************************************

Yes.

👉 Se eu definir...


apiVersion: apps/v1
kind: Deployment
metadata:
  name: gitlab-runner
spec:
  replicas: 1
  selector:
    matchLabels:
      app: gitlab-runner
  template:
    metadata:
      labels:
        app: gitlab-runner
    spec:
      priorityClassName: business-critical
      preemptionPolicy: Never

      containers:
      - name: runner
        image: gitlab/gitlab-runner


# A propriedade preemptionPolicy é configurada no PodSpec (Deployment, StatefulSet, DaemonSet, Pod, etc.) e
# controla se esse pod pode preemptar outros pods durante o agendamento.
#

| Value                | Meaning                                     |
| -------------------- | ------------------------------------------- |
| PreemptLowerPriority | Default. Can preempt lower-priority Pods.   |
| Never                | Never preempts other Pods to get scheduled. |


k describe priorityclass critical-app

k get pod <pod> -o jsonpath='{.spec.priority}'

k get events -A --sort-by=.lastTimestamp

# Visualizar pods que foram removidos
k get pods -A --field-selector=status.phase=Failed

# Visualizar eventos relacionados à preempção
k get events -A | grep -i preempt

# Visualizar eventos do scheduler
k get events -A --field-selector reason=FailedScheduling

# Visualizar a política de preempção
k get pod <pod> -o jsonpath='{.spec.preemptionPolicy}'

system-cluster-critical → PreemptLowerPriority
system-node-critical    → PreemptLowerPriority
longhorn                → PreemptLowerPriority
postgres                → PreemptLowerPriority
gitlab                  → PreemptLowerPriority
jenkins                 → Never
dev/test                → Never
```

[Menu](#-menu)

# 🚀 Criar objeto - Pod / Substituir ponto de entrada

```bash
# O Pod é iniciado e, em seguida, é encerrado, pois o ponto de entrada da imagem
# espera um comando, como, por exemplo, terraform plan ou terraform apply
#
k neat <<< $(k run --image hashicorp/terraform terraform --dry-run=client -o yaml) | k apply -f -

# Opção 1: substituir o comando por um tempo de espera longo
cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: terraform
  name: terraform
spec:
  containers:
  - name: terraform
    image: hashicorp/terraform
    command:
      - "sleep"
      - "9999999"
EOF

# Opção 2: substituir o comando por um loop while infinito
cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: terraform
  name: terraform
spec:
  containers:
  - name: terraform
    image: hashicorp/terraform
    command: [ "/bin/sh", "-c", "--" ]
    args: [ "while true; do sleep 30; done;" ]
EOF
```
[Menu](#-menu)

# 🚀 Criar objeto - Pod / Pods com vários contêineres

```bash

# Crie vários contêineres no mesmo Pod.

cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: multicontainers
  name: multicontainers
spec:
  containers:
  - image: nginx
    name: nginx
  - image: alpine
    name: debug
    command:
      - "sleep"
      - "99999"
EOF

# Logs
k logs multicontainers

k logs multicontainers -c nginx
k logs multicontainers -c debug

# Acesse o contêiner de depuração
k exec -it multicontainers -c debug -- sh
ps fax
```
[Menu](#-menu)

# 🚀 Criar objeto - Pod / Acessando um Pod sem o kubectl, usando o nsenter

```bash
# Em qual nó o Pod está sendo executado?
k get pods -o wide


# Instale o pacote jq
apt update && apt install jq
crictl ps | grep multicontainers

# Para acessar um Pod sem o kubectl, conecte-se via SSH ao worker onde o Pod está em
# execução e use o crictl para acessar o contêiner diretamente do worker.
crictl ps | grep multicontainers

dfa92a11e4461       a40c03cbb81c5       22 hours ago        Running             debug               0                   73cd0774bbfec       multicontainers         default
84cdb66aba237       5cdef4ac3335f       22 hours ago        Running             nginx               0                   73cd0774bbfec       multicontainers         default

# Acesse o contêiner diretamente
crictl exec -it dfa92a11e4461 sh

# Outra maneira de acessar esse Pod é usando o nsenter
# nsenter (namespace enter) => executa um programa dentro dos namespaces de outro processo
# -n (network namespace) => executa o comando dentro do namespace de rede desse processo
nsenter --help

# Acesse o contêiner que está executando o processo "sleep" da perspectiva do Pod (mesmo namespace de rede).
#
# Inspecionar o contêiner e obter seu PID
crictl inspect dfa92a11e4461 | jq -r '.info.pid'
148192

# ****NOTA:**** Se você NÃO PASSAR o parâmetro "-n" (perspectiva do contêiner, usando seu namespace de rede),
# o comando será executado da perspectiva do host (rede do host) e você não conseguirá acessar o serviço.
nsenter -t 148192 -n ls /
nsenter -t 148192 -n curl localhost
```

[Menu](#-menu)

# 🚀 Criar objeto - Pod / Ciclo de vida

```bash

# https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/

# Um Pod recebe um prazo para encerrar suas operações de forma ordenada, que é de 30 segundos por padrão. Em outras palavras, o aplicativo deve concluir suas operações dentro desse intervalo e encerrar com o código de status 0.

# Após 30 segundos, o kubelet envia um SIGKILL ao aplicativo, encerrando o processo imediatamente.

# Podemos nos integrar a esse ciclo de vida: configurar o YAML para que uma ação seja executada antes que o contêiner seja parado e permitir um tempo um pouco maior do que os 30 segundos padrão.

# Exemplo:
k get pods nginx -o wide
nginx   1/1     Running   0          42h   10.244.1.12   worker01   <none>           <none>

# Implantar outro Pod com um gancho de ciclo de vida
# Quando este Pod é encerrado, ele primeiro envia uma solicitação curl para o Nginx.
# Na prática, poderia ser uma notificação no Slack informando que o Pod foi reciclado.

cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: pod-lifecycle
  name: pod-lifecycle
spec:
  terminationGracePeriodSeconds: 40
  containers:
  - image: nginx
    name: pod-lifecycle
    command:
      - "sleep"
      - "9999"
    lifecycle:
       preStop:
          exec:
            command:
              - sh
              - -c
              - curl 10.244.1.12
EOF

# Monitore os logs
k logs nginx -f

# Ao excluir o Pod (pod-lifecycle), uma solicitação curl deve aparecer nos logs acima.
k delete pod pod-lifecycle -n default

# Você deve ver a solicitação nos logs do Pod do Nginx
10.244.1.16 - - [23/Feb/2026:14:27:47 +0000] "GET / HTTP/1.1" 200 615 "-" "curl/8.14.1" "-"

# Se o comando (curl/script) demorar mais de 30 segundos para ser executado, você pode ajustar
# esse tempo definindo um valor adequado às suas necessidades.
- terminationGracePeriodSeconds: 60

```

[Menu](#-menu)

# 🚀 Criar objeto - Pod / Depuração com contêineres efêmeros

```bash
# Contêineres efêmeros
#
# Os contêineres efêmeros são um recurso poderoso e estável, projetado para auxiliar na solução de
# problemas, permitindo que você adicione um contêiner temporário a um Pod em execução sem precisar
# reiniciá-lo ou recriá-lo.
# Isso é particularmente útil para depurar problemas intermitentes ou difíceis de reproduzir.
#
# Contêineres efêmeros são contêineres temporários que você pode anexar a um Pod existente para realizar
# tarefas de diagnóstico, como inspecionar o ambiente do Pod ou executar ferramentas de depuração.
#
# Ao contrário dos contêineres regulares definidos na especificação do Pod (podSpec), os contêineres
# efêmeros são adicionados dinamicamente por meio do sub-recurso ephemeralcontainers da API do Kubernetes.
#
# A seguir, apresentamos algumas características principais dos contêineres efêmeros:

• Os contêineres efêmeros não são reiniciados automaticamente caso sejam encerrados.

• Eles não podem usar determinados recursos do Pod, como portas, montagens de volume ou solicitações/limites de recursos,
to avoid interfering with the Pod’s primary workload.

• Ao contrário dos contêineres comuns, os contêineres efêmeros são adicionados por meio da API do Kubernetes usando o endpoint ephemeralcontainers,
not defined in the PodSpec. As a result, you cannot create them using kubectl edit.

• Eles compartilham namespaces — como rede e PID — com o contêiner de destino,
allowing you to inspect running processes and connectivity issues directly.

#
# Exemplo:
# Gerar um modelo
#
k neat <<< $(k create ns production --dry-run=client -o yaml)

k neat <<< $(k create deployment --image nginx --namespace production --replicas 1 nginx --dry-run=client -o yaml)

cat <<EOF | k apply -f -
apiVersion: v1
kind: Namespace
metadata:
  name: production
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
  namespace: production
data:
  vhost: "prgs.corp"
  api_url: "https://api.prgs.corp"
  index.html: |
    <html>
      <h1>
        Index.html Prgs Corp
      </h1>
    </html>
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
  namespace: production
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
           - name: VHOSTS_PAULO
             valueFrom:
               configMapKeyRef:
                  name: virtualhost
                  key: vhost
           - name: API_URL
             valueFrom:
                configMapKeyRef:
                   name: virtualhost
                   key: api_url
        volumeMounts:
        - name: index-html
          mountPath: "/usr/share/nginx/html"
          readOnly: true
      volumes:
      - name: index-html
        configMap:
          name: virtualhost
          items:
          - key: "index.html"
            path: "index.html"
EOF
namespace/production created
configmap/virtualhost created
deployment.apps/nginx created

# Service
k expose deployment nginx --namespace=production --type=ClusterIP --port=80 --target-port=80

k get svc -n production
NAME    TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
nginx   ClusterIP   10.110.60.65   <none>        80/TCP    28s

k get po -n production
NAME                     READY   STATUS    RESTARTS   AGE
nginx-847974dbd8-jk9cs   1/1     Running   0          27s


# Agora execute um contêiner de depuração no Pod
kubectl debug -it nginx-847974dbd8-jk9cs \
  -n production \
  --image=ubuntu:24.04 \
  --target=nginx \
  --profile=general

• nginx-847974dbd8-jk9cs:
# Nome do Pod de destino.

• -n production:
# O comando deve ser executado no mesmo namespace que o Pod de destino.

• --target=nginx:
# O parâmetro --target espera o nome do contêiner que está sendo executado dentro do pod.

root@nginx-847974dbd8-jk9cs:/#
root@nginx-847974dbd8-jk9cs:/# apt update && apt install iputils-ping curl -y
root@nginx-847974dbd8-jk9cs:/# ping nginx
PING nginx.production.svc.cluster.local (10.110.60.65) 56(84) bytes of data.
root@nginx-847974dbd8-jk9cs:/#
root@nginx-847974dbd8-jk9cs:/# curl nginx
root@nginx-847974dbd8-jk9cs:/# curl nginx
<html>
  <h1>
    Index.html Prgs Corp
  </h1>
</html>

# Em outro terminal, verifique os contêineres efêmeros
k describe pod nginx-847974dbd8-jk9cs -n production
k get pod nginx-847974dbd8-jk9cs -n production -o json | jq '.spec.ephemeralContainers'

# NOTAS:
# Cada execução do `kubectl debug` com `--target=nginx` adiciona um novo contêiner efêmero. Ele não reutiliza o anterior.
k get pod nginx-847974dbd8-jk9cs -n production \
  -o jsonpath='{.spec.ephemeralContainers[*].name}{"\n"}'
debugger-x4gv7 debugger-tsgkj

nginx-847974dbd8-jk9cs
│
├── nginx
│
├── debugger-x4gv7
│   └── ubuntu:24.04
│
└── debugger-tsgkj
    └── ubuntu:24.04

k get pod nginx-847974dbd8-jk9cs -n production \
  -o jsonpath='{range .spec.ephemeralContainers[*]}{.name}{" -> "}{.image}{"\n"}{end}'
debugger-x4gv7 -> ubuntu:24.04
debugger-tsgkj -> ubuntu:24.04

# Os contêineres efêmeros não são removidos quando você sai do shell.
# O contêiner é encerrado, mas a definição do contêiner efêmero permanece no Pod.

k get pod nginx-847974dbd8-jk9cs -n production \
  -o jsonpath='{range .status.ephemeralContainerStatuses[*]}{.name}{" -> "}{.state}{"\n"}{end}'

debugger-tsgkj -> {"running":{"startedAt":"2026-09-18T08:25:06Z"}}
debugger-x4gv7 -> {"terminated":{"containerID":"containerd://b8eafb452cf30aaf1403eeb3af3e6b2423abdfb23152ce74eda7f8414210ccd0","exitCode":0,"finishedAt":"2026-09-18T08:24:33Z","reason":"Completed","startedAt":"2026-09-18T08:22:23Z"}}

# NOTAS:

# Não existe um comando `kubectl delete ephemeral-container` para simplesmente remover um deles.
# Por definição, eles são temporários — destinados à depuração —, mas a API não permite que sejam removidos individualmente do Pod;
# Para se livrar deles, normalmente você recria o Pod.

```

[Menu](#-menu)

# 🚀 Criar objeto - Namespace

```bash
cat <<EOF | k apply -f -
apiVersion: v1
kind: Namespace
metadata:
  name: prgs
EOF

# É um objeto no escopo do cluster
k api-resources | grep namespace

# Criando a partir da linha de comando
k create ns familia

$ kubectl get ns linuxcon -o yaml

$ kubectl get ns/linuxcon -o yaml

# Se você não se lembra de como declarar o manifesto
k neat <<< $(k create ns familia --dry-run=client -o yaml)
k neat <<< $(k create ns familia --dry-run=client -o yaml)

# Abordaremos os limites de recursos mais adiante, mas, como estamos falando
# sobre namespace e esse recurso se aplica a namespaces, vamos tratá-lo aqui.
#
# O LimitRange funciona como uma "política personalizada" para o Namespace.
# Em vez de ter que escrever manualmente os blocos de limites e solicitações em cada arquivo de Deployment,
# O LimitRange faz isso automaticamente para qualquer Pod criado ali.

cat <<EOF | k apply -f -
apiVersion: v1
kind: LimitRange
metadata:
  name: low-resource-range
spec:
  limits:
  - default:
      cpu: 1
      memory: 500Mi
    defaultRequest:
      cpu: 0.5
      memory: 100Mi
    type: Container
EOF

# Crie o LimitRange no namespace
kubectl create -f low-resource-range.yaml -n low-usage-limit

# Verificar
kubectl get limitrange -A

kubectl -n low-usage-limit get pods

kubectl -n low-usage-limit get pod limited-hog-2556092078-wnpnv -o yaml

```
[Menu](#-menu)

# 🚀 Criar objeto - Deployment

```bash
# Deployment => aplicativos sem estado (aplicativos escaláveis)
# Sem estado: não depende de um estado armazenado.
# O fato de ser sem estado é o que permite que o aplicativo seja escalável.
#
# Um Deployment é um controlador que gerencia ReplicaSets e seus Pods associados,
# garantindo que o estado desejado (por exemplo, número de réplicas, configuração do pod)
# seja mantido.
# Na parte superior está um Deployment, que gerencia um ReplicaSet; por sua vez, o ReplicaSet garante que o número correto de Pods esteja em execução.


k create deployment --image=nginx nginx-paulo

k neat <<< $(k get deployment nginx-paulo -o yaml)

# O Deployment garante que o Pod seja recriado, mesmo que seja excluído.
k delete pod nginx-paulo-5b98995fcc-25zj6

k delete deployment nginx-paulo

# Essa saída ficou mais clara
k neat <<< $(k create deployment --image=nginx nginx-paulo --replicas=2 --dry-run=client -o yaml)

apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
  name: nginx-paulo
spec:
  replicas: 2
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
    spec:
      containers:
      - image: nginx
        name: nginx

k neat <<< $(k create deployment --image=nginx nginx-paulo --dry-run=client -o yaml) | k apply -f -

# Dimensionar réplicas de implantação
k scale deploy <deployment-name> --replicas=2

# Atualizar imagem de contêiner em uma implantação
k set image deploy <deployment-name> nginx=<image-name>

# Todas essas opções criam um Deployment...
#
# ***** Se todos os comandos abaixo criam Deployments, qual é a diferença entre eles? **********
#
k create deployment nginx --image=nginx
k create -f first.yaml
k apply -f first.yaml
k replace -f first.yaml --force
#
# ************************************************************************************************

# Primeiro, vamos criar um Deployment

k create deployment nginx --image=nginx
k get deployments.apps nginx -o yaml  > first.yaml

# Remova estes campos (creationTimestamp:, resourceVersion:, uid: e tudo a partir de status:)
vi first.yaml

k delete deployments.apps nginx
k create -f first.yaml

# ( k create ) sempre cria um novo objeto. Se o Deployment já existir, o comando falhará.
# O comando abaixo não deve exibir uma anotação last-applied-configuration, pois se trata de um objeto totalmente novo.
k get deploy nginx -o jsonpath='{.metadata.annotations}'
k get deploy nginx -o yaml > second.yaml

diff first.yaml second.yaml
5a6
>   creationTimestamp: "2026-06-26T09:15:34Z"
10a12,13
>   resourceVersion: "5152"
>   uid: bc564860-5598-486c-a1bd-e001e5eac0d7
39a43,61
> status:
>   availableReplicas: 1
>   conditions:
>   - lastTransitionTime: "2026-06-26T09:15:37Z"
>     lastUpdateTime: "2026-06-26T09:15:37Z"
>     message: Deployment has minimum availability.
>     reason: MinimumReplicasAvailable
>     status: "True"
>     type: Available
>   - lastTransitionTime: "2026-06-26T09:15:34Z"
>     lastUpdateTime: "2026-06-26T09:15:37Z"
>     message: ReplicaSet "nginx-66686b6766" has successfully progressed.
>     reason: NewReplicaSetAvailable
>     status: "True"
>     type: Progressing
>   observedGeneration: 1
>   readyReplicas: 1
>   replicas: 1
>   updatedReplicas: 1


# O apply realiza uma atualização inteligente (patch).
# A anotação last-applied-configuration é criada apenas pela ação apply, e não pela ação create.
# Ele armazena uma cópia completa do manifesto que foi aplicado.
#
# Ele compara:
#
- the new manifest
- the current state of the object
- the last applied configuration (annotation)
- and then changes only what is necessary.

k apply -f first.yaml

k get deploy nginx -o jsonpath='{.metadata.annotations}'
{"deployment.kubernetes.io/revision":"1","kubectl.kubernetes.io/last-applied-configuration":"{\"apiVersion\":\"apps/v1\",\"kind\":\"Deployment\",\"metadata\":{\"annotations\":{\"deployment.kubernetes.io/revision\":\"1\"},\"generation\":1,\"labels\":{\"app\":\"nginx\"},\"name\":\"nginx\",\"namespace\":\"default\"},\"spec\":{\"progressDeadlineSeconds\":600,\"replicas\":1,\"revisionHistoryLimit\":10,\"selector\":{\"matchLabels\":{\"app\":\"nginx\"}},\"strategy\":{\"rollingUpdate\":{\"maxSurge\":\"25%\",\"maxUnavailable\":\"25%\"},\"type\":\"RollingUpdate\"},\"template\":{\"metadata\":{\"labels\":{\"app\":\"nginx\"}},\"spec\":{\"containers\":[{\"image\":\"nginx\",\"imagePullPolicy\":\"Always\",\"name\":\"nginx\",\"resources\":{},\"terminationMessagePath\":\"/dev/termination-log\",\"terminationMessagePolicy\":\"File\"}],\"dnsPolicy\":\"ClusterFirst\",\"restartPolicy\":\"Always\",\"schedulerName\":\"default-scheduler\",\"securityContext\":{},\"terminationGracePeriodSeconds\":30}}}}\n"}


| Command                         | Saves last-applied-configuration? |
| ------------------------------- | --------------------------------- |
| kubectl create -f               | ❌ No                             |
| kubectl create --save-config -f | ✅ Yes                            |
| kubectl apply -f                | ✅ Yes                            |
| kubectl replace -f              | ❌ No                             |
| kubectl edit                    | ❌ No                             |


k replace -f first.yaml --force

# O comando "replace" envia o objeto inteiro, ou seja:
# "Ignore o objeto atual e substitua-o por este."
#
# E quanto à opção --force?
# Isso muda completamente a situação.
# É exatamente isso que faz:
#
# kubectl delete deployment nginx
# kubectl create -f first.yaml

| Command           | Creates object | Updates existing object | Saves last-applied-configuration |
| ----------------- | -------------- | ----------------------- | -------------------------------- |
| kubectl create -f | ✅             | ❌ (fails if it exists) | ❌                               |
| kubectl apply -f  | ✅             | ✅                      | ✅                               |

k replace -f first.yaml --force
deployment.apps "nginx" deleted from default namespace
deployment.apps/nginx replaced

# Observe a saída:
deployment deleted
deployment replaced

| Command            | Update        | Recreates object | Keeps UID | Rolling update        |
| ------------------ | ------------- | ---------------- | --------- | --------------------- |
| apply -f           | ✅            | ❌               | ✅        | ✅                    |
| replace -f         | ✅ (full PUT) | ❌               | ✅        | Depends on the change |
| replace --force -f | ❌            | ✅               | ❌        | ❌                    |
| delete + create    | ❌            | ✅               | ❌        | ❌                    |

# Abordaremos os Services mais tarde, mas, por curiosidade...
# Se quisermos expor esse Deployment, será que podemos fazer isso?
#
k expose deployment/nginx
error: couldn't find port via --port flag or introspection

# Por que não?
# O Deployment deve definir a porta na qual o contêiner fica à escuta.
        ports:
        - containerPort: 80
          protocol: TCP

# Após adicionar a porta:
k expose deployment/nginx
service/nginx exposed

k get svc nginx
NAME    TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
nginx   ClusterIP   10.96.240.171   <none>        80/TCP    35s

```
[Menu](#-menu)

# 🚀 Criar objeto - Autorrecuperação

```bash
# Self-Healing → corrige falhas automaticamente.
#
# É a capacidade do Kubernetes de corrigir problemas automaticamente.

| Concept         | What it does                                 |
| --------------- | -------------------------------------------- |
| Self-healing    | Maintains the desired state (recreates Pods) |
| Resource limits | Sets maximum consumption                     |
| Eviction        | Removes Pods due to resource pressure        |
| Preemption      | Removes Pods based on priority               |
```

[Menu](#-menu)

# 🚀 Criar objeto - Escalar Deployment

```bash
k scale --help
k scale deployment nginx-paulo --replicas 10
k scale deploy/dev-web --replicas=4
```
[Menu](#-menu)

# 🚀 Criar objeto - Solicitações de recursos

```bash
# Memory  => Limites   (Máximos) => 1G
#         => Solicitações (Soft) => 200M

# CPU     => Limites   (Rígidos)
#         => Solicitações (Soft)

# Limite flexível => o limite que o sistema realmente aplica no momento.
# Um processo pode abrir 1.024 descritores de arquivo
ulimit -n
1024

ulimit -n 4096
4096

# Limite rígido => o valor máximo até o qual o limite flexível pode ser aumentado.

# Um processo pode ter 1.048.576 arquivos/sockets simultâneos
# Este é o valor máximo que o limite flexível pode atingir
ulimit -Hn
1048576

# ==========================================================================
# As solicitações dizem respeito aos recursos disponíveis no worker (onde a carga de trabalho será executada)
# Observação:
# As solicitações são sempre utilizadas quando um Pod é alocado em um nó.
# Elas são levadas em consideração na escolha do nó para o Pod.
# O kube-scheduler decide em qual worker o Pod será executado, avaliando esses recursos.
# ==========================================================================
#
# O valor das solicitações é o que o scheduler leva em consideração para decidir em qual worker o Pod
# será executado. Se estiver definido como 200M, por exemplo, e o worker tiver 500MB livres, o Pod
# poderá ser alocado ali, pois está dentro da capacidade que o worker pode suportar.

# Solicitações do manifesto: 1 CPU / 4 GB de RAM
k apply -f manifesto.yaml

# O agendador só agendará este Pod em um nó que tenha pelo menos 1 CPU e 4 GB de RAM disponíveis

apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
  name: nginx-paulo
spec:
  replicas: 2
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
    spec:
      containers:
      - image: nginx
        name: nginx
        resources:
          requests:
            cpu: 1
            memory: 4G

# Como faço para verificar a capacidade do nó?
k get nodes
k describe node <node-name>
k top nodes

# CPU:
# Expresso como um número de vCPUs ou em milicores
# 100m (10% de uma CPU) = millicpu ou millicore
# 0,1 (10% de uma CPU)
# Memória:
# Expressas em M/G, por exemplo, 500M
```
[Menu](#-menu)

# 🚀 Criar objeto - Limites de recursos

```bash

# Essa configuração garante que o contêiner tenha acesso garantido a uma quantidade mínima de recursos, ao mesmo tempo em que impede que ele consuma mais do que os limites especificados, protegendo outras cargas de trabalho no nó. Os parâmetros de recursos também podem ser definidos no nível do Pod.

k explain
k explain deployment.spec
k explain deployment.spec.template
k explain deployment.spec.template.spec
k explain deployment.spec.template.spec.containers
k explain deployment.spec.template.spec.containers.resources
k explain deployment.spec.template.spec.containers.resources.requests

# Cgroup => Limites de recursos do contêiner
#
# Os Cgroups (Grupos de Controle) são um recurso do kernel do Linux que permite:
# - Limitar CPU
# - Limitar memória
# - Limitar E/S
# - Controle o número de processos
# - Medir o consumo
#
# Os ambientes de execução de contêineres (Docker, containerd, CRI-O) utilizam cgroups para impor esses limites.

# Unidades nos manifestos YAML
# 100m (10% de uma CPU) milicpu / milicore
# 0,1  (10% de uma CPU)
# A memória é expressa em M/G, por exemplo, 500M

# Se o contêiner exceder seu limite de memória (512M, no exemplo abaixo)
# 👉 O kernel executa o OOM Killer
# 👉 O contêiner é encerrado

# Mas e se você não definir um limite?
# 👉 O contêiner pode consumir toda a memória do nó
# 👉 Isso pode causar um erro de memória insuficiente (OOM) em todo o nó
# 👉 Isso pode fazer com que outros Pods sejam encerrados

apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
  name: nginx-paulo
spec:
  replicas: 2
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
    spec:
      containers:
      - image: nginx
        name: nginx
        resources:
          requests:
            cpu: 100m
            memory: 64M
          limits:
            cpu: 1
            memory: 512M

```
[Menu](#-menu)

# 🚀 Criar objeto - ReplicaSet

```bash
# É um objeto de cluster responsável por garantir que um número específico de Pods esteja sempre em execução.

# Um ReplicaSet gerencia o ciclo de vida dos Pods, garantindo que o número especificado de réplicas esteja em execução e lidando com falhas:
# Se um Pod falhar ou for excluído, o ReplicaSet cria automaticamente um substituto.

# Recuperar o manifesto
k neat <<< $(k get deployment nginx-paulo -o yaml)

k get rs
NAME                    DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4   1         1         1       12m

# A alteração da imagem força a criação de um novo ReplicaSet.
k neat <<< $(k get deployment nginx-paulo -o yaml) | sed 's/image: nginx/image: httpd/' | k apply -f -

k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    0         0         0       14m
nginx-paulo-7bd98bdb44   1         1         1       26s

# O ReplicaSet, cujo tamanho foi reduzido a zero, é mantido para fins de rollback.
# Os Deployments são o que criam os ReplicaSets.
#
# Como um ReplicaSet sabe quais Pods gerenciar?
# R: As etiquetas orientam o ReplicaSet, permitindo que ele identifique os Pods que gerencia.
# As etiquetas também são usadas para direcionar um Pod a um determinado worker.
# O Deployment gerencia os Pods que possuem um determinado rótulo, por meio do matchLabels.
#
# Escopo da etiqueta em um Deployment

apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
    environment: development
  name: nginx-paulo
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
    spec:
      containers:
      - image: httpd
        name: nginx

# Mostrar rótulos apenas no nível de Deployment
k get deployment --show-labels
NAME          READY   UP-TO-DATE   AVAILABLE   AGE   LABELS
nginx-paulo   1/1     1            1           27m   app=nginx-paulo,environment=development

k get pods --show-labels
NAME                           READY   STATUS    RESTARTS   AGE   LABELS
nginx-paulo-7bd98bdb44-p9qk8   1/1     Running   0          15m   app=nginx-paulo,pod-template-hash=7bd98bdb44

# Para adicionar um rótulo ao Pod, defina-o em spec.template.metadata.labels

# Definir rótulos no nível do Pod

apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
    environment: development
  name: nginx-paulo
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
        environment: development
    spec:
      containers:
      - image: httpd
        name: nginx

# Filtragem por rótulo
k get pod -l app=nginx-paulo
k get pod -n kube-system -l k8s-app=kube-dns


#**********************************************************************
# Criar

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: rs-one
spec:
  replicas: 2
  selector:
    matchLabels:
      system: ReplicaOne
  template:
    metadata:
      labels:
        system: ReplicaOne
    spec:
      containers:
      - name: nginx
        image: nginx:1.22.1
        ports:
        - containerPort: 80
EOF

# Verificar
kubectl describe rs rs-one
Name:         rs-one
Namespace:    default
Selector:     system=ReplicaOne
...

# Excluir
kubectl delete rs rs-one --cascade=orphan
replicaset.apps "rs-one" deleted

# Verifique se os Pods ainda estão em execução
kubectl get po
NAME           READY   STATUS    RESTARTS   AGE
rs-one-2p9x4   1/1     Running   0          7m
rs-one-3c6pb   1/1     Running   0          7m

kubectl get po -L system
NAME           READY   STATUS    RESTARTS   AGE   SYSTEM
rs-one-2p9x4   1/1     Running   0          7m    ReplicaOne
rs-one-3c6pb   1/1     Running   0          7m    ReplicaOne

# O ReplicaSet não existe mais
kubectl describe rs rs-one
Error from server (NotFound): replicasets.apps "rs-one" not found

# Recriar
cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: rs-one
spec:
  replicas: 2
  selector:
    matchLabels:
      system: ReplicaOne
  template:
    metadata:
      labels:
        system: ReplicaOne
    spec:
      containers:
      - name: nginx
        image: nginx:1.22.1
        ports:
        - containerPort: 80
EOF

# Agora vamos isolar um Pod de seu ReplicaSet. Comece editando o rótulo de um Pod: altere o rótulo "system:" de ReplicaOne para IsolatedPod.

kubectl edit pod rs-one-c2qs9
# ou
kubectl get pod rs-one-c2qs9 -o yaml
# ou
kubectl label pod rs-one-c2qs9 system=IsolatedPod --overwrite
# ou
kubectl label pod rs-one-c2qs9 system=ReplicaOne --overwrite
# ou
kubectl patch pod rs-one-c2qs9 -p '{"metadata":{"labels":{"system":"IsolatedPod"}}}'

kubectl get rs
kubectl get po -L system
NAME           READY   STATUS    RESTARTS   AGE   SYSTEM
rs-one-2p9x4   1/1     Running   0          7m    IsolatedPod
rs-one-3c6pb   1/1     Running   0          7m    ReplicaOne
rs-one-6ydhe   1/1     Running   0          10s   ReplicaOne

kubectl delete rs rs-one

k get po
NAME           READY   STATUS    RESTARTS   AGE
rs-one-2p9x4   1/1     Running   0          7m

kubectl delete pod -l system=IsolatedPod

# Perguntas
# 1) Por que os Pods permanecem ativos após a exclusão do ReplicaSet?
--cascade=orphan

It deletes the ReplicaSet, but not its children (the Pods).

The ReplicaSet has an ownerReference on the Pods:
ownerReferences:
- kind: ReplicaSet
  name: rs-one

Without "orphan", the Pods would have been deleted too.

# 2) Quando o ReplicaSet é recriado, ele não deveria criar novos Pods?
Desired: 2 Pods
Existing: 2 Pods
There are already 2 matching Pods, so nothing needs to be created.

# 3) O novo ReplicaSet gerencia os Pods antigos criados pelo primeiro ReplicaSet?
Yes. The orphaned Pods kept the label, which lets the new ReplicaSet find them.
selector:
  matchLabels:
    system: ReplicaOne

# 4) Quando um Pod fica isolado, um terceiro é criado. Por quê? Isso tem a ver com o número de réplicas?
Pod A -> system=ReplicaOne
Pod B -> system=ReplicaOne

Controlled total = 2

Pod A -> system=ReplicaOne
Pod B -> system=IsolatedPod

Controlled total = 1

so a new Pod is created:
Pod A -> ReplicaOne
Pod B -> IsolatedPod
Pod C -> ReplicaOne

# 5) Por que a alteração no rótulo fez com que o Kubernetes passasse a tratar esse Pod como se ele não fizesse mais parte do ReplicaSet?
Because the ReplicaSet controls Pods through matchLabels:
selector:
  matchLabels:
    system: ReplicaOne

# 6) Posso dizer que o Pod renomeado foi desvinculado do ReplicaSet?
Yes. After the change, the Pod no longer matches the selector.

```
[Menu](#-menu)

# 🚀 Criar objeto - Implementação do ReplicaSet

```bash

# Quais são meus ReplicaSets?
k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    0         0         0       38m
nginx-paulo-7bd98bdb44   1         1         1       24m

# Histórico de implementações
k rollout history deployment/nginx-paulo
deployment.apps/nginx-paulo
REVISION  CHANGE-CAUSE
1         <none>
2         <none>

# Se você quiser acompanhar um rollout em tempo real
watch k rollout status deployment/nginx-paulo

# Reverter para a versão anterior
k rollout undo deployment/nginx-paulo --to-revision=1
deployment.apps/nginx-paulo rolled back

# Verifique o histórico de implementações novamente
k rollout history deployment/nginx-paulo
deployment.apps/nginx-paulo
REVISION  CHANGE-CAUSE
2         <none>
3         <none>

# Quais são meus ReplicaSets?
k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    1         1         1       42m
nginx-paulo-7bd98bdb44   0         0         0       28m

# Verifique se voltou para a imagem do nginx.
k get pods nginx-paulo-78455bbb4-pssgv -o yaml | grep image:

# Como faço para ver o conteúdo de uma revisão?
k rollout history deployment/nginx-paulo --revision=2

deployment.apps/nginx-paulo with revision #2
Pod Template:
  Labels:	app=nginx-paulo
	pod-template-hash=7bd98bdb44
  Containers:
   nginx:
    Image:	httpd
    Port:	<none>
    Host Port:	<none>
    Environment:	<none>
    Mounts:	<none>
  Volumes:	<none>
  Node-Selectors:	<none>
  Tolerations:	<none>

# Como posso saber qual revisão está em execução?

k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    0         0         0       38m
nginx-paulo-7bd98bdb44   1         1         1       24m

k get rs nginx-paulo-78455bbb4 -o yaml | grep deployment.kubernetes.io/revision
  deployment.kubernetes.io/revision: "3"
  deployment.kubernetes.io/revision-history: "1"

# Reiniciar todos os Pods do Deployment nginx-paulo
k rollout restart deployment/nginx-paulo


# É possível pausar o rollout de uma implantação para fazer várias alterações
kubectl rollout pause deployment/ghost

# Faça as alterações (por exemplo, edite a imagem ou os recursos) e, em seguida, retome o rollout
kubectl rollout resume deployment/ghost

# Adicionar uma etiqueta a um nó de worker
kubectl label node <node-name> disktype=ssd

....
spec:
  template:
    spec:
      containers:
      - image: nginx:1.25
        name: nginx
      nodeSelector:
        disktype: ssd


kubectl patch ds ds-two --type merge -p '{"spec":{"template":{"spec":{"containers":[{"name":"nginx","image":"nginx:1.26-alpine"}]}}}}'

kubectl set image ds/ds-two nginx=nginx:1.26-alpine

```

[Menu](#-menu)

# 🚀 Criar objeto - Rollout maxSurge / maxUnavailable

```bash
# Por padrão, um rollout adiciona 25% a mais de Pods (nova versão) e, à medida que esses
# Pods ficam em bom estado, ele encerra a mesma proporção (25%) dos Pods do ReplicaSet
# antigo.

# Resumo:
# Inicie 25% de novos Pods
# Encerrar 25% dos Pods antigos

# Imagine que tenhamos 100 Pods em execução. Nesse cenário, seriam iniciados mais 25%, de modo que teríamos 125 Pods em execução.
# Somente quando esses novos Pods estiverem em bom estado é que os 25 Pods antigos serão encerrados.
# Suponha que você queira personalizar o comportamento do rollout quando uma nova versão for colocada em produção:

# O que você precisa ter em mente:

# maxSurge => número máximo de Pods que podem ser criados além da contagem desejada durante um rollout. Por exemplo, se a contagem desejada for 100
# e, se o maxSurge for 100%, essa opção criaria 100 novos Pods.
# Resultando em:
# 100 Pods (conjunto de réplicas antigo) + 100 Pods (conjunto de réplicas novo) = 200 Pods

# maxUnavailable => número de Pods que podem ficar indisponíveis durante um rollout.
# Se definido como 0, nenhum Pod será desativado até que os novos estejam em bom estado.

# Campo que define a estratégia de implantação (documentação)
k explain deployment.spec.strategy
k explain deployment.spec.strategy.rollingUpdate


# Uma boa estratégia
# Não desative nenhum Pod até que os Pods do novo ReplicaSet estejam em bom estado
# Substitua-os gradualmente

apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
    environment: development
  name: nginx-paulo
spec:
  strategy:
    rollingUpdate:
      maxSurge: 10%
      maxUnavailable: 0
  replicas: 5
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
        environment: development
    spec:
      containers:
      - image: nginx
        name: nginx

# Alterar a estratégia
kubectl edit deploy webserver

...
strategy:
  rollingUpdate:
    maxSurge: 25%
    maxUnavailable: 25%
  type: RollingUpdate
...

# para

....
strategy:
  rollingUpdate:              # <-- remove this line
    maxSurge: 25%             # <-- remove this line
    maxUnavailable: 25%       # <-- remove this line
  type: Recreate              # <-- Edit this line
....

kubectl patch deploy webserver --type merge -p '{"spec":{"strategy":{"type":"Recreate","rollingUpdate":null}}}'


# 1. StatefulSets (spec.updateStrategy.type)
👉 RollingUpdate (padrão):
Updates Pods one by one, in reverse order (from highest index to lowest).
This is the default behavior.

👉 OnDelete:
The controller does not update Pods automatically. When you change the manifest, nothing happens until you manually delete a Pod.
When the old Pod is deleted, Kubernetes creates the new one with the updated version.

# 2. DaemonSets (spec.updateStrategy.type)
👉 RollingUpdate (padrão):
Updates the Pods on the cluster nodes gradually, respecting the maxSurge and maxUnavailable limits.

👉 OnDelete:
As with StatefulSets, the new template is only applied to a node when the old Pod of that specific node is manually deleted.

Example:
k get ds ds-one -o yaml | grep -A 4 updateStrategy:
k patch ds ds-one --type merge -p '{"spec":{"updateStrategy":{"type":"OnDelete"}}}'

# 3. Deployments (spec.strategy.type)
👉 RollingUpdate:
Gradual update (default).

👉 Recriar:
Kills all old Pods at once before creating new ones (there is no OnDelete for Deployments).

```
[Menu](#-menu)

# 🚀 Criar objeto - Sondas de Liveness/Readiness

```bash
#==================================================
# ReadinessProbe => Pronto para receber tráfego.
#==================================================
#
# O teste de prontidão verifica se uma solicitação GET para uma rota como "/health" é bem-sucedida (por exemplo, código de status 200) antes que o Pod comece a receber tráfego; somente então o Pod muda para 1/1. A verificação é feita a partir da inicialização do Pod.

#==================================================
# LivenessProbe => Garante que o aplicativo ainda esteja ativo.
#==================================================
#
# O teste de atividade monitora essa rota "/health" durante todo o ciclo de vida do Pod para garantir que o aplicativo ainda esteja ativo.
# Se o aplicativo travar por algum motivo, a sonda falhará e o contêiner será
# reiniciado para que possa retornar ao estado 1/1.


k explain deployment.spec.template.spec.containers

k explain deployment.spec.template.spec.containers.readinessProbe

k explain deployment.spec.template.spec.containers.readinessProbe.httpGet

k explain deployment.spec.template.spec.containers.livenessProbe

# Simulação do cenário — Readiness

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
    environment: development
  name: nginx-paulo
spec:
  strategy:
    rollingUpdate:
      maxSurge: 10%
      maxUnavailable: 0
  replicas: 1
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
        environment: development
    spec:
      containers:
      - image: nginx
        name: nginx
        readinessProbe:
          httpGet:
            path: "/health"
            port: 80
EOF

# Mesmo estando em execução, o Pod não estará disponível até que o status seja 1/1
# Por que permanece em 0/1?
# A rota /health não existe no nginx, portanto, este Pod nunca ficará em 1/1
#
k get pods
NAME                           READY   STATUS    RESTARTS   AGE
nginx-paulo-5fd456976b-fffr6   0/1     Running   0          8s

k describe pod nginx-paulo-5fd456976b-fffr6 | grep -A 20 "Events"
Events:
  Type     Reason     Age                   From               Message
  ----     ------     ----                  ----               -------
  Normal   Scheduled  4m49s                 default-scheduler  Successfully assigned default/nginx-paulo-5fd456976b-fffr6 to worker01
  Normal   Pulling    4m48s                 kubelet            Pulling image "nginx"
  Normal   Pulled     4m47s                 kubelet            Successfully pulled image "nginx" in 1.292s (1.292s including waiting). Image size: 62944796 bytes.
  Normal   Created    4m47s                 kubelet            Created container: nginx
  Normal   Started    4m47s                 kubelet            Started container nginx
  Warning  Unhealthy  74s (x25 over 4m47s)  kubelet            Readiness probe failed: HTTP probe failed with statuscode: 404


# A correção consiste em alterar o caminho para "/"

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-paulo
    environment: development
  name: nginx-paulo
spec:
  strategy:
    rollingUpdate:
      maxSurge: 10%
      maxUnavailable: 0
  replicas: 1
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
        environment: development
    spec:
      containers:
      - image: nginx
        name: nginx
        readinessProbe:
          httpGet:
            path: "/"
            port: 80
        livenessProbe:
          httpGet:
            path: "/"
            port: 80
EOF

k get pods
NAME                           READY   STATUS    RESTARTS   AGE
nginx-paulo-699b6ff548-sprc2   1/1     Running   0          59s

# Para simular uma falha no teste de atividade, removeremos o arquivo index.html do nginx para gerar um erro.
k exec -it nginx-paulo-699b6ff548-sprc2 -- bash -c "rm -f /usr/share/nginx/html/index.html"

# Os erros aparecerão nos logs; o teste de atividade tenta 3 vezes e, em seguida, reinicia o contêiner.
k get pods -w
nginx-paulo-699b6ff548-sprc2   0/1     Running   1 (2s ago)   2m3s

# Boas práticas

k explain deployment.spec.template.spec.containers
k explain deployment.spec.template.spec.containers.env

https://12factor.net/


# Outro exemplo
spec:
  containers:
  - name: my-php-container
    image: your-image:tag
    ports:
    - containerPort: 8080

    startupProbe:
      httpGet:
        path: /
        port: 8080
      initialDelaySeconds: 5  # Wait 5 seconds before the first check.
      periodSeconds: 5        # Check every 5 seconds
      failureThreshold: 6     # Try 6 times (30 seconds in total) before giving up.

    # Sonda de Liveness: Só começa a ser executada DEPOIS que a sonda de inicialização for bem-sucedida.
    livenessProbe:
      httpGet:
        path: /
        port: 8080
      periodSeconds: 10
      timeoutSeconds: 3

```
[Menu](#-menu)

# 🚀 Criar objeto - DaemonSet

```bash
#=====================================================================
# Recursos:
# DaemonSet => 1 Pod em cada nó (geralmente coletores de logs)
# Um DaemonSet não define um número de réplicas em seu manifesto.
# O número de Pods é igual ao número de nós (elegíveis) no cluster.
# Desde o Kubernetes 1.12, os Pods do DaemonSet são alocados pelo kube-scheduler
# padrão (o controlador do DaemonSet adiciona uma afinidade de nó para cada nó
# de destino).
#
# Casos de uso:
# Coletor de logs => precisa ser executado no nível do host.
# CNI => é executado no nível do host.
# Patching => aplique um patch específico a cada nó.
#=====================================================================

# Para os logs, a pasta /var/log do host geralmente é montada no Pod do DaemonSet

# Um DaemonSet é um controlador do Kubernetes projetado para garantir que um Pod específico seja executado em todos os nós elegíveis de um cluster.
# Os DaemonSets são ideais para tarefas em nível de sistema, como a execução de agentes de registro (por exemplo, Fluentd), coletores de métricas (por exemplo, Prometheus Node Exporter) ou ferramentas de segurança.


kubectl get nodes --show-labels | tr ',' '\n'

NAME       STATUS   ROLES           AGE     VERSION   LABELS
master01   Ready    control-plane   6d12h   v1.34.4   beta.kubernetes.io/arch=amd64
beta.kubernetes.io/os=linux
kubernetes.io/arch=amd64
kubernetes.io/hostname=master01
kubernetes.io/os=linux
node-role.kubernetes.io/control-plane=
node.kubernetes.io/exclude-from-external-load-balancers=
worker01   Ready    worker          6d12h   v1.34.4   beta.kubernetes.io/arch=amd64
beta.kubernetes.io/os=linux
kubernetes.io/arch=amd64
kubernetes.io/hostname=worker01
kubernetes.io/os=linux
node-role.kubernetes.io/worker=

# O rótulo é exibido assim (kubernetes.io/hostname=worker01), mas na declaração YAML a
# gente escreve assim (kubernetes.io/hostname: "worker01")

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: DaemonSet
metadata:
  labels:
    app: nginx-paulo
    environment: development
  name: nginx-paulo
spec:
  selector:
    matchLabels:
      app: nginx-paulo
  template:
    metadata:
      labels:
        app: nginx-paulo
        environment: development
    spec:
      containers:
      - image: nginx
        name: nginx
      nodeSelector:
        kubernetes.io/hostname: "worker01"
EOF

k get pods
NAME                READY   STATUS    RESTARTS   AGE
nginx-paulo-sr6q2   1/1     Running   0          31s

k get daemonset
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR                     AGE
nginx-paulo   1         1         1       1            1           kubernetes.io/hostname=worker01   57s


# Executar em um nó específico.
k patch daemonset nginx-paulo -p '
spec:
  template:
    spec:
      nodeSelector:
        node-role.kubernetes.io/worker: ""
'
daemonset.apps/nginx-paulo patched


# Mesmo após a correção, o Kubernetes manteve ambas as entradas no "Node Selector".
# Isso ocorre porque o patch não substitui o mapa, mas o mescla. As entradas do nodeSelector são combinadas com "AND", e não com "OR".
#
k get daemonset
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR                                                     AGE
nginx-paulo   1         1         1       1            1           kubernetes.io/hostname=worker01,node-role.kubernetes.io/worker=   2m22s


# Mantenha apenas 1 entrada no nodeSelector
k edit daemonsets nginx-paulo

# NOTA:
# A solução de problemas do DaemonSet é a mesma que para um Pod.
# Não existe o subcomando ( kubectl create daemonset ).
# Um DaemonSet não possui um controlador de nível superior que o gerencie (da mesma forma que um Deployment gerencia ReplicaSets).
# É possível gerá-lo a partir de um Deployment, mas é necessário remover as réplicas e alterar o tipo para DaemonSet.
#
# Isso será implantado em todos os nós
k neat <<< $(k create deployment --image=nginx nginx-paulo --dry-run=client -o yaml) | sed 's/Deployment/DaemonSet/;/replicas:/d' | k apply -f -

# Como nenhum nó foi especificado, o Pod foi agendado em ambos os nós.
k get ds
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR   AGE
nginx-paulo   2         2         2       2            2           <none>          3s


# Executar em um nó específico (Patch).
k patch daemonset nginx-paulo -p '
spec:
  template:
    spec:
      nodeSelector:
        node-role.kubernetes.io/worker: ""
'
daemonset.apps/nginx-paulo patched

# Após aplicar o patch
k get ds
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR                     AGE
nginx-paulo   1         1         1       1            1           node-role.kubernetes.io/worker=   88s

k explain daemonset --recursive | less
k explain daemonset.spec
```
[Menu](#-menu)

# 🚀 Criar objeto - StatefulSet

```bash
# Stateful => depende inteiramente do estado
# Exemplo: um aplicativo autentica usuários, e um usuário conectado possui uma sessão vinculada a um Pod;
# ao ser redirecionado para outro Pod, essa sessão autenticada pode não funcionar.
#
# Armazenar as sessões dos usuários no Redis resolveria esse problema.
#
# O aplicativo é totalmente dependente do estado.
# Quanto mais o aplicativo usa/depende do sistema de arquivos, mais ele é dependente de estado.
#
# A tendência é adaptar o aplicativo para que ele não dependa desse estado e possa ser dimensionado livremente.
#
# NOTA:
# StatefulSet => O dimensionamento deve ser feito com mais cuidado: cada Pod tem seu próprio volume e é dimensionado em ordem. Por exemplo: bancos de dados
# StatefulSet => seus Pods são agendados pelo kube-scheduler
# StatefulSet => uma implantação controlada (rollout): os Pods são sempre iniciados e desativados em ordem, um de cada vez.
# Ex.: Jenkins, Vault
#
# Como identificar um StatefulSet com ( k get pods )?
# O nome do Pod geralmente termina com um sufixo ordinal, por exemplo, jenkins-0
# Os nomes são sempre previsíveis: se meu StatefulSet se chamar nginx, os Pods serão nomeados (nginx-0, nginx-1)
# StatefulSet => cada Pod possui seu próprio PVC
#
# Mesmo que o Pod (nginx-2) pare de funcionar, quando ele voltar a funcionar, somente ele terá acesso a esses dados.
# nginx-1 => PVC do nginx-1
# nginx-2 => PVC do nginx-2
# nginx-3 => nginx-3 pvc
#
#============================================================
# Observações:
# Um detalhe importante: a exposição de um StatefulSet funciona de maneira
# diferente da exposição de um Deployment.
# Um StatefulSet utiliza um Service Headless (um Service do tipo ClusterIP, mas SEM um endereço IP).
# Este Service é um resolvedor de nomes que conhece todas as réplicas (nginx-1, nginx-2, nginx-3); ele não possui um endereço IP próprio.
# Seu DNS retorna os endereços IP de todos os Pods do StatefulSet (nginx-1, nginx-2, nginx-3)
# e o cliente escolhe a qual se conectar.
#============================================================
#
# Cada Pod recebe um nome DNS que não muda, mesmo que o Pod seja reprogramado.
# Por exemplo, o app-0 deve atingir o estado "Running" e "Ready" antes que o Kubernetes inicie o app-1, e assim por diante.
# Essa implementação ordenada (rollout) garante que aplicativos com requisitos rigorosos de inicialização, como bancos de dados em cluster, sejam iniciados de maneira controlada.
# Essa implantação ordenada impede inicializações paralelas, garantindo estabilidade para aplicativos com estado.


# Instalar caminho local
# https://github.com/rancher/local-path-provisioner/tree/master/deploy/chart/local-path-provisioner

git clone https://github.com/rancher/local-path-provisioner.git
cd local-path-provisioner
helm install local-path-storage --create-namespace --namespace local-path-storage ./deploy/chart/local-path-provisioner/
helm list -A

# Listar StorageClass
k get sc -A

# Verificar StorageClass
k describe sc -n local-path-storage local-path

k edit sc -n local-path-storage local-path
storageclass.kubernetes.io/is-default-class: true

# Documentação
# https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/

# Explique a estrutura YAML do modelo de PVC
k explain statefulsets.spec
k explain statefulsets.spec.volumeClaimTemplates
k explain statefulsets.spec.volumeClaimTemplates.spec
k explain statefulsets.spec.volumeClaimTemplates.metadata

# Modos de acesso (link)
k explain statefulsets.spec.volumeClaimTemplates.spec.accessModes

# Recursos de computação (link)
k explain statefulsets.spec.volumeClaimTemplates.spec.resources

#====================================================
# NOTA:
# O próprio StatefulSet cria automaticamente PVCs a partir de volumeClaimTemplates
#====================================================

# Exemplo:
volumeClaimTemplates:
- metadata:
    name: nginx-html
  spec:
    accessModes: [ "ReadWriteOnce" ]
    resources:
      requests:
        storage: 1G


# Agora, na especificação, defina como o volume é montado dentro do contêiner

k explain statefulsets.spec.template.spec.containers
k explain statefulsets.spec.template.spec.containers.volumeMounts

spec:
  containers:
  - image: nginx
    name: nginx
    volumeMounts:
    - name: nginx-html
      mountPath: "/usr/share/nginx/html"

# NOTA:
# A solução de problemas do StatefulSet é a mesma que para um Pod.
# É possível gerá-lo a partir de um Deployment, mas é necessário alterar o tipo para StatefulSet.
# Ao contrário de um Deployment, um StatefulSet cria e remove Pods em ordem.
#
# Consulte o guia sobre (Afinidade)
k taint nodes master01 node-role.kubernetes.io/control-plane=:NoSchedule
k describe node master01 | grep Taint
#
# Gerando os manifestos
k neat <<< $(k create deployment --image=nginx nginx-paulo --dry-run=client -o yaml) | sed 's/Deployment/StatefulSet/'

k neat <<< $(k create service clusterip nginx --clusterip="None" --dry-run=client -o yaml)

cat <<EOF | k apply -f -
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  clusterIP: None
  ports:
  - name: nginx
    port: 80
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  serviceName: "nginx"
  replicas: 2
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        volumeMounts:
        - name: nginx-html
          mountPath: "/usr/share/nginx/html"
  volumeClaimTemplates:
  - metadata:
      name: nginx-html
    spec:
      accessModes: [ "ReadWriteOnce" ]
      resources:
        requests:
          storage: 1G
EOF

NAME      READY   STATUS    RESTARTS   AGE
nginx-0   1/1     Running   0          92s
nginx-1   1/1     Running   0          86s

# ls /var/local-path-provisioner/
#
ssh root@worker01 ls /opt/local-path-provisioner
pvc-5e022a02-521f-4f6b-906b-870992018639_default_nginx-html-nginx-0
pvc-e7a97210-ef2c-488b-979a-9ae4bf75ecdd_default_nginx-html-nginx-1

# Observe que o Service não possui IP.
# Ele cria apenas registros DNS individuais para cada Pod
nginx-0.nginx.default.svc.cluster.local
nginx-1.nginx.default.svc.cluster.local

k get svc nginx
NAME    TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
nginx   ClusterIP   None         <none>        80/TCP    4d4h

# Gravar dados no ponto de montagem nginx-0
kubectl exec -it nginx-0 -- bash -c "echo 'abacate' > /usr/share/nginx/html/index.html"

# k port-forward pod/<pod-name> <my-port>:<app-port>
k port-forward pod/nginx-0 8181:80

# Em outro terminal, o curl sempre retornará "abacate", pois o redirecionamento de porta tem como destino um único Pod.

# Gravar dados no ponto de montagem do nginx-1
kubectl exec -it nginx-1 -- bash -c "echo 'morango' > /usr/share/nginx/html/index.html"

k port-forward svc/nginx 8181:80

# Em outro terminal, o curl sempre retornará "morango": o redirecionamento de porta para um Service ainda seleciona um único Pod.

# Verifique os nomes de host dos contêineres
for i in 0 1; do kubectl exec "nginx-$i" -- sh -c 'hostname'; done

# Teste de DNS
kubectl run -i --tty --image busybox dns-test --restart=Never --rm

# ping -c 2 nginx-1.nginx
PING nginx-1.nginx (10.244.1.52): 56 data bytes
64 bytes from 10.244.1.52: seq=0 ttl=64 time=0.138 ms
64 bytes from 10.244.1.52: seq=1 ttl=64 time=0.194 ms

# ping -c 2 nginx-0.nginx
PING nginx-0.nginx (10.244.1.50): 56 data bytes
64 bytes from 10.244.1.50: seq=0 ttl=64 time=0.110 ms
64 bytes from 10.244.1.50: seq=1 ttl=64 time=0.179 ms

nslookup nginx-0.nginx.default.svc.cluster.local
Server:		10.96.0.10
Address:	10.96.0.10:53

Name:	nginx-0.nginx.default.svc.cluster.local
Address: 10.244.1.50

nslookup nginx-1.nginx.default.svc.cluster.local
Server:		10.96.0.10
Address:	10.96.0.10:53

Name:	nginx-1.nginx.default.svc.cluster.local
Address: 10.244.1.52

# Teste o conteúdo HTML do Nginx
kubectl run -it --image nginx dns-test --rm -- bash

root@dns-test:/# curl nginx-0.nginx
bacate
root@dns-test:/# curl nginx-1.nginx
morango

# Observação: o nome do Service é resolvido sequencialmente para os dois StatefulSet Pods (DNS round-robin)
#
root@dns-test:/# apt update && apt -y install iputils-ping

root@dns-test:/# ping -c 2 nginx
PING nginx.default.svc.cluster.local (10.244.1.57) 56(84) bytes of data.
64 bytes from nginx-1.nginx.default.svc.cluster.local (10.244.1.57): icmp_seq=1 ttl=64 time=0.093 ms
64 bytes from nginx-1.nginx.default.svc.cluster.local (10.244.1.57): icmp_seq=2 ttl=64 time=0.203 ms

root@dns-test:/# ping -c 2 nginx
PING nginx.default.svc.cluster.local (10.244.1.56) 56(84) bytes of data.
64 bytes from nginx-0.nginx.default.svc.cluster.local (10.244.1.56): icmp_seq=1 ttl=64 time=0.139 ms
64 bytes from nginx-0.nginx.default.svc.cluster.local (10.244.1.56): icmp_seq=2 ttl=64 time=0.218 ms


#=============================================================================
# O que acontece se os PVCs não forem criados antes da aplicação do taint?
#=============================================================================

kgp
NAME      READY   STATUS    RESTARTS   AGE
nginx-0   1/1     Running   0          4m19s
nginx-1   0/1     Pending   0          4m16s

k describe pod nginx-1
Events:
  Type     Reason            Age    From               Message
  ----     ------            ----   ----               -------
  Warning  FailedScheduling  3m57s  default-scheduler  0/2 nodes are available: 1 node(s) didn't match PersistentVolume's node affinity, 1 node(s) had untolerated taint(s). no new claims to deallocate, preemption: 0/2 nodes are available: 2 Preemption is not helpful for scheduling.

# Possíveis causas...
# O PVC usa accessModes: [ "ReadWriteOnce" ] e o manifesto não possui afinidade de nó
# explícita; portanto, os PVCs não conseguiram montar facilmente dois volumes diferentes no
# mesmo worker.

k get pvc
k describe pvc nginx-html-nginx-1
k get pv
k describe pv pvc-003a61ee-f231-474a-9902-9300cf230553

# PVC quebrado...
# O problema: o PV possui uma regra de afinidade de nó (master01), mas um taint bloqueia o agendamento no control plane.
k describe pv pvc-003a61ee-f231-474a-9902-9300cf230553
Name:              pvc-003a61ee-f231-474a-9902-9300cf230553
Labels:            <none>
Annotations:       local.path.provisioner/selected-node: master01
                   pv.kubernetes.io/provisioned-by: cluster.local/local-path-storage-local-path-provisioner
Finalizers:        [kubernetes.io/pv-protection]
StorageClass:      local-path
Status:            Bound
Claim:             default/nginx-html-nginx-1
Reclaim Policy:    Delete
Access Modes:      RWO
VolumeMode:        Filesystem
Capacity:          1G
Node Affinity:
  Required Terms:
    Term 0:        kubernetes.io/hostname in [master01]
Message:
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /opt/local-path-provisioner/pvc-003a61ee-f231-474a-9902-9300cf230553_default_nginx-html-nginx-1
    HostPathType:  DirectoryOrCreate
Events:            <none>
#=============================================================================
```
[Menu](#-menu)

# 🚀 Criar objeto - PDB / PodDisruptionBudget

```bash
# É um objeto de cluster que limita o número de Pods que podem ficar indisponíveis ao mesmo tempo (durante interrupções voluntárias)
# Usado principalmente com StatefulSets

k api-resources | grep disrup
poddisruptionbudgets                pdb          policy/v1                         true         PodDisruptionBudget

# Com esse recurso, posso informar ao Kubernetes que desejo que 90% dos meus Pods estejam sempre disponíveis,
# ou quantas réplicas indisponíveis posso tolerar; por exemplo, se eu tiver 3 réplicas, posso tolerar a perda
# de, no máximo, 2.
#
# Protege a carga de trabalho quando um nó é esvaziado
#
# Documentação:
https://kubernetes.io/docs/tasks/run-application/configure-pdb/

k explain poddisruptionbudget
k explain poddisruptionbudget.spec

# maxUnavailable => número máximo de Pods que aceito como indisponíveis
# minAvailable   => número mínimo de Pods que devem permanecer disponíveis

# Verifique se existe algum PDB
k get pdb

# Verificar os rótulos do meu pod
k get pod --show-labels
NAME      READY   STATUS    RESTARTS      AGE   LABELS
nginx-0   1/1     Running   1 (27m ago)   47h   app=nginx,apps.kubernetes.io/pod-index=0,controller-revision-hash=nginx-6cb5bc47cd,statefulset.kubernetes.io/pod-name=nginx-0
nginx-1   1/1     Running   1 (27m ago)   47h   app=nginx,apps.kubernetes.io/pod-index=1,controller-revision-hash=nginx-6cb5bc47cd,statefulset.kubernetes.io/pod-name=nginx-1

# A mesma lista, mais fácil de ler
kubectl get pod --show-labels | tr ',' '\n'


#========================================================================
# COM ESTA CONFIGURAÇÃO, NENHUM POD PODE FICAR INDISPONÍVEL.
#========================================================================
cat <<EOF | k apply -f -
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: nginx-pdb
spec:
  maxUnavailable: 0
  selector:
    matchLabels:
      app: nginx
EOF

k get pdb
NAME        MIN AVAILABLE   MAX UNAVAILABLE   ALLOWED DISRUPTIONS   AGE
nginx-pdb   N/A             0                 0                     6s

# O comando drain first isola o nó (marca-o para que não aceite novos Pods) e, em seguida, inicia
# a remoção (pega todos os Pods em execução nesse worker e os transfere para outro nó).
# Os Pods do StatefulSet não puderam ser removidos devido à regra do PDB.
#
k drain worker01 --ignore-daemonsets --delete-emptydir-data
node/worker01 cordoned
Warning: ignoring DaemonSet-managed Pods: kube-flannel/kube-flannel-ds-zzgvm, kube-system/kube-proxy-fg27m, metallb-system/metallb-speaker-rhs68
evicting pod local-path-storage/local-path-storage-local-path-provisioner-f555d4fc6-l4n2q
evicting pod default/nginx-1
evicting pod default/nginx-0

# O nó foi marcado como não agendável
k get nodes
NAME       STATUS                     ROLES           AGE   VERSION
master01   Ready                      control-plane   12d   v1.34.4
worker01   Ready,SchedulingDisabled   worker          12d   v1.34.4

# Pods ainda em execução
k get pods
NAME      READY   STATUS    RESTARTS      AGE
nginx-0   1/1     Running   1 (38m ago)   2d
nginx-1   1/1     Running   1 (38m ago)   2d

# Para corrigir isso, exclua o PDB
k delete pdb nginx-pdb

# Agora o drain funciona
k drain worker01 --ignore-daemonsets --delete-emptydir-data
node/worker01 already cordoned
Warning: ignoring DaemonSet-managed Pods: kube-system/kindnet-6vxfh, kube-system/kube-proxy-jrxg8, metallb-system/metallb-speaker-9vkng
evicting pod default/nginx-1
pod/nginx-1 evicted
node/worker01 drained

# Quando terminar, torne o nó novamente agendável
k uncordon worker01
node/worker01 uncordoned

k get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   12d   v1.34.4
worker01   Ready    worker          12d   v1.34.4
```

[Menu](#-menu)

# 🚀 Criar objeto - Jobs

```bash

# Os Jobs são projetados para executar um número específico de Pods até a conclusão.

• parallelism
# Especifica o número de pods que podem ser executados simultaneamente.

• completions
# Define o número de execuções bem-sucedidas do pod necessárias para que o Job seja concluído.

# Os CronJobs incluem um campo .spec.concurrencyPolicy que define como as tarefas (Jobs) que se sobrepõem são tratadas:

• Permitir (padrão) – vários Jobs podem ser executados simultaneamente

• Proibir – ignora um novo Job se o anterior ainda estiver em execução

• Substituir – cancela o Job em execução e inicia o novo

# Jobs em lote (executados uma vez)
# Job => executa um Pod => enquanto está em execução, seu status é "Running" => ao terminar, passa para Completed => concluído
#
k get job -A

# Por padrão, o CronJobs mantém os últimos 3 Jobs executados com sucesso (visíveis com o comando k get pods)

# Doc
https://kubernetes.io/docs/concepts/workloads/controllers/job/

k api-resources | grep jobs
k explain
k explain jobs.spec
k explain jobs.spec.ttlSecondsAfterFinished
k explain jobs.spec.template
k explain jobs.spec.template.spec.restartPolicy

# Manifesto
k neat <<< $(k create job my-job --image=alpine --dry-run=client -o yaml)

apiVersion: batch/v1
kind: Job
metadata:
  name: my-job
spec:
  template:
    spec:
      containers:
      - image: alpine
        name: my-job
      restartPolicy: Never

#============================================================================================
# Um Job é imutável: uma vez criado, não é possível reaplicar o manifesto para alterar seu modelo.
# Você precisa excluir primeiro o Job antigo.
#
#============================================================================================

cat > Dockerfile <<EOF
FROM alpine
WORKDIR /app
RUN apk update && \
  apk add bash
COPY script.sh .
RUN chmod +x script.sh
CMD [ "bash","script.sh" ]
EOF

cat > script.sh <<EOF
#!/usr/bin/env bash
for _ in {1..10}; do echo "\$(date +%Y-%m-%d-%H:%M:%S) - Output..." && sleep 1; done
EOF

docker login
docker build -t prgs/alpine-jobs:latest .
docker push prgs/alpine-jobs:latest
docker run -it --rm prgs/alpine-jobs:latest bash -c "./script.sh"
2026-03-06-14:16:38 - Output...
2026-03-06-14:16:39 - Output...
2026-03-06-14:16:40 - Output...
2026-03-06-14:16:41 - Output...
2026-03-06-14:16:42 - Output...
2026-03-06-14:16:43 - Output...
2026-03-06-14:16:44 - Output...
2026-03-06-14:16:45 - Output...
2026-03-06-14:16:46 - Output...
2026-03-06-14:16:47 - Output...


k neat <<< $(k create job my-job --image=prgs/alpine-jobs:latest --dry-run=client -o yaml) | k apply -f -
k get job
NAME     STATUS     COMPLETIONS   DURATION   AGE
my-job   Complete   1/1           11s        12s

# Logs
k logs jobs/my-job
2026-03-05-11:17:32 - Output...

k neat <<< $(k create job my-job2 --image=prgs/alpine-jobs:latest --dry-run=client -o yaml) | k apply -f -
k get job -w
my-job    Complete             1/1           11s        2m13s
my-job2   Running              0/1           0s         0s
my-job2   Running              0/1           4s         4s
my-job2   Running              0/1           5s         5s
my-job2   SuccessCriteriaMet   0/1           6s         6s
my-job2   Complete             1/1           6s         6s

# Outra maneira de visualizar os registros
# Obter o nome do Pod criado pelo Job
k logs $(k get pods -l job-name=my-job2 -o name)

#=====================================
# Exemplo 01
cat <<EOF | k apply -f -
apiVersion: batch/v1
kind: Job
metadata:
  name: sleepy
spec:
  template:
    spec:
      containers:
      - name: resting
        image: busybox
        command: ["/bin/sleep"]
        args: ["3"]
      restartPolicy: Never
EOF


kubectl describe jobs.batch sleepy

# Campos a serem observados
* backoffLimit
* completions
* parallelism

Name:             sleepy
Namespace:        default
Selector:         batch.kubernetes.io/controller-uid=494ec248-c9cd-4e5f-86ac-833fe405cc8f
Labels:           batch.kubernetes.io/controller-uid=494ec248-c9cd-4e5f-86ac-833fe405cc8f
                  batch.kubernetes.io/job-name=sleepy
                  controller-uid=494ec248-c9cd-4e5f-86ac-833fe405cc8f
                  job-name=sleepy
Annotations:      <none>
Parallelism:      1
Completions:      1
Completion Mode:  NonIndexed
Suspend:          false
Backoff Limit:    6
Start Time:       Sat, 02 May 2026 05:18:45 +0000
Completed At:     Sat, 02 May 2026 05:18:52 +0000
Duration:         7s
Pods Statuses:    0 Active (0 Ready) / 1 Succeeded / 0 Failed
<output_omitted>

#=====================================
# Exemplo 02
#
# Altere completions para 5
#
cat <<EOF | k apply -f -
apiVersion: batch/v1
kind: Job
metadata:
  name: sleepy
spec:
  completions: 5
  template:
    spec:
      containers:
      - name: resting
        image: busybox
        command: ["/bin/sleep"]
        args: ["3"]
      restartPolicy: Never
EOF

k get jobs
NAME     STATUS    COMPLETIONS   DURATION   AGE
sleepy   Running   0/5           6s         6s

k get pods
NAME           READY   STATUS      RESTARTS   AGE
sleepy-dltbr   0/1     Completed   0          8s
sleepy-xn582   1/1     Running     0          5s
sleepy-xnfg2   1/1     Running     0          5s
sleepy-xnfh5   1/1     Running     0          5s
sleepy-vbg84   1/1     Running     0          5s

k get jobs
NAME     STATUS    COMPLETIONS   DURATION   AGE
sleepy   Running   5/5           6s         6s

k get pods
NAME           READY   STATUS      RESTARTS   AGE
sleepy-dltbr   0/1     Completed   0          8s
sleepy-xn582   0/1     Completed   0          5s
sleepy-xnfg2   0/1     Completed   0          5s
sleepy-xnfh5   0/1     Completed   0          5s
sleepy-vbg84   0/1     Completed   0          5s

#=====================================
# Exemplo 03
# Altere o número de conclusões para 5 e o paralelismo para 2
#
cat <<EOF | k apply -f -
apiVersion: batch/v1
kind: Job
metadata:
  name: sleepy
spec:
  completions: 5
  parallelism: 2
  template:
    spec:
      containers:
      - name: resting
        image: busybox
        command: ["/bin/sleep"]
        args: ["3"]
      restartPolicy: Never
EOF

k get pods
NAME           READY   STATUS              RESTARTS      AGE
sleepy-dltbr   0/1     ContainerCreating      0          0s
sleepy-xn582   0/1     ContainerCreating      0          0s
sleepy-xnfg2   0/1     Completed              0          5s
sleepy-xnfh5   0/1     Completed              0          5s
sleepy-vbg84   0/1     Completed              0          5s

k get jobs
NAME     STATUS    COMPLETIONS   DURATION   AGE
sleepy   Running   5/5           6s         6s

#=====================================
# Exemplo 04
# Defina o número de execuções como 5, o paralelismo como 2 e o parâmetro activeDeadlineSeconds como 15
#
#
# Adicione um parâmetro que interrompa o Job após um determinado número de segundos: defina activeDeadlineSeconds como 15.
# O Job e todos os seus Pods serão encerrados após 15 segundos de execução. Também aumentamos o argumento "sleep" para 5, para garantir que o Job não termine por conta própria antes do tempo.
# Certifique-se de que .spec.activeDeadlineSeconds esteja no nível da especificação do Job (acima da linha .spec.template).
#
# Ele deve ser executado por 15 segundos, concluir 2/5 ou 3/5 das tarefas e, em seguida, parar sem concluir mais nenhuma.
#

cat <<EOF | k apply -f -
apiVersion: batch/v1
kind: Job
metadata:
  name: sleepy
spec:
  completions: 5
  parallelism: 2
  activeDeadlineSeconds: 15
  template:
    spec:
      containers:
      - name: resting
        image: busybox
        command: ["/bin/sleep"]
        args: ["5"]
      restartPolicy: Never
EOF

kubectl get jobs
NAME     STATUS    COMPLETIONS   DURATION   AGE
sleepy   Running   2/5           11s        11s

kubectl get pods
NAME           READY   STATUS      RESTARTS   AGE
sleepy-dxxxx   1/1     Running        0        3s
sleepy-xyyyy   1/1     Running        0        3s

kubectl get pods
NAME           READY   STATUS      RESTARTS   AGE
sleepy-dxxxx   0/1     Completed      0        8s
sleepy-xyyyy   0/1     Completed      0        5s

kubectl get job sleepy -o yaml
<output_omitted>
status:
  conditions:
  - lastProbeTime: 2026-03-23T10:48:002
    lastTransitionTime: 2026-03-23T10:48:002
    message: Job was active longer than specified deadline
    reason: DeadlineExceeded
    status: "True"
    type: Failed
  failed: 2
  startTime: 2026-03-23T10:48:002
  succeeded: 3

```

[Menu](#-menu)

# 🚀 Criar objeto - CronJobs

```bash
# E se eu precisar executar isso todos os dias?
# CronJob => cria o Job => cria o Pod (em execução) => ao terminar, passa para o estado Completed
#
# Exemplo

https://github.com/mateusmuller/elasticsearch-delete-indices-7-days

k get cronjob -A

k explain cronjobs.spec

k neat <<< $(k create cronjob my-cronjob --image=prgs/alpine-jobs:latest --schedule="*/1 * * * *" --dry-run=client -o yaml) | k apply -f -

k get cronjob
k get job
k get pods -

# Outra maneira de visualizar os registros
# Obter o nome do Pod criado pelo Job
k logs my-cronjob-29546778-4fr8t
2026-03-06-14:18:01 - Output...
2026-03-06-14:18:02 - Output...
2026-03-06-14:18:03 - Output...
2026-03-06-14:18:05 - Output...
2026-03-06-14:18:06 - Output...
2026-03-06-14:18:07 - Output...
2026-03-06-14:18:08 - Output...
2026-03-06-14:18:09 - Output...
2026-03-06-14:18:10 - Output...
2026-03-06-14:18:11 - Output...

# Obter o Job mais recente dinamicamente
kubectl logs $(kubectl get jobs --sort-by=.metadata.creationTimestamp -o name | tail -1)

# Exemplo 01
#
cat <<EOF | k apply -f -
apiVersion: batch/v1
kind: CronJob
metadata:
  name: sleepy
spec:
  schedule: "*/2 * * * *"
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: resting
            image: busybox
            command: ["/bin/sleep"]
            args: ["3"]
          restartPolicy: Never
EOF

kubectl get cronjobs.batch
kubectl get jobs.batch

NAME     STATUS    COMPLETIONS   DURATION   AGE
sleepy   Completed     1/1         11s      2m54s
sleepy   Completed     1/1         6s       11s

kubectl delete cronjobs.batch sleepy

cat <<EOF | k apply -f -
apiVersion: batch/v1
kind: CronJob
metadata:
  name: sleepy
spec:
  schedule: "*/2 * * * *"
  jobTemplate:
    spec:
      template:
        spec:
          activeDeadlineSeconds: 10
          containers:
          - name: resting
            image: busybox
            command: ["/bin/sleep"]
            args: ["30"]
          restartPolicy: Never
EOF

kubectl get cronjobs.batch
NAME     SCHEDULE      TIMEZONE   SUSPEND   ACTIVE   LAST SCHEDULE   AGE
sleepy   */2 * * * *   <none>     False     4        21s             10m


kubectl get jobs.batch
NAME     STATUS    COMPLETIONS   DURATION     AGE
sleepy   Running     0/1         8m54s      8m54s
sleepy   Running     0/1         4m44s      4m44s
sleepy   Running     0/1         2m54s      2m54s
sleepy   Running     0/1         11s         11s
```

[Menu](#-menu)

# 🚀 Criar objeto - Services ClusterIP

```bash

#  kube-controller-manager => o componente que executa os controladores relacionados ao serviço

# No Kubernetes, o tráfego não vai diretamente para um Pod.
# A comunicação ocorre por meio dos serviços.
# Comunicação interna: 2 Pods no mesmo namespace se comunicam por meio de um ClusterIP Service.
# Um Service é a forma de acessar cargas de trabalho no cluster, seja de dentro ou de fora.
#
# Nome DNS (Descoberta de Services)

# Os Services do Kubernetes usam rótulos e seletores para identificar quais Pods recebem tráfego.
# Rótulos são pares de chave-valor atribuídos aos Pods, e o seletor de um Service
# identifica os Pods com rótulos específicos para direcionar o tráfego a eles.
#
# Como os rótulos podem ser atualizados dinamicamente, eles desempenham um papel fundamental no
# gerenciamento de como os Services se conectam aos Pods durante as atualizações do aplicativo,
# garantindo transições contínuas à medida que os Pods são criados ou encerrados.

# Por exemplo, você pode rotular seus Pods atuais com app=web, version=v1.
# Ao implantar a próxima versão, os novos Pods poderão ser criados com app=web, version=v2.
# Como o Service ainda está configurado para selecionar version=v1, apenas os
# Pods antigos recebem tráfego até que você altere deliberadamente o seletor.
# Depois que os novos Pods forem criados, testados e totalmente inicializados,
# você poderá atualizar o seletor de rótulos do Service para apontar para a
# version=v2.
# Nesse momento, o tráfego é transferido de forma organizada para a nova versão, evitando confusão entre os clientes e garantindo uma transição mais suave.

# IP de cluster
# O Cluster IP destina-se exclusivamente à comunicação interna dentro do cluster.
# Ao criar o Service, você define o seletor, e o Service passa a saber para quais Pods enviar as solicitações.
k get svc kubernetes -o yaml

# name => nome do meu Service (rails-services); o cluster usa esse nome nas consultas de DNS para localizar o Service.
# port => a porta na qual o Service está escutando
# targetPort => a porta na qual o aplicativo escuta. Aqui, tudo o que chega na porta 80 é encaminhado para a porta 3000
# selector => deve corresponder aos Pods do Deployment; ele define para onde as solicitações são enviadas.
# Isso é feito por meio de rótulos
# Exemplo:
--port # (the Service port)
--target-port # (the nginx port inside the container)

k get pods --show-labels
  selector:
    app: nginx

k explain svc.spec
k explain svc.spec.selector ( map => key / value )

# Exemplo:
k neat <<< $(k create service clusterip mymysql --tcp=80:80 --dry-run=client -o yaml)

apiVersion: v1
kind: Service
metadata:
  labels:
    app: mymysql
  name: mymysql
spec:
  ports:
  - name: mymysql-service
    port: 80
  selector:
    app: mymysql

k get svc mymysql
NAME      TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)   AGE
mymysql   ClusterIP   10.108.151.234   <none>        80/TCP    12d

k run --image alpine --rm -it teste-curl sh
/ # ping -c 2 mymysql.default.svc.cluster.local
PING mymysql.default.svc.cluster.local (10.108.151.234): 56 data bytes

/ # ping -c 2 mymysql
PING mymysql (10.108.151.234): 56 data bytes

#************************************************************************
# Como ocorre a resolução de nomes quando estou em outro namespace?
#************************************************************************
#
# Especifique o nome com o namespace (mymysql.default) ou use o FQDN
# Executando um Pod no namespace kube-system
k run --namespace kube-system --image alpine --rm -it teste-curl sh

# Isso funciona
ping -c 2 mymysql.default.svc.cluster.local

# Isto não resolve o nome
ping -c 2 mymysql

#************************************************************************
# Como faço para criar um Service a partir da linha de comando?
#************************************************************************
#
# Criar um Deployment
k create deployment --image=nginx nginx-paulo
k expose deployment nginx-paulo --port=80 --type='ClusterIP' --target-port=80

#************************************************************************
# Como um Service sabe como acessar um Pod?
#************************************************************************
#
# Por meio de endpoints
# A API Endpoints foi descontinuada a partir da versão v1.33; use EndpointSlices em seu lugar
k get endpoints nginx

k get endpointslices.discovery.k8s.io
NAME                ADDRESSTYPE   PORTS     ENDPOINTS                 AGE
demo-bx494          IPv4          <unset>   <unset>                   13d
kubernetes          IPv4          6443      10.100.100.11             14d
mymysql-wvtvv       IPv4          <unset>   <unset>                   12d
nginx-mjb56         IPv4          80        10.244.1.66,10.244.1.67   3d
nginx-paulo-hspkj   IPv4          80        10.244.1.129              5m10s


#************************************************************************
# Como fazer um Deployment Blue-Green
#************************************************************************
#
# ------------- Criar Pod - V1 ---------------

k run nginx-v1 \
  --image=nginx:1.25 \
  --port=80 \
  --dry-run=client -o yaml |
yq '
  .metadata.labels = {
    "app": "web",
    "version": "v1"
  } |
  .spec.containers[0].name = "nginx-v1"
' | k apply -f -

k exec -it nginx-v1 -- bash -c "echo 'v1' > /usr/share/nginx/html/index.html"

# ------------- Criar Pod - V2 ---------------

k run nginx-v2 \
  --image=nginx:1.25 \
  --port=80 \
  --dry-run=client -o yaml |
yq '
  .metadata.labels = {
    "app": "web",
    "version": "v2"
  } |
  .spec.containers[0].name = "nginx-v2"
' | k apply -f -

k exec -it nginx-v2 -- bash -c "echo 'v2' > /usr/share/nginx/html/index.html"

# ------------ Criar Services - V1 --------------

k create service clusterip nginx-service \
  --tcp=80:80 \
  --dry-run=client -o yaml |
yq '
  .spec.selector = {"app": "web", "version": "v1"} |
  .spec.ports[0].name = "nginx-service"
' | k apply -f -


cat <<EOF | kubectl apply -f -
apiVersion: v1
kind: Pod
metadata:
  name: ubuntu
spec:
  containers:
  - name: ubuntu
    image: ubuntu:latest
    command: [ "sleep" ]
    args: [ "infinity" ]
EOF

# ---------------------- Verificar --------------------
k get po
NAME       READY   STATUS    RESTARTS   AGE
nginx-v1   1/1     Running   0          147m
nginx-v2   1/1     Running   0          5m38s
ubuntu     1/1     Running   0          169m

k get svc
NAME            TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
kubernetes      ClusterIP   10.96.0.1      <none>        443/TCP   44m
nginx-service   ClusterIP   10.96.154.207  <none>        80/TCP    2m19s

k exec ubuntu -- /bin/bash -c "apt update && apt install curl -y"
k exec ubuntu -- /bin/bash -c "curl -sSL 10.96.154.207"
v1

# ------------ Atualizar seletor - v2 ----------------

k patch service nginx-service -p '{"spec":{"selector":{"version":"v2"}}}'
service/nginx-service patched

k exec ubuntu -- /bin/bash -c "curl -sSL 10.96.154.207"
v2

```

[Menu](#-menu)

# 🚀 Criar objeto - Services NodePort

```bash
# Raramente usado
# Range => 30000-32767
# Se eu escolher a porta 30000, essa porta será aberta em todos os nós.
# Para acessá-lo, use NodeIP:Porta
# Finalidade: testes e demonstrações

# Isso abrirá e ficará à escuta na porta 30999 em todos os nós de worker e nos control planes (a menos
# que haja alguma configuração de rede muito específica que isole os nós do control plane).

# Os Services do NodePort são construídos com base no ClusterIP, encaminhando o tráfego do IP
# externo do nó e da porta designada para o ClusterIP interno.

# Observe que tanto o intervalo de ClusterIPs quanto o intervalo de NodePorts são configuráveis nas opções de inicialização do servidor da API.
# Definido pelo sinalizador --service-node-port-range.
#
# cat /etc/kubernetes/manifests/kube-apiserver.yaml


kubectl expose deployment/nginx --port=80 --type=NodePort

or

k neat -o yaml <<< $(k create service nodeport mymysql --tcp=30999:80 --dry-run=client -o json | jq '.spec.ports[0].nodePort = 30999')

apiVersion: v1
kind: Service
metadata:
  labels:
    app: mymysql
  name: mymysql
spec:
  ports:
  - name: 30999-80
    nodePort: 30999
    port: 30999
    targetPort: 80
  selector:
    app: mymysql
  type: NodePort
```

[Menu](#-menu)

# 🚀 Criar objeto - Services LoadBalancer

```bash
#
# É comum ter um balanceador de carga por aplicativo.
# Se você usar este Service para disponibilizar seu aplicativo ao público, lembre-se de que cada Service recebe seu próprio balanceador de carga.
# Ideal para TCP/UDP (Camada 4)

# Observação:
# Se você estiver trabalhando na camada de aplicação HTTP (Camada 7), a API
# Gateway (sucessora do Ingress) é a melhor alternativa, pois utiliza um único
# LoadBalancer e cria as rotas de acesso e os endpoints.

# Quando compatível, o provedor de nuvem provisiona um balanceador de carga e direciona o
# tráfego externo para os nós e Pods apropriados, distribuindo as solicitações
# automaticamente.

k neat <<< $(k create service loadbalancer mymysql --tcp=3306:3306 --dry-run=client -o yaml)

apiVersion: v1
kind: Service
metadata:
  labels:
    app: mymysql
  name: mymysql
spec:
  ports:
  - name: 3306-3306
    port: 3306
  selector:
    app: mymysql
  type: LoadBalancer

```

[Menu](#-menu)

# 🚀 Criar objeto - Services ExternalName

```bash
#
# Este é um tipo de serviço em que um CNAME é criado no servidor DNS do Kubernetes.
#
# Services => (CNAME) => DNS
#
# É um serviço utilizado para resolução de nomes.
# Suponha que o AWS RDS forneça uma URL (ponto de extremidade), mas você não queira que seus aplicativos usem
# esse nome de DNS da AWS diretamente, pois, caso ele mude, você terá que reimplantar todos os seus
# aplicativos.
#
# Em vez disso, você pode criar um Service de ExternalName para obter um nome DNS válido dentro do cluster.
#
# Seu Service, por exemplo, "db", é apenas um CNAME para a URL do DNS da AWS; portanto, quando
# a URL do seu banco de dados for alterada, basta atualizar este Service, e seu aplicativo
# continuará funcionando normalmente.
#
# Tudo isso é gerenciado pelo DNS do cluster
k neat <<< $(kubectl create service externalname url-remota --external-name bar.com --dry-run=client -o yaml)

# Resultado
apiVersion: v1
kind: Service
metadata:
  labels:
    app: url-remota
  name: url-remota
spec:
  externalName: paulo-rogerio.github.io
  type: ExternalName

# Aplicar
k neat <<< $(kubectl create service externalname url-remota --external-name paulo-rogerio.github.io --dry-run=client -o yaml) | k apply -f -

k get svc

NAME         TYPE           CLUSTER-IP   EXTERNAL-IP               PORT(S)   AGE
kubernetes   ClusterIP      10.96.0.1    <none>                    443/TCP   119m
url-remota   ExternalName   <none>       paulo-rogerio.github.io   <none>    3s

kubectl run -i --tty --image alpine apline --restart=Never --rm
/ # apk add bind-tools

/ # host paulo-rogerio.github.io
paulo-rogerio.github.io has address 185.199.110.153
paulo-rogerio.github.io has address 185.199.111.153
paulo-rogerio.github.io has address 185.199.109.153
paulo-rogerio.github.io has address 185.199.108.153

/ # host url-remota
url-remota.default.svc.cluster.local is an alias for paulo-rogerio.github.io.
paulo-rogerio.github.io has address 185.199.110.153
paulo-rogerio.github.io has address 185.199.111.153
paulo-rogerio.github.io has address 185.199.108.153
paulo-rogerio.github.io has address 185.199.109.153

/ # host -t cname url-remota
url-remota.default.svc.cluster.local is an alias for paulo-rogerio.github.io.

k delete svc url-remota

```

[Menu](#-menu)

# 🚀 Criar objeto - Services Headless Service

```bash
#
# Já abordamos esse Service em (Criar objeto - StatefulSet), mas aqui vamos analisá-lo separadamente.
#
# Um serviço headless é um serviço ClusterIP sem endereço IP. Ele é usado principalmente com StatefulSets, e as consultas são feitas por meio do DNS.
#
# O Service ainda é do tipo ClusterIP, mas com clusterIP definido como None

# Gerando os manifestos
k neat <<< $(k create deployment --image=nginx nginx-paulo --dry-run=client -o yaml) | sed 's/Deployment/StatefulSet/'

k neat <<< $(k create service clusterip nginx --clusterip="None" --dry-run=client -o yaml)

cat <<EOF | k apply -f -
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  clusterIP: None
  ports:
  - name: nginx
    port: 80
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  serviceName: "nginx"
  replicas: 2
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
EOF

k get pods
NAME      READY   STATUS    RESTARTS   AGE
nginx-0   1/1     Running   0          16s
nginx-1   1/1     Running   0          14s

k get svc
NAME         TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
kubernetes   ClusterIP   10.96.0.1    <none>        443/TCP   78m
nginx        ClusterIP   None         <none>        80/TCP    28s

# Isso não é balanceamento de carga, pois o nome aponta diretamente para o Pod.
#
# O segredo para que isso funcione é definir o serviceName
spec:
  serviceName: "nginx"

# Para acessar um Pod, use (nome do Pod.nome do Service), por exemplo, nginx-0.nginx

kubectl run -i --tty --image alpine dns-test --restart=Never --rm

/ # apk add bind-tools
/ # host kubernetes
kubernetes.default.svc.cluster.local has address 10.96.0.1

/ # host nginx
nginx.default.svc.cluster.local has address 10.244.2.7
nginx.default.svc.cluster.local has address 10.244.1.7

/ # host nginx-0.nginx.default.svc.cluster.local
nginx-0.nginx.default.svc.cluster.local has address 10.244.1.7

/ # host nginx-1.nginx.default.svc.cluster.local
nginx-1.nginx.default.svc.cluster.local has address 10.244.2.7

/ # host nginx-0.nginx
nginx-0.nginx.default.svc.cluster.local has address 10.244.1.7

/ # host nginx-1.nginx
nginx-1.nginx.default.svc.cluster.local has address 10.244.2.7

/ # ping -c 1 nginx-0.nginx
PING nginx-0.nginx (10.244.1.7): 56 data bytes
64 bytes from 10.244.1.7: seq=0 ttl=63 time=0.130 ms

/ # ping -c 1 nginx-1.nginx
PING nginx-1.nginx (10.244.2.7): 56 data bytes
64 bytes from 10.244.2.7: seq=0 ttl=62 time=0.329 ms

/ # nslookup nginx-0.nginx
Server:    10.96.0.10
Address 1: 10.96.0.10 kube-dns.kube-system.svc.cluster.local

Name:      nginx-0.nginx
Address 1: 10.244.1.19 nginx-0.nginx.default.svc.cluster.local

/ # nslookup nginx-1.nginx
Server:    10.96.0.10
Address 1: 10.96.0.10 kube-dns.kube-system.svc.cluster.local

Name:      nginx-1.nginx
Address 1: 10.244.2.14 nginx-1.nginx.default.svc.cluster.local

```

[Menu](#-menu)

# 🚀 Criar objeto - kubectl proxy

```bash
# O kubectl proxy (não o kube-proxy!) abre um proxy local para o kube-apiserver,
# gerenciando a autenticação com suas credenciais do kubeconfig.

k get po
NAME       READY   STATUS    RESTARTS   AGE
nginx-v1   1/1     Running   0          162m
nginx-v2   1/1     Running   0          20m
ubuntu     1/1     Running   0          3h4m

k get svc
NAME            TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
kubernetes      ClusterIP   10.96.0.1       <none>        443/TCP   3h48m
nginx-service   ClusterIP   10.96.154.207   <none>        80/TCP    162m

# Proxy
k proxy

curl -sSL http://localhost:8001
{
  "paths": [
    "/.well-known/openid-configuration",
    "/api",
    "/api/v1"
    ...
    ...
    ...


# Explore a API do Kubernetes (objeto Service)
curl -sSL http://localhost:8001/api/v1/namespaces/default/services/nginx-service
{
  "kind": "Service",
  "apiVersion": "v1",
  "metadata": {
    "name": "nginx-service",
    "namespace": "default",
    "uid": "c1a09936-ec19-4f5c-bbe6-7ebf59805e17",
    "resourceVersion": "24608",
    ...
    ...


# Adicionar ":80/proxy/" à URL redireciona a solicitação por meio deste Service.
curl -sSL http://localhost:8001/api/v1/namespaces/default/services/nginx-service:80/proxy/
v2
```

[Menu](#-menu)

# 🚀 Criar objeto - Controlador de Ingress

```bash
#
# Um controlador de Ingress é executado como um Pod e monitora o tráfego de entrada com base em nomes de host ou URLs.
# Em seguida, ele encaminha essas solicitações para os Services corretos dentro do cluster.
# O Ingress não é um tipo de Service integrado, mas é frequentemente usado em combinação com Services para fornecer
# roteamento centralizado e avançado para o tráfego externo. Exploraremos o Ingress com mais detalhes em um
# capítulo posterior.


                 User ( http://app.mydomain.com )
                                    |
                                    |
                         -----------------------
                            SVC - LoadBalancer
                         -----------------------
                                    |
                                    |
                         -----------------------
                          Ingress Controller Pod
                         -----------------------
                                    |
                                    |
                         -----------------------
                             SVC - ClusterIP
                         -----------------------
                                    |
                                    |
                        ------------------------
                        |           |          |
                        |           |          |
                      -----       -----      -----
                       POD         POD        POD
                      -----       -----      -----

# Um controlador de Ingress ou proxy pode ser adicionado para fornecer gerenciamento de tráfego
# mais avançado, como roteamento HTTP, terminação TLS ou balanceamento de carga.

# O Controlador de Ingress é um aplicativo que deve ser implantado no cluster.
# O LoadBalancer Service encaminha as solicitações para o Pod do Controlador de Ingress.
# O DNS (app.demo.com) resolve para o IP do LoadBalancer.
# Quando um manifesto YAML cria um recurso Ingress, uma regra de acesso é adicionada ao controlador.
#
# Um host virtual é criado (dinamicamente) no Pod do Controlador de Ingress.
# O controlador então encaminha as solicitações para o Service (ClusterIP) do aplicativo.
# O Controlador de Ingress é um proxy reverso.


# Limitações
# A especificação do Ingress foi projetada para lidar com o roteamento básico de HTTP e HTTPS com base em
# nomes de host e caminhos, além da terminação TLS para conexões seguras.
#
# Tráfego TCP ou gRPC
# Não é possível rotear protocolos que não sejam HTTP, como TCP ou gRPC, diretamente.
#
# Roteamento baseado em cabeçalho
# O roteamento com base em cabeçalhos HTTP não é suportado por padrão.
#
# Divisão de tráfego no Canary
# A migração gradual do tráfego para uma nova versão de um aplicativo não está disponível de forma nativa.

# Controlador de Ingress mantido pela F5/NGINX
https://docs.nginx.com/nginx-ingress-controller/

# Controlador Ingress mantido pela comunidade (código aberto)
https://kubernetes.github.io/ingress-nginx/

# Como estou usando o MetalLB para simular um balanceador de carga, posso baixar o manifesto YAML e
# alterar o tipo de Service (de NodePort para LoadBalancer).

curl -sSL https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.15.1/deploy/static/provider/baremetal/deploy.yaml | sed 's/NodePort/LoadBalancer/' | k apply -f -

# Instalar com o Helm
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo update
helm install ingress-nginx ingress-nginx/ingress-nginx --set controller.service.type=LoadBalancer

# Verifique a instalação
k get pod -n ingress-nginx
NAME                                        READY   STATUS      RESTARTS   AGE
ingress-nginx-admission-create-p6hvd        0/1     Completed   0          53m
ingress-nginx-admission-patch-ffrmd         0/1     Completed   0          53m
ingress-nginx-controller-68697cf9d9-gntwb   1/1     Running     0          53m

k get svc -n ingress-nginx
NAME                                 TYPE           CLUSTER-IP       EXTERNAL-IP    PORT(S)                      AGE
ingress-nginx-controller             LoadBalancer   10.101.12.218    172.17.0.240   80:31168/TCP,443:30256/TCP   53m
ingress-nginx-controller-admission   ClusterIP      10.108.227.154   <none>         443/TCP                      53m

# Por que o curl retornou um erro 404, mesmo tendo eu implantado o Controlador de Ingress?
# R: Ainda não foram criados recursos do Ingress
#
curl -I http://172.17.0.240
HTTP/1.1 404 Not Found
Date: Fri, 17 Apr 2026 13:32:51 GMT
Content-Type: text/html
Content-Length: 146
Connection: keep-alive

# =============================== Classe Ingress ====================================
#
# Ao criar um recurso Ingress, eu especifico qual IngressClass deve lidar com ele,
# pois pode haver vários controladores Ingress instalados no cluster.
k get ingressclasses
NAME    CONTROLLER             PARAMETERS   AGE
nginx   k8s.io/ingress-nginx   <none>       57m

# **NOTA:**
# Se eu não especificar uma IngressClass, nenhum controlador irá processar o Ingress.
# Para evitar isso, posso definir o nginx como a classe de IngressClass padrão.

https://kubernetes.io/docs/concepts/services-networking/ingress/#ingress-class

# Como ele é definido?
# Por meio de uma anotação
k edit ingressclasses nginx
ingressclass.kubernetes.io/is-default-class: "true"

# Exemplo:
apiVersion: networking.k8s.io/v1
kind: IngressClass
metadata:
  labels:
    app.kubernetes.io/component: controller
  name: nginx
  annotations:
    ingressclass.kubernetes.io/is-default-class: "true"
spec:
  controller: k8s.io/ingress-nginx

# ============================= Criação do recurso ================================

k explain ingress.spec
k explain ingress.spec.rules.http

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=ClusterIP --port=80

k get endpointslices.discovery.k8s.io
NAME          ADDRESSTYPE   PORTS   ENDPOINTS                            AGE
kubernetes    IPv4          6443    172.17.0.3                           69m
nginx-9slrs   IPv4          80      10.244.1.9,10.244.1.11,10.244.1.10   32s

#1) Resolução de DNS (nginx.demo.com => IP do LoadBalancer)
#2) As solicitações para este IP chegam ao Pod do Controlador de Ingress
#3) O controlador verifica sua configuração em busca de um host virtual e um caminho correspondentes
#4) Ele encaminha para o ClusterIP do Service do backend (nginx), que, por sua vez, encaminha para o Pod.

cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  ingressClassName: nginx
  rules:
  - host: "nginx.demo.com"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

kubectl get svc ingress-nginx-controller -n ingress-nginx
NAME                       TYPE           CLUSTER-IP      EXTERNAL-IP    PORT(S)                      AGE
ingress-nginx-controller   LoadBalancer   10.101.12.218   172.17.0.240   80:31168/TCP,443:30256/TCP   74m

k get ingress
NAME                CLASS   HOSTS            ADDRESS     PORTS   AGE
meu-nginx-ingress   nginx   nginx.demo.com   localhost   80      25s

# Simule uma solicitação ao host virtual
curl 172.17.0.240 -H "Host: nginx.demo.com"

<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }

# Você pode adicionar uma entrada ao arquivo (/etc/hosts)
172.17.0.240 nginx.demo.com
curl nginx.demo.com

# =============================== Traefik ==================================

helm repo add traefik https://traefik.github.io/charts
helm repo update
helm install traefik traefik/traefik --namespace traefik --create-namespace --set logs.access.enabled=true
helm list -A
helm uninstall traefik -n traefik

k get ingressclass
k get svc -n traefik
NAME      TYPE           CLUSTER-IP      EXTERNAL-IP    PORT(S)                      AGE
traefik   LoadBalancer   10.98.226.102   172.17.0.241   80:32268/TCP,443:30421/TCP   57s

cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  ingressClassName: traefik
  rules:
  - host: "nginx.demo.com"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

# Verificar
k get ingress
NAME                CLASS     HOSTS            ADDRESS        PORTS   AGE
meu-nginx-ingress   traefik   nginx.demo.com   172.17.0.241   80      11m

# Testes
curl 172.17.0.241 -I -H "Host: nginx.demo.com"
HTTP/1.1 200 OK
Accept-Ranges: bytes
Content-Length: 896
Content-Type: text/html
Date: Fri, 17 Apr 2026 14:01:36 GMT
Etag: "69d4ec68-380"
Last-Modified: Tue, 07 Apr 2026 11:37:12 GMT
Server: nginx/1.29.8
```
[Menu](#-menu)

# 🚀 Criar objeto - Reescrita do Nginx no Ingress

```bash

# Para demonstrar esse recurso do Ingress, vamos criar um ambiente mais simples e ajustar os caminhos e a reescrita.

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=ClusterIP --port=80 --target-port=80

k get endpointslices.discovery.k8s.io
NAME          ADDRESSTYPE   PORTS   ENDPOINTS                            AGE
kubernetes    IPv4          6443    172.17.0.2                           12m
nginx-28qhs   IPv4          80      10.244.1.11,10.244.1.9,10.244.1.10   11s


cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  ingressClassName: nginx
  rules:
  - http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

k get ingress
NAME                CLASS   HOSTS   ADDRESS   PORTS   AGE
meu-nginx-ingress   nginx   *                 80      4s

k get svc -n ingress-nginx
NAME                                 TYPE           CLUSTER-IP      EXTERNAL-IP    PORT(S)                      AGE
ingress-nginx-controller             LoadBalancer   10.102.19.83    172.17.0.240   80:31519/TCP,443:31037/TCP   12m

# Por que não há nenhum host especificado?

  rules:
  - host: "nginx.demo.com"
    http:
      paths:
      - path: /
    ...
    ...
    ...

# Quando o campo "Host" é especificado no manifesto, o Ingress cria uma regra específica.
# Ele só redireciona se o cabeçalho HTTP Host for "nginx.demo.com".
# curl 172.17.0.241 -H "Host: nginx.demo.com" => isso força o cabeçalho
#
# Exemplo:
server {
    server_name nginx.demo.com;
}

# Quando o campo "Host" NÃO é especificado, o Ingress cria uma regra genérica
# (catch-all) que aceita qualquer host
#
# O _ é o servidor padrão / que atende a todas as solicitações
# Exemplo:
server {
    server_name _;
}


# Dessa forma, eu acesso o Nginx por meio do Controlador de Ingress.
curl 172.17.0.240 -I
HTTP/1.1 200 OK
Date: Mon, 20 Apr 2026 13:11:25 GMT
Content-Type: text/html
Content-Length: 896
Connection: keep-alive
Last-Modified: Tue, 07 Apr 2026 11:37:12 GMT
ETag: "69d4ec68-380"
Accept-Ranges: bytes


# E se eu precisar definir uma rota, por exemplo, /nginx?
# O Pod também teria que atender a essa rota?
# Sempre que alguém acessar /nginx, quero que a solicitação seja encaminhada para o contêiner do Nginx.
# Quero um roteamento baseado no caminho, e não no host.

cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  ingressClassName: nginx
  rules:
  - http:
      paths:
      - path: /nginx
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

k describe ingress meu-nginx-ingress
Name:             meu-nginx-ingress
Labels:           <none>
Namespace:        default
Address:          localhost
Ingress Class:    nginx
Default backend:  <default>
Rules:
  Host        Path  Backends
  ----        ----  --------
  *
              /nginx   nginx:80 (10.244.1.11:80,10.244.1.9:80,10.244.1.10:80)
Annotations:  <none>
Events:
  Type    Reason  Age                 From                      Message
  ----    ------  ----                ----                      -------
  Normal  Sync    117s (x3 over 19m)  nginx-ingress-controller  Scheduled for sync

# NÃO FUNCIONOU...

curl 172.17.0.240 -I
HTTP/1.1 404 Not Found
Date: Mon, 20 Apr 2026 13:29:21 GMT
Content-Type: text/html
Content-Length: 146
Connection: keep-alive

curl 172.17.0.240/nginx -I
HTTP/1.1 404 Not Found
Date: Mon, 20 Apr 2026 13:29:34 GMT
Content-Type: text/html
Content-Length: 153
Connection: keep-alive

# 1) A solicitação está chegando ao Pod?

NAME                     READY   STATUS    RESTARTS   AGE
nginx-66686b6766-r2njd   1/1     Running   0          29m
nginx-66686b6766-x99qp   1/1     Running   0          29m
nginx-66686b6766-xsxgz   1/1     Running   0          29m

k logs nginx-66686b6766-xsxgz

2026/04/20 13:02:03 [notice] 1#1: start worker process 43
2026/04/20 13:02:03 [notice] 1#1: start worker process 44
2026/04/20 13:02:03 [notice] 1#1: start worker process 45
2026/04/20 13:02:03 [notice] 1#1: start worker process 46
2026/04/20 13:02:03 [notice] 1#1: start worker process 47
10.244.1.5 - - [20/Apr/2026:13:11:25 +0000] "HEAD / HTTP/1.1" 200 0 "-" "curl/8.5.0" "10.244.1.1"
10.244.1.5 - - [20/Apr/2026:13:29:34 +0000] "HEAD /nginx HTTP/1.1" 404 0 "-" "curl/8.5.0" "10.244.1.1"
2026/04/20 13:29:34 [error] 37#37: *2 open() "/usr/share/nginx/html/nginx" failed (2: No such file or directory), client: 10.244.1.5, server: localhost, request: "HEAD /nginx HTTP/1.1", host: "172.17.0.240"


# O nginx tentou abrir uma pasta chamada nginx (/usr/share/nginx/html/nginx), pois o caminho da solicitação era /nginx


#========================= O que a gente realmente queria? ==============================
#
# Quando /nginx for acessado, o controlador Ingress deve remover "/nginx" da solicitação e
# encaminhá-la para o backend como "/"
#
# O erro ocorreu porque a imagem não possui o caminho /nginx para atender à solicitação.
#
# Precisamos reescrever o caminho da solicitação

https://kubernetes.github.io/ingress-nginx/

https://kubernetes.github.io/ingress-nginx/examples/rewrite/

# As anotações injetam a configuração (comportamento do Nginx)

# Tudo o que começa com /nginx deve ser direcionado ao Service nginx, com a URL reescrita antes de ser enviada.
# nginx.ingress.kubernetes.io/use-regex: "true" habilita a interpretação do caminho por expressões regulares.
# Sem isso, /nginx(/|$)(.*) seria tratado como uma string literal.
#
# nginx.ingress.kubernetes.io/rewrite-target: /$2
# $2 = grupo de expressão regular → (.*)

# Internamente, o Nginx gera algo assim:

location ~ /nginx(/|$)(.*) {
    rewrite ^ /$2 break;
    proxy_pass http://nginx-service;
}


| External URL  | Becomes internally |
| ------------- | ------------------ |
| /nginx        | /                  |
| /nginx/       | /                  |
| /nginx/teste  | /teste             |
| /nginx/api/v1 | /api/v1            |


cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
  annotations:
    nginx.ingress.kubernetes.io/use-regex: "true"
    nginx.ingress.kubernetes.io/rewrite-target: /$2
spec:
  ingressClassName: nginx
  rules:
  - http:
      paths:
      - path: /nginx(/|$)(.*)
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

k get ingress
NAME                CLASS   HOSTS   ADDRESS     PORTS   AGE
meu-nginx-ingress   nginx   *       localhost   80      26m


k describe ingress meu-nginx-ingress
Name:             meu-nginx-ingress
Labels:           <none>
Namespace:        default
Address:          localhost
Ingress Class:    nginx
Default backend:  <default>
Rules:
  Host        Path  Backends
  ----        ----  --------
  *
              /nginx(/|$)(.*)   nginx:80 (10.244.1.11:80,10.244.1.9:80,10.244.1.10:80)
Annotations:  nginx.ingress.kubernetes.io/rewrite-target: /
              nginx.ingress.kubernetes.io/use-regex: true
Events:
  Type    Reason  Age                From                      Message
  ----    ------  ----               ----                      -------
  Normal  Sync    34s (x4 over 26m)  nginx-ingress-controller  Scheduled for sync

curl 172.17.0.240/nginx -I

HTTP/1.1 200 OK
Date: Mon, 20 Apr 2026 13:36:23 GMT
Content-Type: text/html
Content-Length: 896
Connection: keep-alive
Last-Modified: Tue, 07 Apr 2026 11:37:12 GMT
ETag: "69d4ec68-380"
Accept-Ranges: bytes


# As anotações influenciam o comportamento do controlador Ingress, mas não são o que define o Ingress por completo.
spec:
  rules:
  - host:
    http:
      paths:

# Isso define:
# - quem recebe a solicitação
# - para onde vai (Service)
# - caminhos e hosts

# Anotações (específicas do controlador) — comportamento adicional
# As anotações personalizam o comportamento do Ingress

```

[Menu](#-menu)

# 🚀 Criar objeto — Ingress: múltiplos caminhos

```bash
k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=ClusterIP --port=80 --target-port=80
k create deployment --image httpd --replicas 3 httpd
k expose deployment httpd --type=ClusterIP --port=80 --target-port=80

k get endpointslices.discovery.k8s.io
NAME          ADDRESSTYPE   PORTS   ENDPOINTS                             AGE
httpd-cqdhd   IPv4          80      10.244.1.12,10.244.1.13,10.244.1.14   31s
kubernetes    IPv4          6443    172.17.0.2                            4h20m
nginx-5g2r7   IPv4          80      10.244.1.11,10.244.1.9,10.244.1.10    39s

cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
  annotations:
    nginx.ingress.kubernetes.io/use-regex: "true"
    nginx.ingress.kubernetes.io/rewrite-target: /$2
spec:
  ingressClassName: nginx
  rules:
  - http:
      paths:
      - path: /nginx(/|$)(.*)
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
  - http:
      paths:
      - path: /httpd(/|$)(.*)
        pathType: ImplementationSpecific
        backend:
          service:
            name: httpd
            port:
              number: 80
EOF


k get ingress
NAME                CLASS   HOSTS   ADDRESS     PORTS   AGE
meu-nginx-ingress   nginx   *       localhost   80      20s

curl 172.17.0.240/nginx -I
curl 172.17.0.240/httpd -I

# Outra opção é expô-los por meio de hosts virtuais.

cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  ingressClassName: nginx
  rules:
  - host: "nginx.demo.com"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
  - host: "httpd.demo.com"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: httpd
            port:
              number: 80
EOF

k get ingress
NAME                CLASS   HOSTS                           ADDRESS     PORTS   AGE
meu-nginx-ingress   nginx   nginx.demo.com,httpd.demo.com   localhost   80      3m49s

curl 172.17.0.240 -I -H "Host: nginx.demo.com"
curl 172.17.0.240 -I -H "Host: httpd.demo.com"

```
[Menu](#-menu)

# 🚀 Criar objeto – Erro 503 do Ingress

```bash

# Isso pressupõe que o Service httpd e o Deployment estejam em execução.

while true; do curl 172.17.0.240 -H "Host: httpd.demo.com"; sleep 1; echo "============"; done

<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<title>It works! Apache httpd</title>
</head>
<body>
<p>It works!</p>
</body>
</html>
============
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<title>It works! Apache httpd</title>
</head>
<body>
<p>It works!</p>
</body>
</html>
============
...
...

k get svc
NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
httpd        ClusterIP   10.98.113.191   <none>        80/TCP    18m
kubernetes   ClusterIP   10.96.0.1       <none>        443/TCP   4h38m
nginx        ClusterIP   10.96.129.112   <none>        80/TCP    18m

k edit svc httpd

# Altere o seletor de aplicativos para forçar um erro 503
k patch svc httpd -p '{"spec":{"selector":{"app":"ui"}}}'

<html>
<head><title>503 Service Temporarily Unavailable</title></head>
<body>
<center><h1>503 Service Temporarily Unavailable</h1></center>
<hr><center>nginx</center>
</body>
</html>
============
<html>
<head><title>503 Service Temporarily Unavailable</title></head>
<body>
<center><h1>503 Service Temporarily Unavailable</h1></center>
<hr><center>nginx</center>
</body>
</html>
============

# Altere o seletor de aplicativos de volta para httpd
k patch svc httpd -p '{"spec":{"selector":{"app":"httpd"}}}'

```

[Menu](#-menu)

# 🚀 Criar objeto - TLS do Ingress

```bash
https://kubernetes.io/docs/concepts/services-networking/ingress/

# Gerando um certificado autoassinado
openssl req -x509 \
  -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout /tmp/tls.key \
  -out /tmp/tls.crt \
  -subj '/CN=*.prgs.corp/O=prgs' \
  -addext 'subjectAltName = DNS:*.prgs.corp'

openssl x509 -in /tmp/tls.crt -text

Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number:
            25:c2:90:99:20:76:8f:0a:09:9f:03:fd:a4:d9:0b:c8:27:88:17:a2
        Signature Algorithm: sha256WithRSAEncryption
        Issuer: CN = *.prgs.corp, O = prgs
        Validity
            Not Before: Apr 20 19:52:06 2026 GMT
            Not After : Apr 20 19:52:06 2027 GMT
        Subject: CN = *.prgs.corp, O = prgs
        Subject Public Key Info:
            Public Key Algorithm: rsaEncryption
                Public-Key: (2048 bit)
                Modulus:
                    00:e6:46:b0:c6:77:4b:e0:c1:4c:cf:f6:c3:28:61:
...
...
...

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=ClusterIP --port=80 --target-port=80
k get endpointslices.discovery.k8s.io

cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  ingressClassName: nginx
  rules:
  - host: "nginx.prgs.corp"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

k get svc -n ingress-nginx
NAME                                 TYPE           CLUSTER-IP      EXTERNAL-IP    PORT(S)                      AGE
ingress-nginx-controller             LoadBalancer   10.102.19.83    172.17.0.240   80:31519/TCP,443:31037/TCP   7h4m

# Testando HTTP
curl 172.17.0.240 -H "Host: nginx.prgs.corp"

# Criar o Secret
k create secret tls prgs-domain-secret --key /tmp/tls.key --cert /tmp/tls.crt

k get secrets
NAME                 TYPE                DATA   AGE
prgs-domain-secret   kubernetes.io/tls   2      6s

k describe secrets prgs-domain-secret
...
...
tls.crt:  1192 bytes
tls.key:  1708 bytes

# Recuperar o certificado
k get secrets prgs-domain-secret -o yaml

# Decodificar o certificado
base64 -d <<< $(k get secrets prgs-domain-secret -o=jsonpath='{.data.tls\.crt}')

# Este bloco habilita o TLS
  tls:
  - hosts:
    - *.demo.com
    secretName: demo-domain-secret


cat <<EOF | k apply -f -
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: meu-nginx-ingress
spec:
  tls:
  - hosts:
    - "*.prgs.corp"
    secretName: prgs-domain-secret
  ingressClassName: nginx
  rules:
  - host: "nginx.prgs.corp"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

k get ingress
NAME                CLASS   HOSTS             ADDRESS     PORTS     AGE
meu-nginx-ingress   nginx   nginx.prgs.corp   localhost   80, 443   169m

k describe ingress meu-nginx-ingress
Name:             meu-nginx-ingress
Labels:           <none>
Namespace:        default
Address:          localhost
Ingress Class:    nginx
Default backend:  <default>
TLS:
  prgs-domain-secret terminates *.prgs.corp
Rules:
  Host             Path  Backends
  ----             ----  --------
  nginx.prgs.corp
                   /   nginx:80 (10.244.1.16:80,10.244.1.15:80,10.244.1.17:80)
Annotations:       <none>
Events:
  Type    Reason  Age                 From                      Message
  ----    ------  ----                ----                      -------
  Normal  Sync    35s (x5 over 169m)  nginx-ingress-controller  Scheduled for sync


# Uma solicitação HTTP é redirecionada para HTTPS
curl 172.17.0.240 -I -H "Host: nginx.prgs.corp";
HTTP/1.1 308 Permanent Redirect
Date: Mon, 20 Apr 2026 20:15:07 GMT
Content-Type: text/html
Content-Length: 164
Connection: keep-alive
Location: https://nginx.prgs.corp

# Siga o redirecionamento para HTTPS (-L/-k)
curl 172.17.0.240 -k -I -L -H "Host: nginx.prgs.corp"

HTTP/1.1 308 Permanent Redirect
Date: Mon, 20 Apr 2026 20:19:49 GMT
Content-Type: text/html
Content-Length: 164
Connection: keep-alive
Location: https://nginx.prgs.corp

HTTP/2 200
date: Mon, 20 Apr 2026 20:19:49 GMT
content-type: text/html
content-length: 896
last-modified: Tue, 07 Apr 2026 11:37:12 GMT
etag: "69d4ec68-380"
accept-ranges: bytes
strict-transport-security: max-age=31536000; includeSubDomains

# Ou, se preferir, use --resolve para forçar a forma como o curl resolve o nome.
# Não há redirecionamento aqui, pois o curl já usa HTTPS.
curl -k -I -L \
  --resolve nginx.prgs.corp:443:172.17.0.240 \
  https://nginx.prgs.corp

HTTP/2 200
date: Mon, 20 Apr 2026 20:22:30 GMT
content-type: text/html
content-length: 896
last-modified: Tue, 07 Apr 2026 11:37:12 GMT
etag: "69d4ec68-380"
accept-ranges: bytes
strict-transport-security: max-age=31536000; includeSubDomains
```

[Menu](#-menu)

# 🚀 Criar objeto - API do Gateway

```bash

# A API Gateway é uma evolução do modelo de roteamento de rede do Kubernetes,
# projetada para substituir e ampliar os recursos do Ingress tradicional.
# Ela fornece um conjunto de recursos de API (como GatewayClass, Gateway, HTTPRoute, GRPCRoute, TLSRoute, TCPRoute)
# que tornam o roteamento de tráfego da Camada 4 (L4) e da Camada 7 (L7) mais expressivo, extensível e alinhado às
# funções operacionais (infraestrutura, cluster e desenvolvimento).
#
# Componentes principais

GatewayClass:
# Define o controlador subjacente (como o Envoy ou o Istio) e gerencia o comportamento comum no escopo do cluster.
# A GatewayClass separa as funções dos administradores e dos desenvolvedores.
# Os administradores definem as GatewayClasses para garantir a aplicação de políticas consistentes e selecionar os controladores apropriados.
# Ao mesmo tempo, os desenvolvedores podem usar essas classes com confiança ao criar Gateways e
# Rotas, sem precisar entender os detalhes de implementação subjacentes.

Gateway:
# Representa a instância física ou lógica do balanceador de carga, contendo os ouvintes (portas de entrada e protocolos).
# Os Gateways funcionam como a "porta de entrada" do seu cluster do Kubernetes, enquanto as GatewayClasses determinam quem constrói e gerencia essa porta.
# Os desenvolvedores definem como o tráfego deve fluir, e os administradores garantem que ele seja tratado de forma segura e consistente.
# Este recurso funciona em estreita integração com uma GatewayClass.
# Enquanto o recurso Gateway declara a configuração desejada (por exemplo, "aceitar tráfego HTTP na porta 80"),
# a GatewayClass especifica qual controlador é responsável por implementar essa configuração.

Listeners:
# Especifique em quais portas, hosts e protocolos (HTTP, TCP, TLS) o Gateway ficará à escuta.

#
# Tipos de rota
#

HTTPRoute:
# Gerencia o tráfego da Camada 7 para solicitações HTTP/HTTPS, permitindo regras baseadas no caminho ou no cabeçalho.
# Define as regras para o roteamento do tráfego HTTP de um ouvinte do Gateway para os
# serviços de back-end, geralmente com base em condições como nomes de host, caminhos ou
# cabeçalhos.
# As HTTPRoutes estão associadas a um ou mais Gateways.
# Essa associação garante uma clara separação de responsabilidades: os administradores da
# plataforma gerenciam os Gateways e seus ouvintes (infraestrutura e pontos de entrada).
# Por outro lado, os desenvolvedores gerenciam as HTTPRoutes, que definem como o tráfego deve fluir
# para os Services de back-end (lógica no nível do aplicativo). Essa separação torna o sistema mais
# seguro e mais fácil de manter, especialmente em ambientes com várias equipes ou com vários
# locatários.
# NOTAS:
# As HTTPRoutes permitem que você defina como o tráfego HTTP chega às suas
# aplicações, enquanto os Gateways controlam por onde o tráfego entra no
# cluster.
# Juntos, eles oferecem um modelo poderoso e flexível para o gerenciamento de redes de aplicativos.

GRPCRoute:
# Encaminha chamadas gRPC com base em métodos e serviços específicos.

TLSRoute:
# O Routes encapsula conexões TLS sem descriptografar o conteúdo.

TCPRoute / UDPRoute:
# Controle o tráfego da Camada 4 (transporte puro) com base nas portas IP, ideal para bancos de dados
# ou serviços específicos em execução em uma determinada porta.


# Instalação
#
helm install ngf oci://ghcr.io/nginx/charts/nginx-gateway-fabric \
  --namespace nginx-gateway \
  --create-namespace \
  --set nginx.service.type=LoadBalancer


# Implantar o aplicativo
#
cat <<EOF | k apply -f -
kind: Pod
apiVersion: v1
metadata:
  name: foo-app
  labels:
    app: foo
spec:
  containers:
  - command:
    - /agnhost
    - serve-hostname
    - --http=true
    - --port=8080
    image: registry.k8s.io/e2e-test-images/agnhost:2.39
    name: foo-app
---
apiVersion: v1
kind: Service
metadata:
  name: foo-service
spec:
  ports:
    - port: 80
      targetPort: 8080
      protocol: TCP
      name: http
  selector:
    app: foo
EOF

# Verificar
k get po,svc
NAME          READY   STATUS    RESTARTS   AGE
pod/foo-app   1/1     Running   0          12s

NAME                  TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
service/foo-service   ClusterIP   10.96.43.7   <none>        80/TCP    12s
service/kubernetes    ClusterIP   10.96.0.1    <none>        443/TCP   39m


# Função de administrador de infraestrutura de cluster
# Permite apenas rotas criadas no mesmo namespace que este Gateway.
#
cat <<EOF | k apply -f -
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: gateway-prgs
spec:
  gatewayClassName: nginx
  listeners:
  - name: http
    protocol: HTTP
    port: 80
    allowedRoutes:
      namespaces:
        from: Same
EOF

k get deployments.apps
NAME                 READY   UP-TO-DATE   AVAILABLE   AGE
gateway-prgs-nginx   1/1     1            1           16s

k get gateway
NAME           CLASS   ADDRESS         PROGRAMMED   AGE
gateway-prgs   nginx   192.168.0.241   True         27s

# Rota da aplicação (função de desenvolvedor)
# parentRefs => associa essa rota ao Gateway criado acima.
# Para direcionar para um nome de host específico, adicione:
#   hostnames:
#  - "www.company.com"
#

cat <<EOF | k apply -f -
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: httproute-foo-app
spec:
  parentRefs:
    - name: gateway-prgs
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /foo
      backendRefs:
        - name: foo-service
          port: 80
EOF

k get httproutes
NAME                HOSTNAMES   AGE
httproute-foo-app               11s

curl -I http://192.168.0.241/foo
HTTP/1.1 200 OK
Server: nginx
Date: Thu, 03 Sep 2026 14:29:02 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 7
Connection: keep-alive

curl http://192.168.0.241/foo
foo-app

# Se o seu Service do nginx-gateway for do tipo NodePort, você pode acessá-lo desta forma.
#
# IP do worker
k get node -o wide

# NodePort do Nginx
kubectl get service/nginx-gateway -n nginx-gateway

# Curl
curl --resolve <DNS>:<Gateway API NodePort>:<Worker IP> http://<DNS>:<NodePort>
curl --resolve shop.example.com:32108:10.104.222.41 http://shop.example.com:32108

```

| Recurso | Controlador Ingress | API do Gateway |
| :--- | :--- | :--- |
| **Escopo dos protocolos** | Apenas HTTP e HTTPS (camada L7). | HTTP, HTTPS, gRPC, TCP, UDP e TLS (L4 e L7). |
| **Modelo de governança** | Monolítico (um único arquivo Ingress combina regras de infraestrutura e de aplicativo). | Orientado a funções (as rotas de infraestrutura e de aplicativos residem em arquivos separados). |
| **Portabilidade** | Baixa (depende de anotações proprietárias para recursos como Canary ou CORS). | Alto (recursos avançados, como divisão de tráfego e reescrita de cabeçalhos, são nativos). |
| **Flexibilidade de rotas** | Limitado (regras básicas de host e caminho). | Avançado (combinações por método, cabeçalhos, cookies e pesos de tráfego). |

[Menu](#-menu)

# 🚀 Criar objeto - Service Mesh

```bash
# Service Mesh
#
# Uma malha de serviços é uma camada de infraestrutura que utiliza uma rede de proxies, normalmente implantados
# como sidecars junto aos Pods das aplicações, para gerenciar a forma como os serviços se comunicam entre si.
# Esses proxies gerenciam tanto o tráfego de entrada quanto o tráfego interno (mesh) com base em políticas definidas por um plano de controle.
# O control plane distribui configurações, aplica regras e gerencia certificados para garantir a segurança da comunicação.

• Envoy
# Um proxy altamente modular e extensível, o Envoy é amplamente preferido por sua arquitetura aberta e pelo compromisso de permanecer não comercial.
# Ele atua como um componente eficaz do plano de dados em muitas malhas de
# serviços e conta com o apoio da comunidade em envoyproxy.io.
# Sua flexibilidade o torna uma opção popular para o gerenciamento avançado de tráfego.

• Istio
# Um conjunto abrangente de ferramentas que utiliza proxies Envoy por meio de um control plane multicomponente.
# Projetado para ser independente de plataforma, o Istio oferece uma malha de serviços
# flexível e repleta de recursos, ideal para ambientes complexos que exigem controle de
# tráfego robusto e observabilidade.

• Linkerd
# Uma malha de serviços leve e ultrarrápida, projetada para oferecer simplicidade e facilidade de implantação.
# Ele prioriza o desempenho e uma pegada operacional mínima, ao mesmo tempo em que oferece forte observabilidade e confiabilidade.

# Repositórios https://linkerd.io/releases/
# https://github.com/linkerd/linkerd2/releases

export LINKERD2_VERSION=$(curl -sSL https://api.github.com/repos/linkerd/linkerd2/releases/latest | jq -r .tag_name)
curl --proto '=https' --tlsv1.2 -sSfL https://run.linkerd.io/install-edge | sh
export PATH=$HOME/.linkerd2/bin:$PATH
linkerd check --pre

helm install ngf oci://ghcr.io/nginx/charts/nginx-gateway-fabric \
  --namespace nginx-gateway \
  --create-namespace \
  --set nginx.service.type=LoadBalancer

# Instale os CRDs do GatewayAPI
kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/latest/download/standard-install.yaml

# Verifique se o Linkerd pode ser instalado
linkerd check --pre

# Instale os CRDs do Linkerd
linkerd install --crds | kubectl apply -f -

# Instale o control plane no namespace 'linkerd'
linkerd install | kubectl apply -f -

# Verifique se tudo funcionou!
linkerd check

# Instale a extensão viz no namespace 'linkerd-viz'
linkerd viz install | kubectl apply -f -

# Verifique se a extensão funciona!
linkerd viz check

linkerd-viz
-----------
√ linkerd-viz Namespace exists
√ can initialize the client
√ linkerd-viz ClusterRoles exist
√ linkerd-viz ClusterRoleBindings exist
√ tap API server has valid cert
√ tap API server cert is valid for at least 60 days
√ tap API service is running
√ linkerd-viz pods are injected
√ viz extension pods are running
√ viz extension proxies are healthy
√ viz extension proxies are up-to-date
√ viz extension proxies and cli versions match
√ prometheus is installed and configured correctly
√ viz extension self-check

Status check results are √

#************************* Configuração do Linkerd ***********************
#
# Verificar
#
k get deployments.apps -n linkerd-viz web -o yaml

# Aplique uma correção para definir o host do painel
#
cat > patch.yaml <<EOF
spec:
  template:
    spec:
      containers:
      - name: web
        args:
        - -linkerd-metrics-api-addr=metrics-api.linkerd-viz.svc.cluster.local:8085
        - -cluster-domain=cluster.local
        - -controller-namespace=linkerd
        - -log-level=info
        - -log-format=plain
        - -enforced-host=linkerd.prgs-corp.xyz
        - -enable-pprof=false
EOF

k patch deploy web -n linkerd-viz --patch-file patch.yaml && rm -f patch.yaml

# Verificar
#
k get deployments.apps -n linkerd-viz web -o yaml

# Criar um certificado para a API do Gateway
openssl req \
  -x509 \
  -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout tls.key \
  -out tls.crt \
  -subj "/CN=linkerd.prgs-corp.xyz" \
  -addext "subjectAltName=DNS:linkerd.prgs-corp.xyz"

# Secret
k create secret tls linkerd-gateway-api-tls \
  -n linkerd-viz \
  --cert=tls.crt \
  --key=tls.key

# Crie as credenciais
htpasswd -b -c auth admin admin

k create secret generic linkerd-dashboard-auth \
  -n linkerd-viz \
  --from-file=auth \
  --type=nginx.org/htpasswd

rm -f auth

# Verificar
k get secrets -n linkerd-viz
NAME                              TYPE                 DATA   AGE
gateway-linkerd-nginx-agent-tls   kubernetes.io/tls    3      24m
linkerd-dashboard-auth            nginx.org/htpasswd   1      3m48s
linkerd-gateway-api-tls           kubernetes.io/tls    2      27m
tap-injector-k8s-tls              kubernetes.io/tls    2      45m
tap-k8s-tls                       kubernetes.io/tls    2      45m

# Intercepta a solicitação, fazendo com que o navegador solicite a autenticação
#
cat <<EOF | k apply -f -
apiVersion: gateway.nginx.org/v1alpha1
kind: AuthenticationFilter
metadata:
  name: linkerd-auth-config
  namespace: linkerd-viz
spec:
  type: Basic
  basic:
    realm: "Linkerd Dashboard"
    secretRef:
      name: linkerd-dashboard-auth
EOF

# Definir o Gateway
#
cat <<EOF | k apply -f -
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: gateway-linkerd
  namespace: linkerd-viz
spec:
  gatewayClassName: nginx
  listeners:
    - name: http
      protocol: HTTP
      port: 80
      hostname: "linkerd.prgs-corp.xyz"
    - name: https
      protocol: HTTPS
      port: 443
      hostname: linkerd.prgs-corp.xyz
      tls:
        mode: Terminate
        certificateRefs:
          - kind: Secret
            name: linkerd-gateway-api-tls
EOF

# Em qual porta o serviço fica à escuta?
k get svc -n linkerd-viz web
NAME   TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)             AGE
web    ClusterIP   10.96.193.145   <none>        8084/TCP,9994/TCP   24m

# HTTPRoute
cat <<EOF | k apply -f -
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: http-linkerd
  namespace: linkerd-viz
spec:
  parentRefs:
    - name: gateway-linkerd
  hostnames:
    - linkerd.prgs-corp.xyz
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      filters:
        - type: ExtensionRef
          extensionRef:
            group: gateway.nginx.org
            kind: AuthenticationFilter
            name: linkerd-auth-config
      backendRefs:
        - name: web
          port: 8084
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: http-linkerd-redirect
  namespace: linkerd-viz
spec:
  parentRefs:
    - name: gateway-linkerd
      sectionName: http
  hostnames:
    - linkerd.prgs-corp.xyz
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      filters:
        - type: RequestRedirect
          requestRedirect:
            scheme: https
            statusCode: 301
EOF

# Verificar
k get httproutes -n linkerd-viz
NAME           HOSTNAMES                   AGE
http-linkerd   ["linkerd.prgs-corp.xyz"]   14s

# Adicione uma entrada ao arquivo /etc/hosts
echo "192.168.0.241   linkerd.prgs-corp.xyz" | tee -a /etc/hosts

#************************ Gerenciamento da malha ********************
#
# Implantar o aplicativo

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
  labels:
    system: nginx-prgs
spec:
  selector:
    matchLabels:
      system: nginx-prgs
  replicas: 2
  template:
    metadata:
      labels:
        system: nginx-prgs
    spec:
      containers:
      - image: nginx:1.20.1
        imagePullPolicy: Always
        name: nginx
        ports:
        - containerPort: 80
          protocol: TCP
EOF

# Expor o Service
k expose deployment nginx --port=80 --type='ClusterIP' --target-port=80

# Diferenças
k get deploy nginx -o yaml > nginx.yaml
k get deploy nginx -o yaml | linkerd inject - > nginx-inject.yaml

# NOTAS:
# isso simplesmente adiciona uma anotação
#
diff nginx-inject.yaml nginx.yaml
<       annotations:
<         linkerd.io/inject: enabled

# Aplicar
k get deploy nginx -o yaml | linkerd inject - | kubectl apply -f -
k get svc
k scale deploy nginx --replicas=5

# Adicione a anotação inject ao namespace (argocd) e reinicie os Pods para que o proxy seja injetado
k get ns argocd -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n argocd

# Adicione a anotação inject ao namespace (padrão) e reinicie os Pods para que o proxy seja injetado
k get ns default -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n default

# Adicione a anotação inject ao namespace (metallb-system) e reinicie os Pods para que o proxy seja injetado
k get ns metallb-system -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n metallb-system

# Adicione a anotação inject ao namespace (nginx-gateway) e reinicie os Pods para que o proxy seja injetado
k get ns nginx-gateway -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n nginx-gateway

```

[Menu](#-menu)

# 🚀 Criar objeto - IPVS x iptables

```bash
# Componentes do Kubernetes
https://kubernetes.io/docs/concepts/overview/components/

# Referência de comandos do kube-proxy
https://kubernetes.io/docs/reference/command-line-tools-reference/kube-proxy/

# =================================== IPVS ========================================
#
# Como verificar se você está usando o iptables ou o IPVS?
# - Se você estiver usando o IPVS, há uma interface com o prefixo ipvs (por
#   exemplo, kube-ipvs0)
ip a
#
#
apt update && apt install ipvsadm -y
ipvsadm -L -n
TCP  10.102.184.126:8080 rr ( rr means round robin )
  -> 10.244.1.117:80     Masq  1  0  0
  -> 10.244.1.118:80     Masq  1  0  0
  -> 10.244.1.119:80     Masq  1  0  0

# ================================= Iptables ======================================
#
# Provedores de nuvem (por exemplo, AWS) usam o iptables para rotear o tráfego entre os Pods
#
# ================================= Como alterar =================================
#
# Como alterar o modo de proxy?
# O provedor de nuvem oferece suporte a isso?
#
# O kube-proxy é configurado por meio de um ConfigMap

k get cm -n kube-system
NAME                                                   DATA   AGE
coredns                                                1      4h13m
extension-apiserver-authentication                     6      4h13m
kube-apiserver-legacy-service-account-token-tracking   1      4h13m
kube-proxy                                             2      4h13m
kube-root-ca.crt                                       1      4h13m
kubeadm-config                                         1      4h13m
kubelet-config                                         1      4h13m

# Por padrão, o kind usa o iptables
#
k neat <<< $(k get cm -n kube-system kube-proxy -o yaml) | grep mode
mode: iptables

# Certifique-se de que os módulos do kernel estejam carregados
modprobe ip_vs
modprobe ip_vs_rr
modprobe ip_vs_wrr
modprobe ip_vs_sh
modprobe nf_conntrack

# A alteração requer a reinicialização dos Pods do kube-proxy.
k edit cm -n kube-system kube-proxy -o yaml

kubectl rollout restart daemonset kube-proxy -n kube-system

# ================================= Depuração do iptables ==================================

# Por padrão, esta imagem expõe a porta 80
k create deployment --image nginx --replicas 3 nginx

# Crie um ClusterIP Service na porta 8080 que encaminhe para a porta 80
kubectl expose deployment nginx --port=8080 --type='ClusterIP' --target-port=80

k get pod -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP            NODE                 NOMINATED NODE   READINESS GATES
nginx-66686b6766-9h4cw   1/1     Running   0          48s   10.244.0.22   prgs-control-plane   <none>           <none>
nginx-66686b6766-hq2h2   1/1     Running   0          48s   10.244.0.20   prgs-control-plane   <none>           <none>
nginx-66686b6766-kcbr2   1/1     Running   0          48s   10.244.0.21   prgs-control-plane   <none>           <none>

k get svc
NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)    AGE
kubernetes   ClusterIP   10.96.0.1       <none>        443/TCP    17m
nginx        ClusterIP   10.96.175.117   <none>        8080/TCP   52s

k run --image alpine --rm -it teste-curl sh
apk add curl
ping nginx
ping nginx.default.svc.cluster.local
curl nginx:8080

<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
...
...

# =========================== Como depurar (ClusterIP) ==========================
#
# O método de depuração é o mesmo para todos os tipos de serviço; eu os separei por tipo apenas para manter tudo organizado.
#
docker exec -it prgs-control-plane bash

root@prgs-control-plane:/# iptables-save > /tmp/iptables
root@prgs-control-plane:/# egrep '10.96.175.117' /tmp/iptables

-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-MARK-MASQ

# -A acrescenta uma regra ao final de uma cadeia
iptables -A

# Esta é a regra que realiza o redirecionamento por meio das regras do iptables
# no host (servidor worker)
# Os pacotes destinados a 10.96.175.117/32 (o Service) na porta 8080 são redirecionados para (KUBE-SVC-2CMXP7HKUVJN7L6M)
-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M

root@prgs-control-plane:/# egrep 'KUBE-SVC-2CMXP7HKUVJN7L6M' /tmp/iptables

-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-MARK-MASQ
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.20:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-BRZDTZFF2SFWJV4H
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.21:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-OI2S57TQ5WH5FOMC
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.22:80" -j KUBE-SEP-473MVOWGJMIYYUKK

# 10.244.0.0/16 é o CIDR que o Kubernetes usa para os Pods
# Tudo nesta cadeia (KUBE-SVC-2CMXP7HKUVJN7L6M) que não venha da rede do Pod é marcado para mascaramento (SNAT).
-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-MARK-MASQ

# É aqui que ocorre o balanceamento de carga

# 33% das solicitações que chegam a este host são encaminhadas para (10.244.0.20) – estatística -m (módulo de balanceamento de carga)
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.20:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-BRZDTZFF2SFWJV4H

# 50% das solicitações restantes são encaminhadas para (10.244.0.21)
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.21:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-OI2S57TQ5WH5FOMC

# Todas as solicitações restantes são encaminhadas para (10.244.0.22)
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.22:80" -j KUBE-SEP-473MVOWGJMIYYUKK

# =========================== Como depurar (NodePort) ===========================
#
--port # (the Service port)
--target-port # (the nginx port inside the container)

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=NodePort --name=nginx --port=80 --target-port=80

k get svc
NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
kubernetes   ClusterIP   10.96.0.1       <none>        443/TCP        99m
nginx        NodePort    10.106.211.96   <none>        80:32674/TCP   4s

# Esta porta (32674) está aberta no nó (worker)
docker exec -it prgs-worker2 bash -c "curl localhost:32674"


# =========================  Porta local  ( kind ) ===============================
k delete svc nginx

# Se você estiver usando o kind, pode mapear o NodePort para sua máquina local
- role: worker
  kubeadmConfigPatches:
  - |
    kind: JoinConfiguration
    nodeRegistration:
      kubeletExtraArgs:
        node-labels: "prgs/postgres=true"
  extraPortMappings:
  - containerPort: 30999
    hostPort: 30999
    listenAddress: "0.0.0.0"
    protocol: TCP

# No seu host local
netstat -an | grep 30999
tcp4       0      0  *.30999                *.*                    LISTEN

k create service nodeport nginx --node-port=30999 --tcp=80:80

k get svc
NAME         TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)        AGE
kubernetes   ClusterIP   10.96.0.1        <none>        443/TCP        104m
nginx        NodePort    10.107.225.100   <none>        80:30999/TCP   3s

curl localhost:30999

# ============================== Depuração (LoadBalancer) =========================
# O LoadBalancer é provisionado pelo cloud-controller-manager (que se comunica com a API do provedor de nuvem)

https://metallb.universe.tf/installation/
https://metallb.universe.tf/configuration/

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=LoadBalancer --port=80 --target-port=80

k get svc
NAME         TYPE           CLUSTER-IP      EXTERNAL-IP      PORT(S)        AGE
kubernetes   ClusterIP      10.96.0.1       <none>           443/TCP        74m
nginx        LoadBalancer   10.109.124.25   172.18.255.201   80:30606/TCP   68m

iptables-save > /tmp/iptables

egrep '172.18.255.201' /tmp/iptables
-A KUBE-SERVICES -d 172.18.255.201/32 -p tcp -m comment --comment "default/nginx loadbalancer IP" -m tcp --dport 80 -j KUBE-EXT-2CMXP7HKUVJN7L6M

# Aqui, o tráfego é encaminhado para a cadeia ClusterIP (KUBE-SVC-2CMXP7HKUVJN7L6M)

egrep 'KUBE-EXT-2CMXP7HKUVJN7L6M' /tmp/iptables
:KUBE-EXT-2CMXP7HKUVJN7L6M - [0:0]
-A KUBE-EXT-2CMXP7HKUVJN7L6M -m comment --comment "masquerade traffic for default/nginx external destinations" -j KUBE-MARK-MASQ
-A KUBE-EXT-2CMXP7HKUVJN7L6M -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-NODEPORTS -d 127.0.0.0/8 -p tcp -m comment --comment "default/nginx" -m tcp --dport 30606 -m nfacct --nfacct-name  localhost_nps_accepted_pkts -j KUBE-EXT-2CMXP7HKUVJN7L6M
-A KUBE-NODEPORTS -p tcp -m comment --comment "default/nginx" -m tcp --dport 30606 -j KUBE-EXT-2CMXP7HKUVJN7L6M
-A KUBE-SERVICES -d 172.18.255.201/32 -p tcp -m comment --comment "default/nginx loadbalancer IP" -m tcp --dport 80 -j KUBE-EXT-2CMXP7HKUVJN7L6M

egrep 'KUBE-SVC-2CMXP7HKUVJN7L6M' /tmp/iptables
:KUBE-SVC-2CMXP7HKUVJN7L6M - [0:0]
-A KUBE-EXT-2CMXP7HKUVJN7L6M -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SERVICES -d 10.109.124.25/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 80 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.109.124.25/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 80 -j KUBE-MARK-MASQ
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.5:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-IZW656N5ZXYN5BEC
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.6:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-C4VXQDW52UV45WW3
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.2.6:80" -j KUBE-SEP-UOZCNMEBPO5JGMU4
```

[Menu](#-menu)

# 🚀 Criar objeto - Política de tráfego

```bash
# Esse recurso é interessante quando temos aplicativos críticos que exigem alto desempenho.
#
# As políticas de tráfego, em um cenário com o LoadBalancer, funcionam da seguinte maneira:
#
# As solicitações chegam pelo IP externo do LoadBalancer e são recebidas por um nó no cluster.
# Uma vez no nó, o tráfego é direcionado para o Service (ClusterIP).
# A partir daí, as regras programadas pelo kube-proxy determinam qual Pod atende à solicitação.
#
# Para visualizar os Pods disponíveis, podemos listar os EndpointSlices:
#
k get endpointslices.discovery.k8s.io
NAME         ADDRESSTYPE   PORTS   ENDPOINTS    AGE
kubernetes   IPv4          6443    172.17.0.2   27m

# Esses endpoints mostram apenas quais Pods estão disponíveis para o Service.
#
# Como funciona o roteamento
#
# O ponto importante é que, por padrão, o kube-proxy pode encaminhar a solicitação para qualquer Pod no
# cluster, independentemente do Node em que esteja sendo executado.
#
# Ou seja:
#
# A solicitação pode chegar ao Nó A e ser encaminhada para um Pod no Nó B
#
# Isso garante maior resiliência e distribuição de carga entre os Pods.
#
# Como isso ocorre internamente
#
# O kube-proxy, em execução em cada nó, programa regras do iptables no kernel do sistema operacional.
#
# Essas regras distribuem a carga com base na probabilidade, por exemplo:
#
# Por exemplo: 33% das solicitações são atendidas por este Pod.

-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.5:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-IZW656N5ZXYN5BEC

# Isso significa que aproximadamente 33% das solicitações serão encaminhadas para este Pod específico.
#
# Impacto na rede
#
# Como essa comunicação permanece dentro da rede do cluster (geralmente na mesma VPC ou no mesmo datacenter), isso normalmente não representa um problema.
#
# No entanto, isso pode se tornar um problema quando:
#
# O cluster está distribuído por várias zonas ou regiões
# Há uma latência significativa entre os Nodes
#
# Nesse caso, uma solicitação que chega ao Node A pode acabar sendo atendida por um Pod no Node B, gerando:
#
# Aumento da latência
# Maior consumo de rede
# Possível impacto em aplicativos sensíveis à latência
#
# É aí que a política de tráfego local ajuda. Neste modo:
#
# O tráfego é encaminhado apenas para os Pods locais do nó
# O tráfego entre nós é evitado
# O IP de origem do cliente é preservado
#
# Por outro lado:
#
# Se não houver um Pod local, a solicitação poderá falhar
# O balanceamento global entre os Pods se torna menos eficiente
#
# Na prática

k create deployment --image nginx --replicas 4 nginx
k expose deployment nginx --type=LoadBalancer --port=80 --target-port=80

k get svc
NAME         TYPE           CLUSTER-IP      EXTERNAL-IP    PORT(S)        AGE
kubernetes   ClusterIP      10.96.0.1       <none>         443/TCP        44m
nginx        LoadBalancer   10.96.247.192   172.17.0.241   80:30340/TCP   2m7s


k get endpointslices.discovery.k8s.io
NAME          ADDRESSTYPE   PORTS   ENDPOINTS                                         AGE
kubernetes    IPv4          6443    172.17.0.2                                        43m
nginx-t9tfk   IPv4          80      10.244.0.23,10.244.0.22,10.244.0.24 + 1 more...   48s

kubectl run -i --tty --image alpine apline --restart=Never --rm
/ # apk add curl

# O acesso ao ClusterIP distribui o tráfego entre todos os 4 Pods
curl -I http://10.96.247.192

k get pods
NAME                     READY   STATUS    RESTARTS   AGE
apline                   1/1     Running   0          2m30s
nginx-676b6c5bbc-8kggb   1/1     Running   0          4m37s
nginx-676b6c5bbc-n4slr   1/1     Running   0          4m37s
nginx-676b6c5bbc-pbmjh   1/1     Running   0          4m37s
nginx-676b6c5bbc-xkmqp   1/1     Running   0          4m37s

# Abrir 4 terminais
k logs nginx-676b6c5bbc-8kggb -f
k logs nginx-676b6c5bbc-n4slr -f
k logs nginx-676b6c5bbc-pbmjh -f
k logs nginx-676b6c5bbc-xkmqp -f

# As solicitações chegarão a todos os Pods, inclusive aos Pods em outros workers
kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl
while true; do curl -I http://10.96.247.192; done

# ======================= Configurando a política de tráfego =============================

# Como faço para verificar a política de tráfego atual?
#
# O padrão é "Cluster"; altere para "Local"

k get svc nginx -o yaml

spec:
  allocateLoadBalancerNodePorts: true
  clusterIP: 10.96.247.192
  clusterIPs:
  - 10.96.247.192
  externalTrafficPolicy: Cluster
  internalTrafficPolicy: Cluster
  ipFamilies:

# Altere para "Local"
k neat <<< $(k get svc nginx -o yaml) > svc.yaml

  externalTrafficPolicy: Local
  internalTrafficPolicy: Local

# =========================== Depurar política de tráfego =================================

iptables-save > /tmp/iptables

egrep '172.17.0.241' /tmp/iptables
-A KUBE-SERVICES -d 172.17.0.241/32 -p tcp -m comment --comment "default/nginx loadbalancer IP" -m tcp --dport 80 -j KUBE-EXT-2CMXP7HKUVJN7L6M


egrep 'KUBE-EXT-2CMXP7HKUVJN7L6M' /tmp/iptables
:KUBE-EXT-2CMXP7HKUVJN7L6M - [0:0]
-A KUBE-EXT-2CMXP7HKUVJN7L6M -s 10.244.0.0/16 -m comment --comment "pod traffic for default/nginx external destinations" -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-EXT-2CMXP7HKUVJN7L6M -m comment --comment "masquerade LOCAL traffic for default/nginx external destinations" -m addrtype --src-type LOCAL -j KUBE-MARK-MASQ
-A KUBE-EXT-2CMXP7HKUVJN7L6M -m comment --comment "route LOCAL traffic for default/nginx external destinations" -m addrtype --src-type LOCAL -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-EXT-2CMXP7HKUVJN7L6M -j KUBE-SVL-2CMXP7HKUVJN7L6M
-A KUBE-NODEPORTS -d 127.0.0.0/8 -p tcp -m comment --comment "default/nginx" -m tcp --dport 30655 -m nfacct --nfacct-name  localhost_nps_accepted_pkts -j KUBE-EXT-2CMXP7HKUVJN7L6M
-A KUBE-NODEPORTS -p tcp -m comment --comment "default/nginx" -m tcp --dport 30655 -j KUBE-EXT-2CMXP7HKUVJN7L6M
-A KUBE-SERVICES -d 172.17.0.241/32 -p tcp -m comment --comment "default/nginx loadbalancer IP" -m tcp --dport 80 -j KUBE-EXT-2CMXP7HKUVJN7L6M

# Agora, o tráfego é roteado apenas para Pods no mesmo worker.

egrep 'KUBE-SVL-2CMXP7HKUVJN7L6M' /tmp/iptables
-A KUBE-SVL-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.6:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-C4VXQDW52UV45WW3
-A KUBE-SVL-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.7:80" -j KUBE-SEP-DST4PJJC54MIXJRG

# As solicitações só chegam aos Pods no mesmo nó
#
kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl
while true; do curl -I http://10.96.247.192; done

```

[Menu](#-menu)

# 🚀 Criar objeto - Estratégias de Deployment

```bash
Deployment   => stateless applications ( scalable applications )

                           -----------
                           Deployment
                           -----------
                                |
                ________________|_____________
                |               |             |
                |               |             |
           ReplicaSet1     ReplicaSet2     ReplicaSet3
                |               |             |
                |               |             |
          -----------------------------------------------
           |    |   |       |   |   |      |   |    |
           |    |   |       |   |   |      |   |    |
         Pod1 Pod2 Pod3   Pod1 Pod2 Pod3  Pod1 Pod2 Pod3

# Como a implantação (Deployment) interage com os conjuntos de réplicas?
# A implantação (Deployment) coordena os ReplicaSets, e os ReplicaSets criam os Pods. Cada ReplicaSet define quantas réplicas estarão em execução.

# O que é uma atualização gradual?
# É o termo usado quando atualizo minhas cargas de trabalho (Pods), por exemplo, por meio do meu manifesto (Deployment).
#
# A implantação (Deployment) cria 1 ReplicaSet com 3 Pods; agora preciso alterar a imagem no manifesto.
#
# Quando a implantação (Deployment) é aplicada, outro ReplicaSet (replicaset2) é criado com três novos Pods; isso ocorre gradualmente.
#
# Existem outras estratégias de implantação, como, por exemplo, a estratégia "canary", mas nesta (atualização contínua), o ReplicaSet1 remove (-) um Pod como
# O ReplicaSet2 adiciona (+) um Pod.
#
# Manter o ReplicaSet antigo me permite DESFAZER (reverter) para ele.
```

[Menu](#-menu)

# 🚀 Criar objeto - Implantar Canary

```bash
Canary Deploy ( the manual way )

( User ) => LoadBalancer
               |
               |
               |
         -----------------
        |                 |
        |                 |
        |                 |
    80%( v1/old )    20%( v2/new )

# Gerando um modelo
k neat <<< $(k create deployment --image nginx --replicas 0 nginx-blue --dry-run=client -o yaml)

# Crie duas Deployments: uma azul com 1 réplica e outra verde com 9 réplicas

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-blue
  name: nginx-blue
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: httpd
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-green
  name: nginx-green
spec:
  replicas: 9
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: httpd
        name: nginx
---
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: nginx
  type: LoadBalancer
EOF

# Todos os Pods fazem parte do mesmo pool (mesmo seletor)
selector:
  app: nginx


k get deployments.apps
NAME          READY   UP-TO-DATE   AVAILABLE   AGE
nginx-blue    1/1     1            1           38s
nginx-green   9/9     9            9           38s

kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl

i=0; while [[ $i -le 10 ]]; do echo $i; curl nginx -I; let i=i+1; done

# Forçar cada solicitação a abrir uma nova conexão TCP, para que cada solicitação possa acessar um Pod diferente
keep-alive     # → reuse connection → same pod
--no-keepalive # → new connection → new pod

i=0; while [[ $i -le 10 ]]; do echo $i; curl -s -I --no-keepalive nginx | grep nginx; let i=i+1; done

...
...

9
HTTP/1.1 200 OK
Server: nginx/1.29.8
Date: Tue, 14 Apr 2026 14:16:28 GMT
Content-Type: text/html
Content-Length: 896
Last-Modified: Tue, 07 Apr 2026 11:37:12 GMT
Connection: close
ETag: "69d4ec68-380"
Accept-Ranges: bytes

10
HTTP/1.1 200 OK
Date: Tue, 14 Apr 2026 14:16:28 GMT
Server: Apache/2.4.66 (Unix)
Last-Modified: Fri, 07 Nov 2025 08:23:08 GMT
ETag: "bf-642fce432f300"
Accept-Ranges: bytes
Content-Length: 191
Connection: close
Content-Type: text/html
```
[Menu](#-menu)

# 🚀 Criar objeto - Implantar Blue-Green

```bash
# Implantação Blue-Green (método manual)
#
# Eu inicio toda a aplicação em um segundo conjunto de Pods e redireciono o tráfego alterando o seletor de Service.

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-blue
  name: nginx-blue
spec:
  replicas: 5
  selector:
    matchLabels:
      app: nginx-blue-service
  template:
    metadata:
      labels:
        app: nginx-blue-service
    spec:
      containers:
      - image: httpd
        name: httpd
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx-green
  name: nginx-green
spec:
  replicas: 5
  selector:
    matchLabels:
      app: nginx-green-service
  template:
    metadata:
      labels:
        app: nginx-green-service
    spec:
      containers:
      - image: nginx
        name: nginx
---
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: nginx-blue-service
  type: LoadBalancer
EOF

k get deployments.apps
NAME          READY   UP-TO-DATE   AVAILABLE   AGE
nginx-blue    5/5     5            5           99s
nginx-green   5/5     5            5           99s

kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl

# O azul representa o Apache

/ # i=0; while [[ $i -le 10 ]]; do curl -sSL nginx -I | grep Server; let i=i+1; done
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)
Server: Apache/2.4.62 (Unix)

cat <<EOF | k apply -f -
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: nginx-green-service
  type: LoadBalancer
EOF

# O verde representa o nginx

/ # i=0; while [[ $i -le 10 ]]; do curl -sSL nginx -I | grep Server; let i=i+1; done
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
Server: nginx/1.27.3
```

[Menu](#-menu)

# 🚀 Criar objeto – ConfigMap x Secrets

```bash

# ConfigMaps e Secrets => Objetos do Kubernetes
#
# ConfigMap => formado por pares key=value
# Secret    => valores armazenados no formato base64
#
# Ambos injetam dados em um Pod.
#
# Como você os injeta no Pod?
# - Como variáveis de ambiente
# - Montados como arquivos no sistema de arquivos
# - Um segredo geralmente é um arquivo de texto (por exemplo, o Vault)
#
# Observação: um Secret não é criptografado, apenas codificado (base64)
```
[Menu](#-menu)

# 🚀 Criar objeto - ConfigMap

```bash

# Um ConfigMap é um recurso da API do Kubernetes que armazena dados de configuração não confidenciais como pares chave-valor ou arquivos.
# Os ConfigMaps separam a configuração das imagens de contêiner, permitindo que você modifique as configurações do aplicativo sem precisar recompilar as imagens.
# Eles podem ser preenchidos com valores literais, arquivos individuais ou diretórios inteiros e utilizados em Pods como variáveis
# de ambiente, argumentos de comando ou arquivos de volume.

# Os ConfigMaps armazenam dados de configuração não confidenciais, como variáveis de ambiente ou arquivos de configuração.

# Um ConfigMap pode ser utilizado por Pods e outros componentes do Kubernetes de várias maneiras:

• Como variáveis de ambiente
• Em comandos ou argumentos
• Como volumes montados
• Para personalizar nomes de arquivos e permissões ao montar.
• Por componentes do sistema


k get cm -n kube-system
NAME                                                   DATA   AGE
coredns                                                1      7h35m
extension-apiserver-authentication                     6      7h35m
kube-apiserver-legacy-service-account-token-tracking   1      7h35m
kube-proxy                                             2      7h35m
kube-root-ca.crt                                       1      7h35m
kubeadm-config                                         1      7h35m
kubelet-config                                         1      7h35m


k get cm -n kube-system coredns -o yaml | k neat
apiVersion: v1
data:
  Corefile: |
    .:53 {
        errors
        health {
           lameduck 5s
        }
        ready
        kubernetes cluster.local in-addr.arpa ip6.arpa {
           pods insecure
           fallthrough in-addr.arpa ip6.arpa
           ttl 30
        }
        prometheus :9153
        forward . /etc/resolv.conf {
           max_concurrent 1000
        }
        cache 30 {
           disable success cluster.local
           disable denial cluster.local
        }
        loop
        reload
        loadbalance
    }
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system

# Corefile => a chave
# Tudo o que vem depois do "|" é o valor (em várias linhas)

k create configmap --help
k create configmap my-config --from-literal=key1=config1 --from-literal=key2=config2

k get cm

k get cm my-config -o yaml
apiVersion: v1
data:
  key1: config1
  key2: config2
kind: ConfigMap
metadata:
  creationTimestamp: "2026-04-20T20:33:35Z"
  name: my-config
  namespace: default
  resourceVersion: "17859"
  uid: d13be0b6-a1c1-4951-9719-55a6341a656a

# Excluir ConfigMap
k delete cm my-config

https://kubernetes.io/docs/concepts/configuration/configmap/

# Gerar um modelo
k neat <<< $(k create deployment --image nginx --replicas 1 nginx --dry-run=client -o yaml)

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
          - name: VHOSTS_PAULO
            valueFrom:
              configMapKeyRef:
                name: virtualhost
                key: nginx.prgs.corp
          - name: API_URL
            valueFrom:
              configMapKeyRef:
                  name: virtualhost
                  key: api.prgs.corp
EOF

# E se algo der errado?
NAME                    READY   STATUS                       RESTARTS   AGE
nginx-96b46d48d-h6ft2   0/1     CreateContainerConfigError   0          8s

# Obter eventos
k describe pod nginx-96b46d48d-h6ft2

# O erro ocorreu porque o ConfigMap não existe

Events:
  Type     Reason     Age               From               Message
  ----     ------     ----              ----               -------
  Normal   Scheduled  56s               default-scheduler  Successfully assigned default/nginx-96b46d48d-h6ft2 to prgs-worker
  Normal   Pulled     54s               kubelet            Successfully pulled image "nginx" in 1.244s (1.244s including waiting). Image size: 62960006 bytes.
  Normal   Pulled     52s               kubelet            Successfully pulled image "nginx" in 1.679s (1.679s including waiting). Image size: 62960006 bytes.
  Normal   Pulled     40s               kubelet            Successfully pulled image "nginx" in 1.247s (1.247s including waiting). Image size: 62960006 bytes.
  Normal   Pulled     23s               kubelet            Successfully pulled image "nginx" in 1.383s (1.383s including waiting). Image size: 62960006 bytes.
  Normal   Pulling    9s (x5 over 56s)  kubelet            Pulling image "nginx"
  Warning  Failed     8s (x5 over 54s)  kubelet            Error: configmap "virtualhost" not found
  Normal   Pulled     8s                kubelet            Successfully pulled image "nginx" in 1.25s (1.25s including waiting). Image size: 62960006 bytes.


# Notas
# Para evitar o erro acima, use optional: true

# Por padrão, um ConfigMap deve existir antes que um Pod possa referenciá-lo. Para tornar um ConfigMap opcional, adicione:
optional: true

# Exemplo:
env:
- name: SPECIAL_LEVEL_KEY
  valueFrom:
    configMapKeyRef:
      name: special-config
      key: special.how
      optional: true


cat <<EOF | k apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
data:
  vhost: "prgs.corp"
  api_url: "https://api.prgs.corp"
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
          - name: VHOSTS_PAULO
            valueFrom:
              configMapKeyRef:
                name: virtualhost
                key: vhost
          - name: API_URL
            valueFrom:
              configMapKeyRef:
                  name: virtualhost
                  key: api_url
EOF


# Obter o nome do Pod
k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}'

# Extrair variáveis
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- env | egrep 'VHOSTS_PAULO|API_URL'
VHOSTS_PAULO=prgs.corp
API_URL=https://api.prgs.corp

# Excluir tudo
k delete deployments.apps nginx && k delete cm virtualhost

#============================= ConfigMap sem SubPaths ==============================

# Gerar um modelo
k neat <<< $(k create deployment --image nginx --replicas 1 nginx --dry-run=client -o yaml)

cat <<EOF | k apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
data:
  vhost: "prgs.corp"
  api_url: "https://api.prgs.corp"
  index.html: |
    <html>
      <h1>
        Index.html Prgs Corp
      </h1>
    </html>
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
           - name: VHOSTS_PAULO
             valueFrom:
               configMapKeyRef:
                  name: virtualhost
                  key: vhost
           - name: API_URL
             valueFrom:
                configMapKeyRef:
                   name: virtualhost
                   key: api_url
        volumeMounts:
        - name: index-html
          mountPath: "/usr/share/nginx/html"
          readOnly: true
      volumes:
      - name: index-html
        configMap:
          name: virtualhost
          items:
          - key: "index.html"
            path: "index.html"
EOF

# Criar o Service
k expose deployment nginx --type=ClusterIP --port=80 --target-port=80

# Dessa forma, todo o HTML neste diretório (/usr/share/nginx/html) é substituído

kubectl run -i --tty --image alpine test --restart=Never --rm
apk add curl
curl nginx
<html>
  <h1>
    Index.html Prgs Corp
  </h1>
</html>

# Aqui, todo o volume está montado no diretório, de modo que o conteúdo original da pasta fica oculto (substituído).
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- ls /usr/share/nginx/html
index.html


#==================== ConfigMap com subPath — Evite a substituição =====================

# Para evitar a substituição de todo o diretório e substituir apenas o arquivo index.html, precisamos ajustar o Deployment.
# Com essa abordagem, a pasta não é sobrescrita.

cat <<EOF | k apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
data:
  vhost: "prgs.corp"
  api_url: "https://api.prgs.corp"
  index.html: |
    <html>
      <h1>
        Index.html Prgs Corp
      </h1>
    </html>
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
           - name: VHOSTS_PAULO
             valueFrom:
               configMapKeyRef:
                  name: virtualhost
                  key: vhost
           - name: API_URL
             valueFrom:
                configMapKeyRef:
                   name: virtualhost
                   key: api_url
        volumeMounts:
        - name: index-html
          mountPath: "/usr/share/nginx/html/index.html"
          subPath: "index.html"
          readOnly: true
      volumes:
      - name: index-html
        configMap:
          name: virtualhost
          items:
          - key: "index.html"
            path: "index.html"
EOF


# Obter o nome do Pod
k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}'

# Extrair variáveis
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- env | egrep 'VHOSTS_PAULO|API_URL'
VHOSTS_PAULO=prgs.corp
API_URL=https://api.prgs.corp

# Como o subPath foi usado, o arquivo original 50x.html ainda está lá
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- ls /usr/share/nginx/html
50x.html  index.html

# O arquivo index.html é substituído pelo conteúdo gerenciado pelo ConfigMap.
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- cat /usr/share/nginx/html/index.html
<html>
  <h1>
    Index.html Prgs Corp
  </h1>
</html>

# Mais exemplos...

mkdir primary
echo "c" > primary/cyan && \
echo "m" > primary/magenta && \
echo "y" > primary/yellow && \
echo "k" > primary/black && \
echo "known as key" >> primary/black && \
echo "blue" > favorite

k create configmap colors \
    --from-literal=text=black \
    --from-file=./favorite \
    --from-file=./primary/

k get configmap colors -o yaml
apiVersion: v1
data:
black: |
    k
    known as key
cyan: |
    c
favorite: |
    blue
magenta: |
    m
text: black
yellow: |
    y
kind: ConfigMap
<output_omitted>


cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  name: shell-demo
spec:
  containers:
  - name: nginx
    image: nginx:1.29.6
    env:
    - name: ilike
      valueFrom:
        configMapKeyRef:
          name: colors
          key: favorite
EOF

# Verifique as variáveis de ambiente...
k exec shell-demo -- /bin/bash -c 'echo $ilike'
blue


k delete pod shell-demo
cat <<EOF | k create -f -
apiVersion: v1
kind: Pod
metadata:
  name: shell-demo
spec:
  containers:
  - name: nginx
    image: nginx:1.29.6
    envFrom:
    - configMapRef:
        name: colors
EOF

kubectl exec shell-demo -- /bin/bash -c 'env | egrep "cyan|yellow|black|favorite|magenta"'


cat <<EOF | k apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: fast-car
  namespace: default
data:
  car.make: Ford
  car.model: Mustang
  car.trim: Shelby
EOF

kubectl get configmap fast-car -o yaml


k delete pod shell-demo
cat <<EOF | k create -f -
apiVersion: v1
kind: Pod
metadata:
  name: shell-demo
spec:
  containers:
  - name: nginx
    image: nginx:1.29.6
    volumeMounts:
    - name: car-vol
      mountPath: /etc/cars
    envFrom:
    - configMapRef:
        name: colors
  volumes:
  - name: car-vol
    configMap:
      name: fast-car
EOF

# Para o Pod, /etc/cars é um ponto de montagem.
# Ele aparece como uma montagem separada dentro do namespace de montagem do
# contêiner, mas isso não significa que haja uma partição física dedicada para
# /etc/cars.

kubectl exec shell-demo -- /bin/bash -c 'df -ha |grep car'
/dev/vda1        96G  4.1G   92G   5% /etc/cars

# Imprimir o conteúdo do arquivo
kubectl exec shell-demo -- /bin/bash -c 'cat /etc/cars/car.trim && xargs'
Shelby

```
[Menu](#-menu)

# 🚀 Criar objeto - ConfigMap, Vhost e Ingress

```bash
k expose deployment nginx --type=ClusterIP --port=80 --target-port=80 --dry-run=client -o yaml

cat <<EOF | k apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
data:
  vhost: "prgs.corp"
  api_url: "https://api.prgs.corp"
  index.html: |
    <html>
      <h1>
        Index.html prgs.corp (from the ConfigMap)
      </h1>
    </html>
  index_app1.html: |
    <html>
      <h1>
        I am the App1 index
      </h1>
    </html>
  vhost_app1.conf: |
    server {
        listen 80;
        listen [::]:80;
        server_name app.prgs.corp www.prgs.corp;
        root /usr/share/nginx/app1;
        index index.html index.htm index.nginx-debian.html;
    }
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
           - name: VHOSTS_PAULO
             valueFrom:
               configMapKeyRef:
                  name: virtualhost
                  key: vhost
           - name: API_URL
             valueFrom:
                configMapKeyRef:
                   name: virtualhost
                   key: api_url
        volumeMounts:
        - name: index-html
          mountPath: "/usr/share/nginx/html/index.html"
          subPath: "index.html"
          readOnly: true
        - name: index-app1-html
          mountPath: "/usr/share/nginx/app1/index.html"
          subPath: "index.html"
          readOnly: true
        - name: vhost-app1-conf
          mountPath: "/etc/nginx/conf.d/vhost.conf"
          subPath: "vhost.conf"
      volumes:
        - name: index-html
          configMap:
            name: virtualhost
            items:
            - key: "index.html"
              path: "index.html"
        - name: index-app1-html
          configMap:
            name: virtualhost
            items:
            - key: "index_app1.html"
              path: "index.html"
        - name: vhost-app1-conf
          configMap:
            name: virtualhost
            items:
            - key: "vhost_app1.conf"
              path: "vhost.conf"
---
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: nginx
  type: ClusterIP
status:
  loadBalancer: {}
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: prgs-ingress
spec:
  ingressClassName: nginx
  rules:
  - host: "app.prgs.corp"
    http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
  - http:
      paths:
      - path: /
        pathType: ImplementationSpecific
        backend:
          service:
            name: nginx
            port:
              number: 80
EOF

k get svc -n ingress-nginx
NAME                                 TYPE           CLUSTER-IP      EXTERNAL-IP    PORT(S)                      AGE
ingress-nginx-controller             LoadBalancer   10.110.246.62   172.17.0.240   80:31548/TCP,443:30114/TCP   5m29

pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')
k exec -it $pod -- ls /etc/nginx/conf.d/vhost.conf
k exec -it $pod -- cat /etc/nginx/conf.d/vhost.conf
k exec -it $pod -- nginx -t
k exec -it $pod -- ls /usr/share/nginx/app1/index.html
k exec -it $pod -- cat /usr/share/nginx/app1/index.html


k get pod -o wide
NAME                     READY   STATUS    RESTARTS   AGE    IP            NODE          NOMINATED NODE   READINESS GATES
nginx-5b56d896c6-4b4rh   1/1     Running   0          4m6s   10.244.1.9    prgs-worker   <none>           <none>


kubectl run -i --tty --image alpine test --restart=Never --rm
apk add curl

# Solicitação diretamente ao Pod — sem um host virtual
/ # curl 10.244.1.9
<html>
  <h1>
    Index.html prgs.corp (from the ConfigMap)
  </h1>
</html>

# Solicitação diretamente ao Pod — com um host virtual
/ # curl 10.244.1.9 -H "Host: app.prgs.corp"
<html>
  <h1>
    I am the App1 index
  </h1>
</html


# Solicitação por meio do Ingress — sem um host virtual
curl 172.17.0.240
<html>
  <h1>
    Index.html prgs.corp (from the ConfigMap)
  </h1>
</html>

# Solicitação por meio do Ingress — com um host virtual
curl 172.17.0.240 -H "Host: app.prgs.corp"
<html>
  <h1>
    I am the App1 index
  </h1>
</html>

#================================ Volumes projetados =================================
#
# Permite combinar várias fontes em um único volume e expor a mesma fonte em dois ou mais caminhos.
#
cat <<EOF | k apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
data:
  index.html: |
    <html>
      <h1>
        New Index.html (from the ConfigMap)
      </h1>
    </html>
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
            - name: all-in-one
              mountPath: "/usr/share/nginx/html"
              readOnly: true
      volumes:
        - name: all-in-one
          projected:
            sources:
              - configMap:
                  name: virtualhost
                  items:
                    - key: "index.html"
                      path: "index.html"
                    - key: "index.html"
                      path: "index2.html"
EOF

k get pods
NAME                     READY   STATUS    RESTARTS   AGE
nginx-66d8fc6cdb-s9x7q   1/1     Running   0          13s

# Temos dois arquivos diferentes que fazem referência à mesma fonte (ConfigMap)
k exec nginx-66d8fc6cdb-s9x7q -- bash -c "ls /usr/share/nginx/html"
index.html
index2.html
```

[Menu](#-menu)

# 🚀 Criar objeto - Secrets

```bash

# Os Secrets podem ser montados como volumes ou expostos como variáveis de ambiente nos Pods, proporcionando acesso seguro aos contêineres.
# Os Secrets armazenam dados confidenciais, como senhas ou chaves SSH, no formato base64-encoded.

#**************** Criptografia de Secrets em repouso *******************
#
# Para ativar a criptografia, você deve:

👉 Crie uma EncryptionConfiguration com uma ou mais chaves de criptografia.

👉 Inicie o servidor da API com o sinalizador --encryption-provider-config, indicando o arquivo de configuração.

👉 Escolha um provedor de criptografia, como aescbc ou kms.

# Uma vez ativados, os Secrets são criptografados ao serem gravados no etcd.
# Para habilitar totalmente a criptografia para os Secrets existentes, é necessário recriá-los, já que a criptografia ocorre apenas na gravação.

👉 Durante a descriptografia, todas as chaves de um provedor são testadas.

👉 Para a criptografia, é sempre utilizada a primeira chave do primeiro provedor.

👉 Para alternar as chaves, crie uma nova chave, reinicie o kube-apiserver e, em seguida, recrie todos os Secrets para criptografá-los com a nova chave.

# Os Secrets podem ser disponibilizados aos Pods de duas maneiras principais: (arquivo de volume ou variáveis de ambiente)

k create secret --help

# Comandos disponíveis:
# docker-registry     Creates a secret to be used with the Docker Registry
# generic             Creates a secret "from a local file", directory, or literal value
# tls                 Creates a TLS type secret

k create secret generic credentials --from-literal=username=admin
k get secrets

base64 -d <<< $(k get secrets credentials -o=jsonpath='{.data.username}') && echo

https://kubernetes.io/docs/concepts/configuration/secret/#secret-types

apiVersion: v1
kind: Secret
metadata:
  name: secret-basic-auth
type: kubernetes.io/basic-auth
stringData:
  username: admin # required field for kubernetes.io/basic-auth
  password: t0p-Secret # required field for kubernetes.io/basic-auth

#================================ Secrets a partir de um arquivo =================================
#
echo "password" > key.txt

# Defina o nome da chave
k create secret generic sec-file-01 --from-file=password=./key.txt
k get secrets
k describe secrets sec-file-01
base64 -d <<< $(k get secrets sec-file-01 -o=jsonpath='{.data.password}')

# Como a chave não foi fornecida, o nome do arquivo passa a ser a chave.
k create secret generic sec-file-02 --from-file=./key.txt
k get secrets
k describe secrets sec-file-02
base64 -d <<< $(k get secrets sec-file-02 -o=jsonpath='{.data.key\.txt}')

# Combinando uma chave literal com um arquivo
k create secret generic sec-file-03 --from-literal=key=value --from-file=./key.txt
k get secrets
k describe secrets sec-file-03
base64 -d <<< $(k get secrets sec-file-03 -o=jsonpath='{.data.key\.txt}')
base64 -d <<< $(k get secrets sec-file-03 -o=jsonpath='{.data.key}')

#=============================== Codificação de Secrets ===================================
#
# Gerar um manifesto de Secret com dados codificados
#
echo -n "secret" | base64

k create secret \
  generic credentials \
  --from-literal=username=admin \
  --from-literal=password=admin \
  --type=kubernetes.io/basic-auth \
  --dry-run=client \
  -o yaml

cat <<EOF | k apply -f -
apiVersion: v1
kind: Secret
metadata:
  name: credentials
type: kubernetes.io/basic-auth
data:
  password: YWRtaW4=
  username: YWRtaW4=
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: virtualhost
data:
  vhost: "prgs.com"
  api_url: "https://api.prgs.com"
  index.html: |
    <html>
      <h1>
        New Index.html (from the ConfigMap)
      </h1>
    </html>
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        env:
           - name: VHOSTS_PAULO
             valueFrom:
               configMapKeyRef:
                  name: virtualhost
                  key: vhost
           - name: API_URL
             valueFrom:
                configMapKeyRef:
                   name: virtualhost
                   key: api_url
           - name: USERNAME
             valueFrom:
                secretKeyRef:
                   name: credentials
                   key: username
        volumeMounts:
        - name: index-html
          mountPath: "/usr/share/nginx/html/index.html"
          subPath: "index.html"
          readOnly: true
        - name: secret-password
          mountPath: "/secret"
          readOnly: true
      volumes:
        - name: index-html
          configMap:
            name: virtualhost
            items:
            - key: "index.html"
              path: "index.html"
        - name: secret-password
          secret:
            secretName: credentials
EOF

k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- ls /

# O Secret está montado como um diretório (/secret), com um arquivo por chave, por exemplo, (username).

k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- cat /secret/username && echo
admin

#*************** Limitações *******************
#
# Os Secrets são armazenados no nó no tmpfs (armazenamento em memória), garantindo que não sejam gravados no disco.
# Eles são entregues apenas aos nós que executam o Pod solicitante.


# Mais exemplos:

kubectl create secret generic mysql --from-literal=password=root

apiVersion: v1
kind: Pod
metadata:
  name: db-pod
  namespace: default
spec:
  containers:
  - name: dbpod
    image: mysql:8.0
    env:
    - name: MYSQL_ROOT_PASSWORD
      valueFrom:
        secretKeyRef:
          name: mysql
          key: password
```

[Menu](#-menu)

# 🚀 Criar objeto - PV de armazenamento

```bash

# Um PersistentVolume é um recurso de armazenamento para todo o cluster, que pode ser pré-provisionado
# por um administrador ou provisionado dinamicamente por uma classe de armazenamento.
# Os PVs podem ser suportados por diversos sistemas de armazenamento, como NFS, armazenamento em nuvem (por exemplo, AWS EBS) ou Ceph.
#
# Vamos dividir o tópico de armazenamento em três temas:
# - Provisionamento dinâmico
# - Provisionamento estático
# - Modos de acesso
#
#========================== Provisionamento estático  ===============================
#
# Neste modelo, consideramos:
                              POD
                                |
                                |
                              PVC
                                |
                                |
                               PV
                                |
                                |
(POD Controller) =>  PVC (Persistent Volume Claim) => PV ( Persistent Volume )

#
# Infra:
#
# Persistent Volume (PV) => precisamos de um objeto PersistentVolume; existem vários tipos de volumes
# persistentes e, uma vez criado, ele pode ser disponibilizado para os Pods.
#
# No PV, você (o administrador) define o tipo, as características e o tamanho.
# Isso fornece ao cluster um objeto para armazenar dados de forma persistente.
#
# Um cenário comum é ter um disco externo conectado a um dos Nodes (Worker).
#
# Nesse nó específico ao qual o disco está conectado, você pode gravar os dados nesse volume.
# Esse tipo de provisionamento é chamado de "local"; por exemplo, criar um PV de 100GB
#
# PV => Armazenamento que estou disponibilizando
#
# Aplicativo:
#
# Reivindicação de Volume Persistent Volume Claim (PVC) => o aplicativo então reivindica (solicita) esse volume;
# esse objeto (PVC) solicita uma parte dele (por exemplo, 5GB) para atender ao Pod.
#
# Observação:
# O Pod não se comunica diretamente com o PV
#
# Um PVC é uma solicitação de uma parte desse armazenamento. Cada aplicativo possui seu próprio PVC.
#

https://kubernetes.io/docs/concepts/storage/volumes/

https://kubernetes.io/docs/concepts/storage/volumes/#local

# Para ilustrar, começaremos com o PV (PersistentVolume)
#
# Um PV tem escopo de cluster, o que significa que ele não pertence a NENHUM namespace.
#
k api-resources| grep persis
persistentvolumeclaims              pvc          v1                                true         PersistentVolumeClaim
persistentvolumes                   pv           v1                                false        PersistentVolume
#
#
# kubectl get nodes -o custom-columns=NAME:.metadata.name,LABELS:.metadata.labels
#
k get node --show-labels
NAME                 STATUS   ROLES           AGE     VERSION   LABELS
prgs-control-plane   Ready    control-plane   6m38s   v1.34.0   beta.kubernetes.io/arch=amd64,
                                                                beta.kubernetes.io/os=linux,
                                                                kubernetes.io/arch=amd64,
                                                                kubernetes.io/hostname=prgs-control-plane,
                                                                kubernetes.io/os=linux,
                                                                node-role.kubernetes.io/control-plane=
prgs-worker          Ready    worker-apps     13m     v1.34.0   beta.kubernetes.io/arch=amd64,
                                                                beta.kubernetes.io/os=linux,
                                                                kubernetes.io/arch=amd64,
                                                                kubernetes.io/hostname=prgs-worker,
                                                                kubernetes.io/os=linux,
                                                                kubernetes.io/role=worker-apps,prgs/apps=true


# No meu ambiente, tenho apenas 1 nó do control plane e 1 nó de worker
#
docker exec prgs-worker bash -c "mkdir -p /data"
docker exec prgs-worker bash -c "ls -la /"

###################
# Criar PV
###################

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolume
metadata:
  name: prgs-worker-pv
spec:
  capacity:
    storage: 1Gi
  volumeMode: Filesystem
  accessModes:
  - ReadWriteOnce
  storageClassName: ""
  local:
    path: /data
  nodeAffinity:
    required:
      nodeSelectorTerms:
      - matchExpressions:
        - key: kubernetes.io/hostname
          operator: In
          values:
          - prgs-worker
EOF

# POLÍTICA DE RECUPERAÇÃO => Retain (os dados não serão excluídos)
# STATUS         => Disponível (não vinculado a nenhum PVC)

k get pv
NAME             CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM   STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
prgs-worker-pv   1Gi        RWO            Retain           Available                          <unset>
```

[Menu](#-menu)

# 🚀 Criar objeto - Volumes efêmeros de armazenamento local

```bash

# O kubelet cria um diretório no sistema de arquivos local do nó.
# Este diretório representa o volume emptyDir.
# O kubelet faz o bind-mount deste diretório no contêiner em:

┌────────────────────────────────────┐
│ /var/lib/kubelet/pods/<UID>/       │
│     volumes/kubernetes.io~empty-dir│
│         /scratch-volume            │
│              │                     │
└──────────────┼─────────────────────┘
               │ bind mount
               ▼
           Container
           /scratch

#**************** Volumes locais e efêmeros ************************

# emptyDir cria um diretório temporário no sistema de arquivos do nó host, inicializado quando o Pod é
# criado e excluído quando o Pod é encerrado. Útil para espaço de trabalho ou armazenamento em cache
# temporário.
#
# Armazenamento temporário para espaço de trabalho, cache ou compartilhamento de dados entre contêineres em um Pod.

✅ Pros: Simple to set up; no external dependencies.

❌ Cons: Non-persistent; data is lost when the Pod is deleted.

apiVersion: v1
kind: Pod
metadata:
  name: fordpinto
  namespace: default
spec:
  containers:
  - name: gastank
    image: simpleapp
    command:
    - sleep
    - "3600"
    volumeMounts:
    - name: scratch-volume
      mountPath: /scratch
  volumes:
  - name: scratch-volume
    emptyDir: {}


# emptyDir utiliza o armazenamento local do Node no qual o Pod está em execução.

#************************* HostPath ********************************

# * hostPath monta um arquivo, diretório ou dispositivo (por exemplo, soquete de arquivo, dispositivo de bloco) do sistema de arquivos do nó host diretamente no Pod.

# Usado para acessar recursos específicos do nó, como logs ou arquivos de configuração.

✅ Pros: Direct access to host resources; for flexibility, DirectoryOrCreate and FileOrCreate options allow Kubernetes to create resources on the host if they don’t already exist.

❌ Cons: Tightly coupled to the node; not portable across clusters; potential security risks.


#************************* Volumes baseados em rede *********************

• nfs (Sistema de Arquivos em Rede): Oferece armazenamento de arquivos compartilhado que vários Pods podem montar simultaneamente.

• iSCSI (Internet Small Computer Systems Interface): Oferece armazenamento em nível de bloco que pode ser conectado por meio de uma rede.


#************************* Outros tipos de Volume *************************

• downwardAPI: Exposes Pod metadata (e.g., labels, annotations) as files.

• secret: Mounts sensitive data from a Kubernetes Secret (e.g., API keys).

• configMap: Mounts configuration data from a ConfigMap (e.g., settings files).

• projected: Combines multiple sources (e.g., Secrets, ConfigMaps, downwardAPI) into a single volume.

• local: Monta um disco ou partição local, útil para cargas de trabalho de alto desempenho.

• fc (Fibre Channel), flocker, portworxVolume, quobyte, scaleIO, storageos: Armazenamento especializado para plataformas ou provedores específicos.

• persistentVolumeClaim: References a PersistentVolumeClaim for persistent storage.

• csi: Utiliza um driver da Interface de Armazenamento de Contêineres (CSI) para armazenamento flexível e específico do fornecedor.
```

[Menu](#-menu)

# 🚀 Criar objeto - PVC para armazenamento

```bash

# Um PersistentVolumeClaim é uma solicitação feita por um Pod para usar um PV que atenda a critérios específicos (por exemplo, tamanho, modo de acesso).
# Uma vez vinculado, o PV é reservado para o Pod e persiste após o término do Pod, permitindo que outros Pods o reivindiquem e reutilizem os dados.

###################
# Criar PVC
###################

https://kubernetes.io/docs/concepts/storage/persistent-volumes/

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims

# No meu ambiente, já existe uma StorageClass, mas ela NÃO SERÁ usada para este PVC.
# Se eu omitir o storageClassName, será utilizada a StorageClass padrão do cluster (provisionamento dinâmico).
#
# Observações:
# Portanto, PRECISO definir storageClassName como uma string vazia e definir volumeName como o PV criado na etapa anterior.
#
k explain pvc.spec.storageClassName

k get sc
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  150m


cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-worker-pvc
spec:
  accessModes:
    - ReadWriteOnce
  volumeMode: Filesystem
  resources:
    requests:
      storage: 10Mi
  storageClassName: ""
  volumeName: prgs-worker-pv
EOF

k get pvc
NAME              STATUS   VOLUME           CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
prgs-worker-pvc   Bound    prgs-worker-pv   1Gi        RWO                           <unset>                 114s

# O Kubernetes vincula o PVC ao PV assim que encontra uma correspondência válida.

k describe pvc prgs-worker-pvc

# Doc
k explain deployment.spec.template.spec
k explain deployment.spec.template.spec.volumes
k explain deployment.spec.template.spec.volumes | grep required
name	<string> -required-

k explain deployment.spec.template.spec.volumes.persistentVolumeClaim
k explain deployment.spec.template.spec.volumes.persistentVolumeClaim | grep required
claimName	<string> -required-

k explain deployment.spec.template.spec.containers.volumeMounts | grep required
mountPath	<string> -required-
name	<string> -required-

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: prgs-worker-pvc
EOF

docker exec prgs-worker bash -c "ls -la /data"

pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

k exec -it $pod -- bash -c "cd /data && for i in {1..20}; do dd if=/dev/zero of=foo.\$i bs=1MB count=1; done"

k exec -it $pod -- bash -c "du -hs /data"


# Vamos pensar...
#
# Criei um PV de 1GB...
#
# Também criei um PVC de 10MB, mas gerei 20MB de arquivos.
#
# Como isso é possível?

✅  A PVC does not limit space by itself.
✅  A local PV has no quota (you need LVM with a size-limited volume, or a StorageClass such as Ceph (RBD) / Longhorn).
✅  Here, the whole filesystem where the PV lives is available. The actual limit depends on the storage backend.
✅  This is expected behavior.

# Mas o trecho abaixo não deveria garantir isso?

resources:
  requests:
    storage: 10Mi

✅ No! It is not a hard limit, just a minimum requirement for binding.

k exec -it $pod -- bash -c "df -h"
Filesystem                         Size  Used Avail Use% Mounted on
overlay                            466G  255G  188G  58% /
tmpfs                               64M     0   64M   0% /dev
overlay                            466G  255G  188G  58% /data
```

[Menu](#-menu)

# 🚀 Criar objeto - ResourceQuota de PVC de armazenamento

```bash

# Configuração

kubectl create namespace small

# Considere que /opt/sfw é um ponto de montagem NFS ou até mesmo uma partição no seu sistema operacional.

cat <<EOF | kubectl create -f -
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pvvol-1
spec:
  capacity:
    storage: 1Gi
  accessModes:
    - ReadWriteMany
  persistentVolumeReclaimPolicy: Retain
  nfs:
    path: /opt/sfw
    server: cp
    readOnly: false
EOF


cat <<EOF | kubectl -n small create -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-one
spec:
  accessModes:
  - ReadWriteMany
  resources:
     requests:
       storage: 200Mi
EOF

cat <<EOF | kubectl -n small create -f -
apiVersion: v1
kind: ResourceQuota
metadata:
  name: storagequota
spec:
  hard:
    persistentvolumeclaims: "10"
    requests.storage: "500Mi"
EOF

cat <<EOF | kubectl -n small create -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  generation: 1
  labels:
    run: nginx
  name: nginx-nfs
spec:
  replicas: 1
  selector:
    matchLabels:
      run: nginx
  strategy:
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 1
    type: RollingUpdate
  template:
    metadata:
      creationTimestamp: null
      labels:
        run: nginx
    spec:
      containers:
      - image: nginx:1.29.6
        name: nginx
        volumeMounts:
        - name: nfs-vol
          mountPath: /opt
        ports:
        - containerPort: 80
          protocol: TCP
        resources: {}
        terminationMessagePath: /dev/termination-log
        terminationMessagePolicy: File
      volumes:
      - name: nfs-vol
        persistentVolumeClaim:
          claimName: pvc-one
      dnsPolicy: ClusterFirst
      restartPolicy: Always
      schedulerName: default-scheduler
      securityContext: {}
      terminationGracePeriodSeconds: 30
EOF

# Exibir
kubectl describe ns small
Name:         small
Labels:       kubernetes.io/metadata.name=small
Annotations:  <none>
Status:       Active

Resource Quotas
  Name:                   storagequota
  Resource                Used   Hard
  --------                ---    ---
  persistentvolumeclaims  1      10
  requests.storage        200Mi  500Mi


# Tenho um PVC vinculado a um PV localizado em /opt/sfw
#
# Foi criada uma ResourceQuota de 500Mi, conforme mostrado acima.
#
# Meu Pod usa este PVC, e a cota já mostra 200Mi dos 500Mi em uso
#
# Crie um arquivo de 300MB na máquina que hospeda a pasta /opt/sfw, que serve de suporte ao PV

sudo dd if=/dev/zero of=/opt/sfw/bigfile bs=1M count=300

# O comando dd foi executado fora do Pod, na máquina que hospeda a pasta do PV.
# Depois de gravar 300MB de dados, o ResourceQuota ainda exibe os mesmos valores.

kubectl describe ns small
Name:         small
Labels:       kubernetes.io/metadata.name=small
Annotations:  <none>
Status:       Active

Resource Quotas
  Name:                   storagequota
  Resource                Used   Hard
  --------                ---    ---
  persistentvolumeclaims  1      10
  requests.storage        200Mi  500Mi

# Por quê?
# A ResourceQuota rastreia apenas o tamanho definido no manifesto do PVC.
# Ele não gerencia o próprio sistema de arquivos; o ResourceQuota opera no nível da API do Kubernetes.
# Ele lê o campo spec.resources.requests.storage.

# Suponha que o PVC tenha sido excluído e agora seja recriado com um valor acima da cota.

cat <<EOF | kubectl -n small create -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-one
spec:
  accessModes:
  - ReadWriteMany
  resources:
     requests:
       storage: 600Mi
EOF

Error from server (Forbidden): error when creating "pvc.yaml": persistentvolumeclaims "pvc-one" is forbidden: exceeded quota: storagequota, requested: requests.storage=200Mi, used: requests.storage=0, limited: requests.storage=600Mi
```

[Menu](#-menu)

# 🚀 Criar objeto - Armazenamento (StorageClass)

```bash

#============================= Provisionamento dinâmico =============================

                             POD
                              |
                              |
                        StorageClass
                              |
                              |
    (POD Controller) =>   Storage Class => ( NFS / Local Path)

# App
# Nada muda em relação ao provisionamento estático: ainda preciso de um PVC para solicitar parte do armazenamento.
#
# Cada aplicativo possui seu próprio PVC.
#
# A diferença é que o PVC possui um campo para definir a StorageClass, e a StorageClass define o tipo de armazenamento.
#
# Uma StorageClass é como uma prateleira com vários tipos de armazenamento à escolha, por exemplo: (EFS, que é o NFS da AWS; EBS; NFS; Longhorn)
#
# Um Pod controlador (provisionador) lida com esse comportamento dinâmico; é ele que cria o PV.
#
# Toda configuração de provisionamento dinâmico conta com um controlador que faz a mágica acontecer...
#
# StorageClasses => SEM namespace
#
# A vantagem dos volumes dinâmicos: basta escolher da lista a classe adequada para o meu PVC, e o
# Kubernetes cuida do resto, ou seja, da criação e montagem do PV.


k get storageclasses
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  47m

https://artifacthub.io/packages/helm/kvaps/nfs-server-provisioner

https://medium.com/@dikkumburage/how-to-deploy-nfs-client-provionser-31407a3746c8

# Com volumes dinâmicos, não preciso definir o volumeName (PV)
#
# Preciso definir o storageClassName
#
k get sc
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  65m

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-control-plane-pvc
spec:
  accessModes:
    - ReadWriteOnce
  volumeMode: Filesystem
  resources:
    requests:
      storage: 10Mi
  storageClassName: standard
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: prgs-control-plane-pvc
EOF


# Fisicamente, os dados são armazenados no nó
docker exec prgs-control-plane bash -c "ls -la /var/local-path-provisioner"
drwxr-xr-x  3 root root 4096 Apr 23 13:06 .
drwxr-xr-x 12 root root 4096 Apr 23 13:06 ..
drwxrwxrwx  2 root root 4096 Apr 23 13:06 pvc-1f64a261-b8b2-4e36-a8a7-33969078cc41_default_prgs-control-plane-pvc


# Cada Pod grava 10 arquivos .txt no mesmo volume.
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c 'for i in {1..10}; do touch "/data/${HOSTNAME}-$i.txt"; done'
done <<< "$pods"


# Ler os dados gravados
while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

# Todos os Pods gravam no volume.
nginx-7b98f58f85-rx2r8-1.txt
nginx-7b98f58f85-rx2r8-10.txt
nginx-7b98f58f85-rx2r8-2.txt
nginx-7b98f58f85-rx2r8-3.txt
nginx-7b98f58f85-rx2r8-4.txt
nginx-7b98f58f85-rx2r8-5.txt
nginx-7b98f58f85-rx2r8-6.txt
nginx-7b98f58f85-rx2r8-7.txt
nginx-7b98f58f85-rx2r8-8.txt
nginx-7b98f58f85-rx2r8-9.txt
nginx-7b98f58f85-s97b7-1.txt
nginx-7b98f58f85-s97b7-10.txt
nginx-7b98f58f85-s97b7-2.txt
nginx-7b98f58f85-s97b7-3.txt
nginx-7b98f58f85-s97b7-4.txt
nginx-7b98f58f85-s97b7-5.txt
nginx-7b98f58f85-s97b7-6.txt
nginx-7b98f58f85-s97b7-7.txt
nginx-7b98f58f85-s97b7-8.txt
nginx-7b98f58f85-s97b7-9.txt
nginx-7b98f58f85-wq6mg-1.txt
nginx-7b98f58f85-wq6mg-10.txt
nginx-7b98f58f85-wq6mg-2.txt
nginx-7b98f58f85-wq6mg-3.txt
nginx-7b98f58f85-wq6mg-4.txt
nginx-7b98f58f85-wq6mg-5.txt
nginx-7b98f58f85-wq6mg-6.txt
nginx-7b98f58f85-wq6mg-7.txt
nginx-7b98f58f85-wq6mg-8.txt
nginx-7b98f58f85-wq6mg-9.txt
-------------------

#******************** Provisionamento dinâmico ************************

# Permite que o cluster solicite e provisionar automaticamente armazenamento de uma fonte externa quando um PVC é criado.
# Isso elimina a necessidade de os administradores de cluster criarem manualmente volumes persistentes com
# antecedência. Em vez disso, quando um usuário envia um PVC, o servidor da API do Kubernetes provisiona
# automaticamente um PV usando uma StorageClass predefinida.

#*************** Usando o Rook para orquestração de armazenamento *************

# Com o Rook, administradores e desenvolvedores podem unificar o gerenciamento tanto da computação quanto do
# armazenamento no Kubernetes, reduzindo a complexidade e adotando o padrão nativo do Kubernetes de configuração
# declarativa e automação.

# Outro exemplo usando NFS
#
# Nó do plano de controle

sudo apt update && sudo apt install -y nfs-kernel-server
sudo mkdir /opt/sfw
sudo chmod 1777 /opt/sfw/
sudo bash -c 'echo software > /opt/sfw/hello.txt'
sudo cp /etc/exports{,.ori}
echo "/opt/sfw/ *(rw,sync,no_root_squash,subtree_check)" | sudo tee -a /etc/exports
sudo exportfs -ra

# Nós de trabalho
# Observação: meu nó do control plane se chama cp

sudo apt install -y nfs-common
showmount -e cp
Export list for cp:
/opt/sfw *

sudo mount cp:/opt/sfw /mnt
Filesystem      Size  Used Avail Use% Mounted on
tmpfs           190M  3.0M  187M   2% /run
/dev/vda1        96G  4.0G   92G   5% /
tmpfs           950M     0  950M   0% /dev/shm
tmpfs           5.0M     0  5.0M   0% /run/lock
/dev/vda16      881M   64M  756M   8% /boot
/dev/vda15      105M  6.2M   99M   6% /boot/efi
tmpfs           190M  8.0K  190M   1% /run/user/60000
cp:/opt/sfw      96G  4.4G   92G   5% /mnt

ls -l /mnt
cat /mnt/hello.txt

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pvvol-1
spec:
  capacity:
    storage: 1Gi
  accessModes:
    - ReadWriteMany
  persistentVolumeReclaimPolicy: Retain
  nfs:
    path: /opt/sfw
    server: cp
    readOnly: false
EOF


cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-one
spec:
  accessModes:
    - ReadWriteMany
  resources:
    requests:
      storage: 200Mi
EOF

k get pv
NAME      CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM             STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
pvvol-1   1Gi        RWX            Retain           Bound    default/pvc-one                  <unset>                          68d

k get pvc
NAME      STATUS   VOLUME    CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
pvc-one   Bound    pvvol-1   1Gi        RWX                           <unset>                 13s

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  generation: 1
  labels:
    run: nginx
  name: nginx-nfs
  namespace: default
spec:
  replicas: 1
  selector:
    matchLabels:
      run: nginx
  strategy:
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 1
    type: RollingUpdate
  template:
    metadata:
      creationTimestamp: null
      labels:
        run: nginx
    spec:
      containers:
        - image: nginx:1.29.6
          imagePullPolicy: Always
          name: nginx
          volumeMounts:
            - name: nfs-vol
              mountPath: /opt
          ports:
            - containerPort: 80
              protocol: TCP
          resources: {}
          terminationMessagePath: /dev/termination-log
          terminationMessagePolicy: File
      volumes:
        - name: nfs-vol
          persistentVolumeClaim:
            claimName: pvc-one
      dnsPolicy: ClusterFirst
      restartPolicy: Always
      schedulerName: default-scheduler
      securityContext: {}
      terminationGracePeriodSeconds: 30
EOF

# Descrever um Pod
k describe pod nginx-nfs-76b968c96c-wg8gj
<output_omitted>

Name:         nginx-nfs-1054709768-s8g28
Namespace:    default
Priority:     0
Node:         worker/10.244.0.4

<output_omitted>

    Mounts:
      /opt from nfs-vol (rw)

<output_omitted>

Volumes:
  nfs-vol:
    Type:       PersistentVolumeClaim (a reference to a PersistentV...
    ClaimName:  pvc-one
    ReadOnly:   false
<output_omitted>

```

[Menu](#-menu)

# 🚀 Criar objeto - Modos de acesso ao armazenamento

| Modo de acesso | Descrição | Exemplo de uso válido | Exemplo de uso inválido |
| :--- | :--- | :--- | :--- |
| **ReadWriteOnce (RWO)** | O volume pode ser montado em modo de leitura e gravação por um único nó. | Dois Pods no mesmo nó podem gravar no volume. | Um Pod em um nó diferente tenta montar o mesmo volume → Erro `FailedAttachVolume`. |
| **ReadOnlyMany (ROX)** | O volume pode ser montado como somente leitura por vários nós. | Vários Pods em nós diferentes montam o mesmo volume no modo somente leitura. | O Pod tenta montar o volume no modo de leitura e gravação → Acesso negado. |
| **ReadWriteMany (RWX)** | O volume pode ser montado em modo de leitura e gravação por vários nós. | Pods em vários nós podem ler e gravar simultaneamente no volume compartilhado. | O back-end de armazenamento não suporta RWX (por exemplo, alguns discos na nuvem) → o provisionamento falha. |
| **ReadWriteOncePod (RWOP)** | O volume pode ser montado em modo de leitura e gravação por um único Pod em um único nó. | Um Pod monta o volume de forma exclusiva, garantindo que nenhum outro Pods no cluster tenha acesso a ele. | Um segundo Pod tenta montar o volume (no mesmo nó ou em outro) → Montagem rejeitada devido à exclusividade. |

```bash

# Com este modo de acesso (ReadWriteOnce), todos os Pods agendados neste nó podem gravar.
#
# É por isso que esse diretório não foi montado no outro worker (prgs-worker)
#
✅ Meaning: the volume can be mounted read-write by ONE NODE at a time
✅ The filesystem is shared within the same node, not cluster-wide.

#================================== Modos de acesso ====================================

# AccessModes => Um PV definido como ReadWriteOnce tem seu disco conectado a apenas um nó.
#
# Mais de um Pod pode usar o mesmo disco, desde que esses Pods sejam executados no mesmo worker.
#
# persistentVolumeReclaimPolicy => O que acontece com o volume quando sua reivindicação é liberada?
# Com a política Delete, o volume e todos os seus dados são excluídos assim que o PVC for removido.
#
# Cada tipo de armazenamento suporta diferentes modos de acesso.

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#access-modes

# ReadWriteOnce (RWO) => mais de um Pod pode usar o mesmo disco/volume, desde
# que esses Pods sejam executados no mesmo worker ou que o armazenamento seja
# compartilhado (NFS).
#
# ReadWriteMany (RWX) => acesso livre para todos (todos podem ler e gravar)

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-worker-claim
spec:
  accessModes:
    - ReadWriteMany
  volumeMode: Filesystem
  resources:
    requests:
      storage: 10Mi
  storageClassName: standard
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: prgs-worker-claim
EOF

# Quando o manifesto é aplicado, o kube-scheduler tenta distribuir os Pods pelos nós do cluster.
# O que acontecerá no cenário acima?

k describe pvc prgs-worker-claim

Events:
  Type     Reason                Age                From                                                                                                Message
  ----     ------                ----               ----                                                                                                -------
  Normal   WaitForFirstConsumer  30s                persistentvolume-controller                                                                         waiting for first consumer to be created before binding
  Normal   Provisioning          15s (x2 over 30s)  rancher.io/local-path_local-path-provisioner-57c5987fd4-m2f5m_840e8c44-e7d9-427b-93e5-a2b88ac268c5  External provisioner is provisioning volume for claim "default/prgs-worker-claim"
  Warning  ProvisioningFailed    15s (x2 over 30s)  rancher.io/local-path_local-path-provisioner-57c5987fd4-m2f5m_840e8c44-e7d9-427b-93e5-a2b88ac268c5  failed to provision volume with StorageClass "standard": Only support ReadWriteOnce access mode
  Normal   ExternalProvisioning  10s (x3 over 30s)  persistentvolume-controller                                                                         Waiting for a volume to be created either by the external provisioner 'rancher.io/local-path' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.

# O erro é causado por uma incompatibilidade entre o tipo de volume e o modo de acesso solicitado.

accessModes:
  - ReadWriteMany

# Mas o provisionador que está sendo usado é o local-path-provisioner, e ele suporta apenas: ReadWriteOnce (RWO)
# A mensagem "Suporta apenas o modo de acesso ReadWriteOnce" deixa isso bem claro.
#
# Como podemos resolver isso?

accessModes:
  - ReadWriteOnce

# Com o RWO, os Pods utilizam volumes separados ou o scheduler os aloca no mesmo
# nó.
#
# Ou use um armazenamento compatível com RWX (recomendado neste caso), por
# exemplo:
# NFS
# CephFS
# Longhorn (com RWX habilitado)
# GlusterFS
```

[Menu](#-menu)

# 🚀 Criar objeto - Armazenamento CSIDriver

```bash
#
# Um objeto CSIDriver descreve um driver da Interface de Armazenamento em Contêiner (CSI) instalado no cluster (geralmente disponível).
#
# O CSI é um mecanismo padrão que permite que provedores de armazenamento ofereçam armazenamento persistente para o Kubernetes.
#
# Como esse driver CSI deve se comportar no cluster?
#
# Isso NÃO faz:

🚫 create records
🚫 create volumes
🚫 provision storage

✅ It only configures how Kubernetes interacts with the CSI driver.

👉
👉 Para este laboratório, vamos usar máquinas virtuais
👉

scp root@10.100.100.11:/root/.kube/config ~/.kube/config

k describe node master01 | grep Taint
k taint nodes master01 node-role.kubernetes.io/control-plane-
k get node master01 -o jsonpath='{.spec.taints}'

nodes=("master01" "worker01" )

for i in ${nodes[@]}; do ssh root@$i "apt update && apt install -y nfs-common cryptsetup open-iscsi"; done

helm repo add longhorn https://charts.longhorn.io
helm repo list
helm search repo longhorn/longhorn --versions

helm install longhorn longhorn/longhorn \
    --namespace longhorn-system \
    --create-namespace \
    --version 1.12.0

# Listar StorageClasses
kubectl get sc

# Verifique se o armazenamento Longhorn está habilitado nos nós
kubectl -n longhorn-system get nodes.longhorn.io

kubectl -n longhorn-system get settings.longhorn.io default-replica-count -o yaml

kubectl -n longhorn-system get pods -o wide

kubectl -n longhorn-system get events --sort-by=.lastTimestamp


# O que está sendo instalado?

✅ CSI controller
✅ CSI node plugin (DaemonSet)
✅ CSIDriver object
✅ StorageClass

kubectl get csidriver
NAME                 ATTACHREQUIRED   PODINFOONMOUNT   STORAGECAPACITY   TOKENREQUESTS   REQUIRESREPUBLISH   MODES        AGE
driver.longhorn.io   true             true             false             <unset>         false               Persistent   104s

# AttachRequired
true → Kubernetes needs to attach/detach the volume
false → volume can be used directly (e.g. NFS, hostPath CSI, etc.)

# podInfoOnMount
✅ If true
- Kubernetes passes Pod information to the CSI driver on mount

✅ useful for:
- identity-based storage
- volume encryption
- topology decisions

# storageCapacity
✅ If true
- the driver reports available capacity
- the scheduler can better decide where to place Pods

# Estrutura YAML

apiVersion: storage.k8s.io/v1
kind: CSIDriver
metadata:
  name: longhorn.io
spec:
  attachRequired: true
  podInfoOnMount: true
  storageCapacity: true

# Como isso se relaciona com o CSI na prática

Pod
 ↓ requests
PVC
 ↓ references
StorageClass
 ↓ uses
CSI Driver
 ↓ provisions
PV
 ↓ bind
PVC
 ↓ mounted by
Pod

The StorageClass defines which CSI provisioner will be used.
The CSI Driver (controller + node plugins) creates the volume.
The Kubernetes CSIDriver object is just a metadata resource that describes driver capabilities.

kubectl get pods -A | grep csi
longhorn-system      csi-attacher-6f9c7bc587-ctblp                               1/1     Running   0              2m58s
longhorn-system      csi-attacher-6f9c7bc587-m9j6d                               1/1     Running   0              2m58s
longhorn-system      csi-attacher-6f9c7bc587-q5549                               1/1     Running   1 (78s ago)    2m58s
longhorn-system      csi-provisioner-845c5df44-6r8hf                             1/1     Running   0              2m58s
longhorn-system      csi-provisioner-845c5df44-l9zqc                             1/1     Running   0              2m58s
longhorn-system      csi-provisioner-845c5df44-pfm2j                             1/1     Running   1 (65s ago)    2m58s
longhorn-system      csi-resizer-6d4df5746-5pjgp                                 1/1     Running   0              2m58s
longhorn-system      csi-resizer-6d4df5746-77pkb                                 1/1     Running   0              2m58s
longhorn-system      csi-resizer-6d4df5746-pbv6n                                 1/1     Running   0              2m58s
longhorn-system      csi-snapshotter-55666d7b5-fnpv8                             1/1     Running   0              2m58s
longhorn-system      csi-snapshotter-55666d7b5-j7p2x                             1/1     Running   0              2m58s
longhorn-system      csi-snapshotter-55666d7b5-r29nz                             1/1     Running   0              2m58s
longhorn-system      longhorn-csi-plugin-zhc8l                                   3/3     Running   0              2m58s
longhorn-system      longhorn-csi-plugin-zx7bp                                   3/3     Running   0              2m58s


cat <<EOF | kubectl apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: nginx-data
  labels:
    app: nginx-data
spec:
  storageClassName: longhorn
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-paulo
  labels:
    app: nginx-paulo
spec:
  selector:
    matchLabels:
      app: nginx-paulo
  replicas: 1
  template:
    metadata:
      labels:
        app: nginx-paulo
    spec:
      containers:
        - name: nginx-paulo
          image: nginx
          imagePullPolicy: IfNotPresent
          ports:
          - containerPort: 80
            name: http
          volumeMounts:
          - name: data
            mountPath: /data
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: nginx-data
EOF

k get all


# Listar PVC
k get pvc
NAME         STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
nginx-data   Bound    pvc-cf95ce02-4219-4c0b-b0ed-771a91c80e91   1Gi        RWO            longhorn       <unset>                 14m

# Qual driver CSI provisionou o PVC
k get pv pvc-cf95ce02-4219-4c0b-b0ed-771a91c80e91 -o yaml

csi:
  driver: driver.longhorn.io
  fsType: ext4

# Verificar conexões de volume
k get volumeattachments

# Obter detalhes
k describe volumeattachment csi-0ce87283acb0da652c480808f0295cf5d6f68052add6fb188d532164e41824b0

# Interface do usuário da Web
k port-forward -n longhorn-system svc/longhorn-frontend 8000:80

export POD=$(k get pod -n nginx-paulo -o custom-columns=":metadata.name" | tail -n 1)
watch -n 1 "k get pod ${POD} -n nginx-paulo"
k exec -it -n nginx-paulo ${POD} -- bash -c "for i in {0..100}; do touch /data/\$i.txt; done"
k exec -it -n nginx-paulo ${POD} -- bash -c "ls /data"

# PVC em Pending

# Causas:

Wrong StorageClass
CSI driver not installed
CSIDriver not registered
provisioner not responding

# Pod ContainerCreating

# Causas:

attach failing (attachRequired)
volume not mounted
node plugin crashing

# O Volume não é montado
# Para solucionar problemas:

kubectl describe pod
kubectl logs csi-nodeplugin


| Object       | Function                               |
| ------------ | -------------------------------------- |
| CSIDriver    | driver behavior                        |
| CSI Driver   | the actual software (controller/node)  |
| StorageClass | defines storage type                   |
| PV/PVC       | storage usage                          |


kubectl describe pvc
kubectl get events

```

[Menu](#-menu)

# 🚀 Criar objeto – Armazenamento / Exclusão de política vs. Política de Retain

```bash
https://kubernetes.io/docs/concepts/storage/persistent-volumes/#reclaim-policy

# Delete => padrão para volumes provisionados dinamicamente (assim que o PVC for excluído, os dados serão excluídos)
# Retain => o PVC é excluído, mas os dados são mantidos
#
# A política é definida na StorageClass (reclaimPolicy) ou no PV (persistentVolumeReclaimPolicy)

reclaimPolicy: Retain

...
...
...
    spec:
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: volume-persistente

# Isso significa que os Deployments que utilizam este PVC (volume-persistente) não terão seus dados excluídos
#
Deployment
    │
    └── Pod
          │
          └── PVC ──> PV ──> Longhorn Volume

# Quando você executa...
k delete deployment minha-app

Deployment  ❌
Pod         ❌
PVC         ✅
PV          ✅
Volume      ✅

# O PVC persiste porque o Deployment não é proprietário do PVC.
#
# Em que contexto (reclaimPolicy: Exclusão) entra em ação?
#
# A política (Exclusão) é aplicada quando o PVC é excluído.
#
# Ex.:
k delete pvc minha-pvc

PVC             ❌
PV              ❌
Longhorn Volume ❌


# A exclusão da implantação (Deployment) não exclui automaticamente o PVC, mesmo
# que o PVC utilize o Longhorn e a StorageClass tenha (reclaimPolicy: Delete).

# Usando a política de Retain
#
# Se eu excluir o Deployment + PVC, meus dados permanecerão intactos, pois a
# política de recuperação Retain garante isso.

# O PV continuará lá, mas com o status (Liberado)
# Observações:
# ******************************************************************
# Uma vez nesse estado (Liberado), ele pode ser vinculado novamente (após a remoção de seu claimRef).
# ******************************************************************

# Isso é abordado nos tópicos a seguir.
# Observações:

k get pv

# Para reutilizar este PV, ajuste o manifesto do PVC para "especificar o PV" (volumeName) e deixe o campo storageClassName em branco.
#
# Ex.: pv-55be07b6-f39c-41e5-90bc-59885eecdc2d

kind: PersistentVolumeClaim
metadata:
  name: prgs-worker-claim
spec:
  accessModes:
    - ReadWriteOnce
  volumeMode: Filesystem
  resources:
    requests:
      storage: 10Mi
  storageClassName: ""
  volumeName: pv-55be07b6-f39c-41e5-90bc-59885eecdc2d
```

[Menu](#-menu)

# 🚀 Criar objeto - Armazenamento / Política de retenção usando PV e PVC manualmente

```bash

#================================== Política Retain do PVC ===============================
#
# Nada impede que você tenha várias StorageClasses em seu cluster. No exemplo abaixo, um PV e um PVC são criados
# manualmente, e o PVC faz referência a um storageClassName arbitrário

# Crie o diretório
docker exec prgs-control-plane bash -c "mkdir -p /data"
docker exec prgs-control-plane bash -c "ls /data"

# Para este laboratório, primeiro crie o PV
# Como esse PV possui uma regra de afinidade de nó,
# Os Pods que utilizam esse volume só podem ser executados neste nó (prgs-control-plane)

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolume
metadata:
  name: prgs-control-plane-pv
spec:
  capacity:
    storage: 10Mi
  volumeMode: Filesystem
  accessModes:
    - ReadWriteMany
  persistentVolumeReclaimPolicy: Retain
  storageClassName: prgs-control-plane-sc
  local:
    path: /data
  nodeAffinity:
    required:
      nodeSelectorTerms:
      - matchExpressions:
        - key: kubernetes.io/hostname
          operator: In
          values:
          - prgs-control-plane
EOF

k get pv
NAME                    CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM   STORAGECLASS            VOLUMEATTRIBUTESCLASS   REASON   AGE
prgs-control-plane-pv   10Mi       RWO            Retain           Available           prgs-control-plane-sc   <unset>                          3s

# Criar PVC

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-control-plane-pvc
spec:
  storageClassName: prgs-control-plane-sc
  accessModes:
  - ReadWriteMany
  resources:
    requests:
      storage: 10Mi
EOF

# Verificar

k get pvc
NAME                     STATUS   VOLUME                  CAPACITY   ACCESS MODES   STORAGECLASS            VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Bound    prgs-control-plane-pv   10Mi       RWX            prgs-control-plane-sc   <unset>                 4s

# Embora o PVC faça referência a uma StorageClass chamada "prgs-control-plane-sc", essa StorageClass não existe no cluster.

k get sc
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  17m

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: kubernetes.io/hostname
                operator: In
                values:
                - prgs-control-plane
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: prgs-control-plane-pvc
EOF

pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c 'for i in {1..10}; do touch "/data/${HOSTNAME}-$i.txt"; done'
done <<< "$pods"


# Ler os dados gravados
while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------

# Ler no nó
docker exec prgs-control-plane bash -c "ls /data"
nginx-7b98f58f85-4trx6-1.txt
nginx-7b98f58f85-764fk-10.txt
...
...
nginx-7b98f58f85-764fk-1.txt
nginx-7b98f58f85-764fk-10.txt
...
...
nginx-7b98f58f85-jr46k-1.txt
nginx-7b98f58f85-jr46k-10.txt

# E se eu apagar tudo?
#
k delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace

# Excluir PVC
k delete pvc prgs-control-plane-pvc
persistentvolumeclaim "prgs-control-plane-pvc" deleted from default namespace

# Excluir o PV
k delete pv prgs-control-plane-pv
persistentvolume "prgs-control-plane-pv" deleted

# Ler no nó
# Os dados estão lá
#
docker exec prgs-control-plane bash -c "ls /data"
nginx-7b98f58f85-4trx6-1.txt
nginx-7b98f58f85-764fk-10.txt
...
...
nginx-7b98f58f85-764fk-1.txt
nginx-7b98f58f85-764fk-10.txt
...
...
nginx-7b98f58f85-jr46k-1.txt
nginx-7b98f58f85-jr46k-10.txt

# O que acontece se eu aplicar tudo novamente (PV/PVC/implantação [Deployment])?
k get pods
NAME                     READY   STATUS    RESTARTS   AGE
nginx-6767449f59-h58tb   1/1     Running   0          63s
nginx-6767449f59-pg2sl   1/1     Running   0          63s
nginx-6767449f59-vdxbp   1/1     Running   0          63s

# Ler pelos Pods
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

# Os Pods podem montar e ler os dados normalmente.
# Isso ocorre porque os dados ainda estão no nó e o PV foi criado com (persistentVolumeReclaimPolicy: Retain)

nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
```

[Menu](#-menu)

# 🚀 Criar objeto - Armazenamento / Política de retenção usando StorageClass

```bash

#=========================== Política Retain da StorageClass =============================
#
# A ideia aqui é aplicar a mesma política de Retain usada no PV, mas no nível da StorageClass
#
# O PV é criado herdando o que foi definido na StorageClass
#
# Aqui, a política é definida na definição da StorageClass
#
# Vamos criar uma StorageClass personalizada.

k neat <<< $(k get sc standard -o yaml) | sed 's/true/false/;s/standard/volume-persistente/;s/Delete/Retain/'

apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  annotations:
    storageclass.kubernetes.io/is-default-class: "false"
  name: volume-persistente
provisioner: rancher.io/local-path
reclaimPolicy: Retain
volumeBindingMode: WaitForFirstConsumer

k neat <<< $(k get sc standard -o yaml) | sed 's/true/false/;s/standard/volume-persistente/;s/Delete/Retain/' | k apply -f -

# Listar StorageClass
k get sc
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  4h25m
volume-persistente   rancher.io/local-path   Retain          WaitForFirstConsumer   false                  3s

# Criar o PVC
#
# Observação: aqui, o modo de acesso é...

accessModes:
  - ReadWriteOnce

✅ With this access mode (ReadWriteOnce), all Pods scheduled on this node can read/write.
✅ The volume can be mounted read-write by ONE NODE at a time
✅ The filesystem is shared within the same node, not cluster-wide.
✅ A ReadWriteOnce PV has its disk attached to only one node.
✅ Multiple Pods can use the same volume if they are on the same node.

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-control-plane-pvc
spec:
  storageClassName: volume-persistente
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Mi
EOF

# Verificar
# NOTA: permanece como Pending até que um Pod utilize este PVC (volumeBindingMode: WaitForFirstConsumer)

k get pvc
NAME                     STATUS    VOLUME   CAPACITY   ACCESS MODES   STORAGECLASS         VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Pending                                      volume-persistente   <unset>                 2s

# Criar o Deployment
cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: prgs-control-plane-pvc
EOF

# Como fica o ponto de montagem no nó?
#
docker exec prgs-control-plane bash -c "ls /var/local-path-provisioner"
pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc

k get pvc
NAME                     STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS         VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Bound    pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   10Mi       RWO            volume-persistente   <unset>                 9m8s

NAME                     READY   STATUS    RESTARTS   AGE
nginx-6767449f59-6duhg   1/1     Running   0          2s
nginx-6767449f59-7dujg   1/1     Running   0          2s
nginx-6767449f59-u7d6y   1/1     Running   0          2s

# Grave alguns dados
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c 'for i in {1..10}; do touch "/data/${HOSTNAME}-$i.txt"; done'
done <<< "$pods"

# Listar diretamente no nó
docker exec prgs-control-plane bash -c "ls /var/local-path-provisioner/pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc"
nginx-7b98f58f85-5lt9h-1.txt
nginx-7b98f58f85-5lt9h-10.txt
nginx-7b98f58f85-5lt9h-2.txt
nginx-7b98f58f85-5lt9h-3.txt
nginx-7b98f58f85-5lt9h-4.txt
nginx-7b98f58f85-5lt9h-5.txt
nginx-7b98f58f85-5lt9h-6.txt
nginx-7b98f58f85-5lt9h-7.txt
nginx-7b98f58f85-5lt9h-8.txt
nginx-7b98f58f85-5lt9h-9.txt
nginx-7b98f58f85-jrzn6-1.txt
nginx-7b98f58f85-jrzn6-10.txt
nginx-7b98f58f85-jrzn6-2.txt
nginx-7b98f58f85-jrzn6-3.txt
nginx-7b98f58f85-jrzn6-4.txt
nginx-7b98f58f85-jrzn6-5.txt
nginx-7b98f58f85-jrzn6-6.txt
nginx-7b98f58f85-jrzn6-7.txt
nginx-7b98f58f85-jrzn6-8.txt
nginx-7b98f58f85-jrzn6-9.txt
nginx-7b98f58f85-ph4cz-1.txt
nginx-7b98f58f85-ph4cz-10.txt
nginx-7b98f58f85-ph4cz-2.txt
nginx-7b98f58f85-ph4cz-3.txt
nginx-7b98f58f85-ph4cz-4.txt
nginx-7b98f58f85-ph4cz-5.txt
nginx-7b98f58f85-ph4cz-6.txt
nginx-7b98f58f85-ph4cz-7.txt
nginx-7b98f58f85-ph4cz-8.txt
nginx-7b98f58f85-ph4cz-9.txt
```

[Menu](#-menu)

# 🚀 Criar objeto - Armazenamento / Recuperar PVC / Anexar PVC a um PV existente

```bash

# E se eu apagar tudo?
#
k delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace
#
k delete pvc prgs-control-plane-pvc
persistentvolumeclaim "prgs-control-plane-pvc" deleted from default namespace

# Listar diretamente no nó
# Os dados ainda estão lá, devido à política de Retain
#
docker exec prgs-control-plane bash -c "ls /var/local-path-provisioner/pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc"
nginx-7b98f58f85-5lt9h-1.txt
nginx-7b98f58f85-5lt9h-10.txt
...
...
nginx-7b98f58f85-jrzn6-1.txt
nginx-7b98f58f85-jrzn6-10.txt
...
...
nginx-7b98f58f85-ph4cz-1.txt
nginx-7b98f58f85-ph4cz-10.txt
...
...

# Não tenho mais um PVC, mas os dados estão fisicamente armazenados neste nó sob este NOME
# (pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc).
# Como faço para montá-lo novamente?
#
# NOTA:
# NOTA: ISSO SÓ É POSSÍVEL PORQUE O PV É MANTIDO QUANDO O PVC É EXCLUÍDO
# NOTA:

k get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                            STORAGECLASS         VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   10Mi       RWO            Retain           Released   default/prgs-control-plane-pvc   volume-persistente   <unset>                          9m45s

# Recriar o PVC apontando para o PV existente
#
# Observação:
# O nome do PV é definido no PVC (volumeName)

cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-control-plane-pvc
spec:
  storageClassName: "volume-persistente"
  volumeName: pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Mi
EOF

# Listar PVC
k get pvc
NAME                     STATUS    VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS         VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Pending   pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   0                         volume-persistente   <unset>                 9s

# Observações:
# Se o PV estiver em um nó específico, é melhor adicionar uma regra de afinidade de nó ao Deployment.

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: kubernetes.io/hostname
                operator: In
                values:
                - prgs-control-plane
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: prgs-control-plane-pvc
EOF

# Observações:
# Listando os Pods...
# Nada foi iniciado!!!
#
NAME                     READY   STATUS    RESTARTS   AGE
nginx-6767449f59-2jhlp   0/1     Pending   0          2s
nginx-6767449f59-8blp8   0/1     Pending   0          2s
nginx-6767449f59-hrxn8   0/1     Pending   0          2s

# Isso ocorre porque o PV ainda está vinculado ao PVC antigo, que foi excluído
# O status (Liberado) indica exatamente isso.
#
k get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                            STORAGECLASS         VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   10Mi       RWO            Retain           Released   default/prgs-control-plane-pvc   volume-persistente   <unset>                          25m

# ---------------------- Hard Core -------------------------
# Uma solução seria usar o provisionamento estático:
# defina storageClassName como "" e indique o PV usando o campo volumeName
#
# Outra alternativa é editar o PV e remover a referência à reivindicação antiga,
# por exemplo: remover a entrada
# (claimRef=>uid:0e436051-7441-42d5-83d9-3a8362ee0d34)
# ---------------------------------------------------------

# Aplique o patch...
kubectl patch pv pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd -p '{"spec":{"claimRef": null}}'

k delete deployments.apps nginx
k delete pvc prgs-control-plane-pvc

# Aplicar o PVC novamente
cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prgs-control-plane-pvc
spec:
  storageClassName: "volume-persistente"
  volumeName: pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Mi
EOF

pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"


# Os Pods podem montar e ler os dados normalmente, pois a política de recuperação do volume é Retain

nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
```

[Menu](#-menu)

# 🚀 Criar objeto - Armazenamento / Recriar PV e anexar PVC aos dados existentes

```bash

#================================= Política Retain do PV =================================
#
# Criei uma StorageClass com a política Retain, mas apaguei o PV
# E agora?
#
k delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace

k delete pvc prgs-control-plane-pvc
persistentvolumeclaim "prgs-control-plane-pvc" deleted from default namespace

k delete pv pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd
persistentvolume "pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd" deleted

# Meu volume está órfão
#
# No entanto, os dados ainda existem no nó
docker exec prgs-control-plane bash -c "ls /var/local-path-provisioner/pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc"
nginx-7b98f58f85-5lt9h-1.txt
nginx-7b98f58f85-5lt9h-10.txt
nginx-7b98f58f85-5lt9h-2.txt
nginx-7b98f58f85-5lt9h-3.txt
nginx-7b98f58f85-5lt9h-4.txt
nginx-7b98f58f85-5lt9h-5.txt
nginx-7b98f58f85-5lt9h-6.txt
nginx-7b98f58f85-5lt9h-7.txt
nginx-7b98f58f85-5lt9h-8.txt
nginx-7b98f58f85-5lt9h-9.txt
nginx-7b98f58f85-jrzn6-1.txt
nginx-7b98f58f85-jrzn6-10.txt
nginx-7b98f58f85-jrzn6-2.txt
nginx-7b98f58f85-jrzn6-3.txt
nginx-7b98f58f85-jrzn6-4.txt
nginx-7b98f58f85-jrzn6-5.txt
nginx-7b98f58f85-jrzn6-6.txt
nginx-7b98f58f85-jrzn6-7.txt
nginx-7b98f58f85-jrzn6-8.txt
nginx-7b98f58f85-jrzn6-9.txt
nginx-7b98f58f85-ph4cz-1.txt
nginx-7b98f58f85-ph4cz-10.txt
nginx-7b98f58f85-ph4cz-2.txt
nginx-7b98f58f85-ph4cz-3.txt
nginx-7b98f58f85-ph4cz-4.txt
nginx-7b98f58f85-ph4cz-5.txt
nginx-7b98f58f85-ph4cz-6.txt
nginx-7b98f58f85-ph4cz-7.txt
nginx-7b98f58f85-ph4cz-8.txt
nginx-7b98f58f85-ph4cz-9.txt

# A recuperação de um volume órfão é um processo manual.
#
# Criar o PV
#
cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-recuperado
spec:
  capacity:
    storage: 10Mi
  accessModes:
    - ReadWriteOnce
  persistentVolumeReclaimPolicy: Retain
  storageClassName: ""
  local:
    path: /var/local-path-provisioner/pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc
  nodeAffinity:
    required:
      nodeSelectorTerms:
      - matchExpressions:
        - key: kubernetes.io/hostname
          operator: In
          values:
          - prgs-control-plane
EOF

# Criar o PVC
#
cat <<EOF | k apply -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-recuperado
spec:
  volumeName: pv-recuperado
  storageClassName: ""
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Mi
EOF

# Listar o PVC
k get pvc
NAME             STATUS    VOLUME          CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
pvc-recuperado   Pending   pv-recuperado   0                                        <unset>                 3s

# Criar o aplicativo
cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: kubernetes.io/hostname
                operator: In
                values:
                - prgs-control-plane
      containers:
        - image: nginx
          name: nginx
          volumeMounts:
          - name: data
            mountPath: "/data"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: pvc-recuperado
EOF

k get pvc
NAME             STATUS   VOLUME          CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
pvc-recuperado   Bound    pv-recuperado   10Mi       RWO                           <unset>                 81s

# Listar o conteúdo
#
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

# Os Pods podem montar e ler os dados normalmente, pois a política de recuperação do volume é Retain

nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------
nginx-7b98f58f85-4trx6-1.txt
...
...
nginx-7b98f58f85-4trx6-10.txt
-------------------

```

[Menu](#-menu)

# 🚀 Criar objeto - HPA / VPA

```bash
#
# Geralmente, o HPA tem como meta 80% de utilização da CPU, mas é possível configurar métricas personalizadas, como uso de memória ou métricas específicas de aplicativos, por meio do Kubernetes Metrics Server.
#
# O HPA depende do Servidor de Métricas do Kubernetes, que agrega métricas (por exemplo, CPU, memória) coletadas pelo kubelet a cada 15 segundos e as expõe aproximadamente a cada minuto.
#
# O HPA consulta as métricas a cada 15 segundos para determinar se é necessário dimensionar a infraestrutura. Ele aumenta a capacidade imediatamente quando são necessários pods adicionais, mas adia a redução da capacidade por 300 segundos (5 minutos) para evitar reduções prematuras durante flutuações na carga de trabalho.
#
# Embora a CPU seja a métrica padrão, o HPA também pode dimensionar cargas de trabalho com base em outras métricas, como o uso de memória ou métricas personalizadas de aplicativos, consultadas por meio de APIs REST.

# Autoscaler de cluster (CA)
The Cluster Autoscaler (CA) adjusts the number of nodes in a Kubernetes cluster based on pod scheduling demands and resource utilization, complementing HPA and VPA.

• Aumentando a escala
# Se um Pod não puder ser agendado devido à insuficiência de recursos, o CA solicita nós adicionais ao provedor de nuvem. As decisões de escalonamento vertical são avaliadas a cada 10 segundos.

• Reduzindo a escala
# Os Nodes que permanecem subutilizados por 10 minutos ou mais são removidos para reduzir custos. As verificações de redução de escala ocorrem a cada 10 minutos, com novas verificações caso ocorram falhas.

• Provisionamento de Nodes
# O tempo necessário para provisionar novos nós depende do provedor de nuvem (por exemplo, AWS, GCP, Azure).

#
# O HPA dimensiona as réplicas dos pods, enquanto o CA garante que haja nós suficientes disponíveis para acomodá-las. Essa combinação é eficaz para ambientes dinâmicos e nativos da nuvem.
# Combinar HPA e VPA na mesma carga de trabalho pode causar conflitos, pois suas ações de dimensionamento podem interferir entre si.
# O VPA e o CA não entram em conflito diretamente, já que o CA opera no nível do nó. No entanto, monitore os ajustes de recursos do VPA para evitar que o CA acione um dimensionamento excessivo dos nós.
#
#
# Escalonamento vertical x escalonamento horizontal (componentes que monitoram recursos)
#
#================================ Horizontal (HPA) =================================
#
# Deployment => ReplicaSet => Pod
#
# Anexamos um novo objeto chamado HPA ao Deployment. Ele monitora algumas métricas (CPU / RAM), mas também é
# possível utilizar métricas externas. Assim que a métrica ultrapassar o limite definido, o HPA dimensiona os
# Pods.
#

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/

https://kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/

# O kube-controller-manager possui opções de inicialização (consulte o link acima) que
# definem o comportamento do HPA, por exemplo: --horizontal-pod-autoscaler-xxxx
#
# Em ambientes gerenciados, você raramente precisará ajustá-los, já que não tem controle sobre o control plane (plano de controle).
#
# Como o HPA coleta métricas?

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#support-for-resource-metrics

✅ Resource metrics (CPU / memory)
✅ Custom metrics API (e.g. metrics collected from Prometheus)
✅ External metrics (e.g. requests, SQS queue, etc.)

# NOTA:
# O metrics-server deve estar implantado no cluster
#
# Métricas de recursos (CPU / memória) - metrics-server
metrics.k8s.io API

# Métricas personalizadas / externas
custom.metrics.k8s.io API.
external.metrics.k8s.io API.

# Recursos consumidos pelo Node
k top nodes
NAME                 CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
prgs-control-plane   532m         4%       1570Mi          10%

# Recursos consumidos pelos Pods
k top pods -A
NAMESPACE            NAME                                                        CPU(cores)   MEMORY(bytes)
argocd               argo-cd-argocd-application-controller-0                     1m           28Mi
argocd               argo-cd-argocd-applicationset-controller-65f795bdf4-m4gdv   1m           28Mi
argocd               argo-cd-argocd-dex-server-76c9c5f56b-6lhdd                  1m           82Mi
argocd               argo-cd-argocd-notifications-controller-7d746d6f96-5vt4k    1m           22Mi
argocd               argo-cd-argocd-redis-9c859c655-qlm2v                        14m          5Mi
argocd               argo-cd-argocd-repo-server-6d9f79976f-9rcg7                 2m           24Mi
argocd               argo-cd-argocd-server-66b994c4fd-zrc8q                      1m           32Mi
argocd               gateway-nginx-8445d7855-9w4cw                               48m          42Mi
kube-system          coredns-66bc5c9577-25kt8                                    4m           15Mi
kube-system          coredns-66bc5c9577-5t6ts                                    4m           15Mi
kube-system          etcd-prgs-control-plane                                     59m          79Mi
kube-system          kindnet-hxn6z                                               2m           11Mi
kube-system          kube-apiserver-prgs-control-plane                           160m         542Mi
kube-system          kube-controller-manager-prgs-control-plane                  30m          77Mi
kube-system          kube-proxy-4l5fz                                            5m           15Mi
kube-system          kube-scheduler-prgs-control-plane                           18m          23Mi
kube-system          metrics-server-fcf6b4bd6-8wnrl                              7m           19Mi
local-path-storage   local-path-provisioner-7b8c8ddbd6-jq7td                     1m           7Mi
metallb-system       metallb-controller-765c495b75-2wsxx                         4m           32Mi
metallb-system       metallb-speaker-cjct8                                       10m          51Mi
nginx-gateway        ngf-nginx-gateway-fabric-c98866d6f-h4fpw                    20m          36Mi

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx
        name: nginx
        resources:
          requests:
            cpu: 10m
          limits:
            cpu: 15m
---
apiVersion: v1
kind: Service
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  ports:
  - name: nginx-service
    port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: nginx
  type: ClusterIP
EOF


# ==========================================================================
# Observação:
#
# As solicitações são sempre utilizadas quando um Pod é alocado em um nó.
# Elas são levadas em consideração na escolha do nó para o Pod.
# O kube-scheduler decide em qual worker o Pod será executado, avaliando esses recursos.
# ==========================================================================
# Observação:
#
# O segredo é declarar os recursos na configuração de Deployment
# A utilização do HPA é calculada com base nas (solicitações).
# Os limites definem o máximo de CPU / RAM que um Pod pode usar (limite rígido)
# O HPA não leva em conta os limites ao tomar decisões de dimensionamento.
# O scheduler também aloca novos Pods com base nas solicitações.

k explain horizontalpodautoscalers.spec
k explain horizontalpodautoscalers.spec.metrics.resource.target
k explain horizontalpodautoscalers.spec | grep required
maxReplicas	<integer> -required-
scaleTargetRef	<CrossVersionObjectReference> -required-

# Um recurso com namespace
k api-resources | grep hpa
horizontalpodautoscalers            hpa                               autoscaling/v2                    true         HorizontalPodAutoscaler

k neat <<< $(k autoscale deployment nginx --cpu=50 --min=1 --max=5 --dry-run=client -o yaml)

# HPA (com base em milicores de CPU)
# Quando as cargas de trabalho variam muito
# Quando você precisar de valores absolutos de CPU

cat <<EOF | k apply -f -
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: nginx
spec:
  maxReplicas: 5
  minReplicas: 1
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: nginx
  metrics:
  - resource:
      name: cpu
      target:
        averageValue: 10m
        type: AverageValue
    type: Resource
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 30
      policies:
      - type: Percent
        value: 100
        periodSeconds: 15
EOF

# Saída do HPA ao usar regras baseadas em millicore
k get hpa
NAME    REFERENCE          TARGETS      MINPODS   MAXPODS   REPLICAS   AGE
nginx   Deployment/nginx   cpu: 0/10m   1         5         1          51m


# HPA (com base na % de utilização da CPU)
#
# Quando requests.cpu estiver bem definido
# Para a grande maioria das cargas de trabalho (APIs, web, microsserviços)

cat <<EOF | k apply -f -
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: nginx
spec:
  maxReplicas: 5
  minReplicas: 1
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: nginx
  metrics:
  - resource:
      name: cpu
      target:
        averageUtilization: 50
        type: Utilization
    type: Resource
EOF

k get hpa
NAME    REFERENCE          TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
nginx   Deployment/nginx   cpu: 0%/50%   1         5         1          16s

k describe hpa nginx

# Validar o processo
# Observar o HPA
k get hpa -w
nginx   Deployment/nginx   cpu: 0%/50%     1         5         1          114s

nginx   Deployment/nginx   cpu: 20%/50%    1         5         1          5m1s
nginx   Deployment/nginx   cpu: 200%/50%   1         5         1          5m31s
nginx   Deployment/nginx   cpu: 200%/50%   1         5         4          5m46s
nginx   Deployment/nginx   cpu: 110%/50%   1         5         4          6m1s

# Gerar carga de estresse no nginx
k run --image alpine --rm -it teste-curl sh
apk add curl
while true; do curl -I nginx; done

# Observe a criação dos Pods.
k get pods
nginx-7577f95fd6-2zqjb   0/1     ContainerCreating   0          5s
nginx-7577f95fd6-hdmbf   0/1     ContainerCreating   0          5s
nginx-7577f95fd6-sl8fh   1/1     Running             0          30m
nginx-7577f95fd6-vhn74   0/1     ContainerCreating   0          5s

# Após o término da carga de teste, as réplicas voltam ao mínimo.
# Mesmo com baixa utilização da CPU, o HPA “mantém” os Pods por alguns minutos antes de removê-los

k get pods
NAME                     READY   STATUS        RESTARTS   AGE
nginx-7577f95fd6-2zqjb   1/1     Terminating   0          6m32s
nginx-7577f95fd6-8kx5t   1/1     Terminating   0          5m47s
nginx-7577f95fd6-hdmbf   1/1     Terminating   0          6m32s
nginx-7577f95fd6-sl8fh   1/1     Running       0          36m
nginx-7577f95fd6-vhn74   1/1     Terminating   0          6m32s
teste-curl               1/1     Running       0          7m50s

# Como acelerar o processo de redução de escala:
# adicione o bloco abaixo ao manifesto...

  behavior:
    scaleDown:
      stabilizationWindowSeconds: 30
      policies:
      - type: Percent
        value: 100
        periodSeconds: 15

# Ex.:
cat <<EOF | k apply -f -
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: nginx
spec:
  maxReplicas: 5
  minReplicas: 1
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: nginx
  metrics:
  - resource:
      name: cpu
      target:
        averageUtilization: 50
        type: Utilization
    type: Resource
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 30
      policies:
      - type: Percent
        value: 100
        periodSeconds: 15
EOF

# Outro laboratório

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hpa-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: hpa-app
  template:
    metadata:
      labels:
        app: hpa-app
    spec:
      containers:
      - name: web
        image: registry.k8s.io/hpa-example
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 5m
          limits:
            cpu: 10m
---
apiVersion: v1
kind: Service
metadata:
  name: hpa-app
spec:
  type: ClusterIP
  selector:
    app: hpa-app
  ports:
  - port: 80
    targetPort: 80
EOF


k get deploy,rs,pods,svc -o wide
k autoscale deployment hpa-app \
  --cpu=50% --min=2 --max=10 \
  --dry-run=client -o yaml > hpa.yaml

k apply -f hpa.yaml
k get hpa

k get svc
NAMESPACE     NAME             TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)                  AGE
default       hpa-app          ClusterIP   10.104.151.90   <none>        80/TCP                   4m1s
default       kubernetes       ClusterIP   10.96.0.1       <none>        443/TCP                  53d
kube-system   cilium-envoy     ClusterIP   None            <none>        9964/TCP                 53d
kube-system   hubble-peer      ClusterIP   10.105.238.72   <none>        443/TCP                  53d
kube-system   kube-dns         ClusterIP   10.96.0.10      <none>        53/UDP,53/TCP,9153/TCP   53d
kube-system   metrics-server   ClusterIP   10.108.128.61   <none>        443/TCP                  53d

sudo apt update && sudo apt install -y siege
New configuration template added to /home/student/.siege
Run siege -C to view the current settings in that file

# Executar o teste de carga
siege -q -c 5 -t 2m http://10.104.151.90
{       "transactions":                           51,
        "availability":                       100.00,
        "elapsed_time":                       119.16,
        "data_transferred":                     0.00,
        "response_time":                       11.06,
        "transaction_rate":                     0.43,
        "throughput":                           0.00,
        "concurrency":                          4.73,
        "successful_transactions":                51,
        "failed_transactions":                     0,
        "longest_transaction":                 26.41,
        "shortest_transaction":                 6.42
}

k get hpa
NAME      REFERENCE            TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
hpa-app   Deployment/hpa-app   cpu: 125%/50%   2         10        6          4m49s

watch k get pods -o wide
NAME                       READY   STATUS    RESTARTS   AGE   NODE
hpa-app-6d7d9c7c9c-hbw9t   1/1     Running   0          6m    worker
hpa-app-6d7d9c7c9c-8qj9d   1/1     Running   0          2m    cp
hpa-app-6d7d9c7c9c-7k2h4   1/1     Running   0          1m    worker
...


#***************************** Como o HPA calcula as réplicas *****************************
#

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#algorithm-details

# ceil => arredonda para cima (função Go)

# Fórmula usada para determinar quantas réplicas são necessárias para lidar com a carga.
# Calcula o número desejado de réplicas
#
# currentReplicas => número atual de réplicas no Deployment
# desiredMetricValue => a meta HPA (por exemplo, averageUtilization)
# currentMetricValue => uso atual, calculado em relação às solicitações (solicitações => CPU: 10m)
k get hpa
NAME        REFERENCE          TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
nginx    Deployment/nginx    cpu: 0%/50%       1         5         1        105m

# Ex.:
# Suponha que meu aplicativo solicite 10m (millicores / millicpu), mas, no momento, ele esteja ocioso e o Pod esteja usando 3m de CPU.
# Foram definidos 10m para este Pod; para o HPA, esse valor representa 100%.
# Este 10m é a solicitação, pois esse é o campo com o qual o HPA trabalha.
#
k top pods
NAME                     CPU(cores)   MEMORY(bytes)
nginx-7577f95fd6-sl8fh   0m           10Mi

# Imagine que você definiu isso no seu HPA
# De repente, seu Pod começa a usar 12m de CPU: 12m é maior que 10m, portanto, está acima de 100%
# O valor de 10m representa o total de CPU tolerado pelo HPA (100%)

- resource:
    name: cpu
    target:
      averageValue: 10m
      type: AverageValue
  type: Resource

# Pods em execução sem carga
k get hpa
NAME    REFERENCE          TARGETS      MINPODS   MAXPODS   REPLICAS   AGE
nginx   Deployment/nginx   cpu: 0/10m   1         5         1          73m

# Pods em execução sob carga
k get hpa
nginx   Deployment/nginx   cpu: 10m/10m   1         5         4          69m

# Regra dos três
10m -- 100%
32m -- x
10x = 3200
x = 320%

# Portanto, a solicitação definida no manifesto (10m) equivale a 100%
# Esse valor serve de base para o cálculo do HPA.
# Portanto, os Pods que utilizam 32m estão usando 320% da CPU solicitada (com uma meta de 60%, conforme abaixo):

desiredReplicas = ceil[currentReplicas * ( currentMetricValue / desiredMetricValue )]

desiredReplicas = ceil[1 * ( X / 60 )]

desiredReplicas = ceil[1 * ( 320 / 60 )]

desiredReplicas = ceil[1  * ( 5.3 )]

desiredReplicas = 6

# Na prática
watch kubectl top pod nginx-599d9c6bc5-twzk8
NAME                     CPU(cores)   MEMORY(bytes)
nginx-599d9c6bc5-twzk8   58m           3Mi

# Suponha que
# 58m => pela regra de três, isso dá cerca de 580%

desiredReplicas = ceil[1 * ( 580 / 60 )]

desiredReplicas = ceil[1 * ( 9.666 )]

desiredReplicas = 10

# Portanto, seriam necessárias 10 réplicas para atender a essa demanda.
# Embora o uso médio permaneça acima da meta, o HPA continua adicionando Pods (não nós).

k get hpa -w
NAME        REFERENCE          TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
nginx-hpa   Deployment/nginx   cpu: 0%/60%     1         50        1          92s
nginx-hpa   Deployment/nginx   cpu: 580%/60%   1         50        1          5m16s
nginx-hpa   Deployment/nginx   cpu: 23%/60%    1         50        10          11m
nginx-hpa   Deployment/nginx   cpu: 1%/60%     1         50        10          11m
nginx-hpa   Deployment/nginx   cpu: 0%/60%     1         50        10          12m

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#default-behavior

# A janela de estabilização define como o Kubernetes reduz a escala dos Pods (essa é a parte complicada)
# É utilizado para redução de escala.
#
# Padrão (300s / 5 minutos)

k explain hpa.spec
k explain hpa.spec.behavior
k explain hpa.spec.behavior.scaleDown
k explain hpa.spec.behavior.scaleDown.stabilizationWindowSeconds


#================================= Vertical (VPA) ===================================
#
# Deployment => ReplicaSet => Pod
# NOTA: por padrão, o atualizador do VPA apenas remove Pods de cargas de trabalho com pelo menos 2 réplicas
# Como isso funciona?
#
# Isso expulsa um dos Pods; quando o novo Pod é criado, o VPA o intercepta e ajusta suas solicitações/limites para
# o valor recomendado pelo VPA, e então o Pod é iniciado.
#
# Aplicativos monolíticos são um bom caso de uso para o VPA
# Assim como o HPA, o VPA trabalha com solicitações.
#
#
# O VPA não é implantado automaticamente

https://github.com/kubernetes/autoscaler

# NOTA: confira a tag estável mais recente
#
# O VPA atua em eventos
#
# O cluster-autoscaler é usado com provedores de nuvem para dimensionar nós
#
# Implantação manual
git clone https://github.com/kubernetes/autoscaler.git
git checkout vertical-pod-autoscaler-1.32.7
cd vertical-pod-autoscaler/
./hack/vpa-up.sh

# Implantar com o Helm
helm repo add fairwinds-stable https://charts.fairwinds.com/stable
helm repo update
helm install vertical-pod-autoscaler fairwinds-stable/vpa \
  --namespace vertical-pod-autoscaler \
  --create-namespace \
  --wait

# Verificar
k describe pods -n vertical-pod-autoscaler vertical-pod-autoscaler-vpa-admission-controller-7f4667b6fszspr

# Como funciona o VPA?
# Ele intercepta a criação de Pods e ajusta dinamicamente as solicitações/limites; observe que ele atua no nível do Pod.
# Para isso, ele utiliza um webhook mutável.

k get mutatingwebhookconfigurations
NAME                                         WEBHOOKS   AGE
vertical-pod-autoscaler-vpa-webhook-config   1          3m18s

# YAML
k get mutatingwebhookconfigurations vertical-pod-autoscaler-vpa-webhook-config -o yaml

# Solicitações que acionam este webhook de modificação:
# - Qualquer chamada de criação no recurso Pods. Sempre que um Pod é criado, ele passa por este webhook
# - Sempre que um VPA for criado ou atualizado
#
# Para que serve?
#
# Ele envia a solicitação ao seu Service (o webhook do VPA)

  service:
      name: vertical-pod-autoscaler-vpa-webhook
      namespace: vertical-pod-autoscaler
      port: 443

k get svc -n vertical-pod-autoscaler

# O que há por trás desse serviço?
k get endpointslices.discovery.k8s.io -n vertical-pod-autoscaler
NAME                                        ADDRESSTYPE   PORTS   ENDPOINTS     AGE
vertical-pod-autoscaler-vpa-webhook-r59kl   IPv4          8000    10.244.0.23   8m42s

# Qual é esse Pod? (10.244.0.23)
k get pods -A -o wide | grep 10.244.0.23
vertical-pod-autoscaler   vertical-pod-autoscaler-vpa-admission-controller-7f4667b6fszspr   1/1     Running   0          9m56s   10.244.0.23

# Observação:
#
✔️ Vertical Pod Autoscaler calculates new requests
✔️ It can recreate the Pod to apply these values
✔️ It uses the Target value, not the YAML manifest

# Quem define o valor final?
#
👉 O recomendador VPA
👉 Ele calcula:

Target:
  cpu: 350m
  memory: ~335Mi

# EvictedPod... para aplicar a recomendação de recursos
👉 Isso significa:

✔️ VPA calculated
✔️ VPA decided
✔️ VPA evicted the Pod
✔️ VPA applied new requests

💥 VPA DOES NOT react directly to OOM

❌ it doesn’t say “it went OOM → raise to 1GB”
✅ it says “average usage indicates you need ~335Mi”

#********************************* VPA na prática ***********************************
#
cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: stress
  name: stress
spec:
  replicas: 3
  selector:
    matchLabels:
      app: stress
  template:
    metadata:
      labels:
        app: stress
    spec:
      containers:
      - name: stress
        image: alpine
        command: [ "/bin/sh", "-c", "--" ]
        args: [ "while true; do echo Running...; sleep 30; done;" ]
        resources:
          requests:
            cpu: 200m
            memory: 200M
          limits:
            cpu: 200m
            memory: 200M
EOF

# Verifique os recursos
pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}' | grep '^stress-')

while read i;
do
  k get pods ${i} -o yaml | egrep 'cpu|memory'
  echo "---"
done <<< ${pod}

...
---
...
---
        cpu: 200m
        memory: 200M
        cpu: 200m
        memory: 200M
      cpu: 200m
      memory: 200M
        cpu: 200m
        memory: 200M
        cpu: 200m
        memory: 200M

# Acompanhar os eventos ao vivo
# Para este laboratório, ainda não há nada de novo.
# Observe que, após a criação dos Pods acima, não há novos eventos de criação.
k get events --sort-by=.lastTimestamp -w
...
...
...

# Verifique o uso do Pod
watch kubectl top pod -l app=stress
NAME                     CPU(cores)   MEMORY(bytes)
stress-59788cbb7-6f9xs   1m           0Mi
stress-59788cbb7-8lht5   0m           0Mi
stress-59788cbb7-jxc7v   0m           0Mi

# Aplicar o VPA
cat <<EOF | k apply -f -
apiVersion: "autoscaling.k8s.io/v1"
kind: VerticalPodAutoscaler
metadata:
  name: stress-vpa
spec:
  targetRef:
    apiVersion: "apps/v1"
    kind: Deployment
    name: stress
  updatePolicy:
    updateMode: "Recreate"
  resourcePolicy:
    containerPolicies:
      - containerName: "*"
        minAllowed:
          cpu: 200m
          memory: 200Mi
        maxAllowed:
          cpu: 600m
          memory: 600Mi
        controlledResources: ["cpu", "memory"]
EOF

k get vpa
NAME         MODE       CPU    MEM     PROVIDED   AGE
stress-vpa   Recreate   200m   200Mi   True       14s

# Após a aplicação do VPA, os Pods foram removidos e recriados.
# Como tenho 3 Pods, isso foi feito para cada um deles.
k get events --sort-by=.lastTimestamp -w

0s          Normal   Killing                   pod/stress-59788cbb7-8lht5            Stopping container stress
0s          Normal   EvictedByVPA              pod/stress-59788cbb7-8lht5            Pod was evicted by VPA Updater to apply resource recommendation.
0s          Normal   EvictedPod                verticalpodautoscaler/stress-vpa      VPA Updater evicted Pod stress-59788cbb7-8lht5 to apply resource recommendation.
0s          Normal   SuccessfulCreate          replicaset/stress-59788cbb7           Created pod: stress-59788cbb7-dl2xv
0s          Normal   Scheduled                 pod/stress-59788cbb7-dl2xv            Successfully assigned default/stress-59788cbb7-dl2xv to prgs-control-plane
0s          Normal   Pulling                   pod/stress-59788cbb7-dl2xv            Pulling image "alpine"
0s          Normal   Pulled                    pod/stress-59788cbb7-dl2xv            Successfully pulled image "alpine" in 1.241s (1.241s including waiting). Image size: 3875040 bytes.
0s          Normal   Created                   pod/stress-59788cbb7-dl2xv            Created container: stress
0s          Normal   Started                   pod/stress-59788cbb7-dl2xv            Started container stress
0s          Normal   Killing                   pod/stress-59788cbb7-jxc7v            Stopping container stress
0s          Normal   EvictedByVPA              pod/stress-59788cbb7-jxc7v            Pod was evicted by VPA Updater to apply resource recommendation.
0s          Normal   SuccessfulCreate          replicaset/stress-59788cbb7           Created pod: stress-59788cbb7-zdrzw
0s          Normal   Scheduled                 pod/stress-59788cbb7-zdrzw            Successfully assigned default/stress-59788cbb7-zdrzw to prgs-control-plane
0s          Normal   EvictedPod                verticalpodautoscaler/stress-vpa      VPA Updater evicted Pod stress-59788cbb7-jxc7v to apply resource recommendation.
0s          Normal   Pulling                   pod/stress-59788cbb7-zdrzw            Pulling image "alpine"
0s          Normal   Pulled                    pod/stress-59788cbb7-zdrzw            Successfully pulled image "alpine" in 1.185s (1.185s including waiting). Image size: 3875040 bytes.
0s          Normal   Created                   pod/stress-59788cbb7-zdrzw            Created container: stress
0s          Normal   Started                   pod/stress-59788cbb7-zdrzw            Started container stress
0s          Normal   EvictedByVPA              pod/stress-59788cbb7-6f9xs            Pod was evicted by VPA Updater to apply resource recommendation.
0s          Normal   Killing                   pod/stress-59788cbb7-6f9xs            Stopping container stress
0s          Normal   EvictedPod                verticalpodautoscaler/stress-vpa      VPA Updater evicted Pod stress-59788cbb7-6f9xs to apply resource recommendation.
0s          Normal   SuccessfulCreate          replicaset/stress-59788cbb7           Created pod: stress-59788cbb7-wptm6
0s          Normal   Scheduled                 pod/stress-59788cbb7-wptm6            Successfully assigned default/stress-59788cbb7-wptm6 to prgs-control-plane
0s          Normal   Pulling                   pod/stress-59788cbb7-wptm6            Pulling image "alpine"
0s          Normal   Pulled                    pod/stress-59788cbb7-wptm6            Successfully pulled image "alpine" in 1.232s (1.232s including waiting). Image size: 3875040 bytes.
0s          Normal   Created                   pod/stress-59788cbb7-wptm6            Created container: stress
0s          Normal   Started                   pod/stress-59788cbb7-wptm6            Started container stress


# Por que os Pods foram removidos e recriados?
# O campo "Recomendação" define as regras do jogo VPA
k describe vpa stress-vpa

Status:
  Conditions:
    Last Transition Time:  2026-05-11T09:06:33Z
    Status:                True
    Type:                  RecommendationProvided
  Recommendation:
    Container Recommendations:
      Container Name:  stress
      Lower Bound:
        Cpu:     200m
        Memory:  200Mi
      Target:
        Cpu:     200m
        Memory:  200Mi
      Uncapped Target:
        Cpu:     15m
        Memory:  100Mi
      Upper Bound:
        Cpu:     600m
        Memory:  600Mi
Events:
  Type    Reason      Age   From         Message
  ----    ------      ----  ----         -------
  Normal  EvictedPod  13m   vpa-updater  VPA Updater evicted Pod stress-59788cbb7-8lht5 to apply resource recommendation.
  Normal  EvictedPod  12m   vpa-updater  VPA Updater evicted Pod stress-59788cbb7-jxc7v to apply resource recommendation.
  Normal  EvictedPod  11m   vpa-updater  VPA Updater evicted Pod stress-59788cbb7-6f9xs to apply resource recommendation.


# Gerar carga de estresse
pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}' | grep '^stress-')
while read i;
do
  echo "Connect Pod: $i"
  echo "--------"
  k exec ${i} -- sh -c "apk add stress-ng"
done <<< ${pod}

count=0
while read i;
do
  echo "Connect Pod: $i"
  echo "--------"
  [[ $count == 0 ]] && k exec ${i} -- sh -c 'for _ in $(seq 1 10); do stress-ng --vm 1 --vm-bytes 200M --timeout 300; sleep 10; done'
  ((count++))
done <<< ${pod}


stress-59788cbb7-9c9sv   200m         66Mi
stress-59788cbb7-wptm6   1m           1Mi
stress-59788cbb7-zdrzw   1m           1Mi

# Observe que o VPA já alterou os recursos para o valor recomendado.
k get pods stress-59788cbb7-9c9sv -o yaml | grep memo
    vpaUpdates: 'Pod resources updated by stress-vpa: container 0: cpu request, memory
      request, cpu limit, memory limit'
        memory: "380258472"
        memory: "380258472"
      memory: "380258472"
        memory: "380258472"
        memory: "380258472"

#********************************* VPA Nginx K6 ************************************
#
https://grafana.com/docs/k6/latest/

#
# Gerar carga.
#
# Observar
watch -n 2 "kubectl get pod -l app=nginx -o wide"

k get events --sort-by=.lastTimestamp -w

# Executar o teste de estresse
cat > script.js <<EOF
import http from 'k6/http';
import { sleep, check } from 'k6';

export const options = {
  vus: 50,
  duration: '10m',
};

export default function () {
  const res = http.get('http://172.17.0.241', {
    headers: {
      Host: 'nginx.prgs-corp.xyz',
    },
  });

  check(res, {
    'status 200': (r) => r.status === 200,
  });

  sleep(1);
}
EOF

k6 run --insecure-skip-tls-verify script.js

# Executar o teste de estresse – outra maneira
k run --image alpine --rm -it teste-curl sh
apk add curl
while true; do curl -I nginx-service; done
```

[Menu](#-menu)

# 🚀 Criar objeto - CNI

```bash
# O CNI varia entre os clusters (AWS / Azure)
# O CNI é uma especificação que define como a rede deve se comportar em um cluster do Kubernetes.
# Isso leva a uma ampla variedade de implementações, já que cada provedor de nuvem tem suas próprias necessidades.

# Portanto, isso não é implementado pelo núcleo do Kubernetes, mas sim por quem fornece o plug-in de rede (por exemplo, o fornecedor que oferece o Kubernetes como serviço).

# Um Pod pode se comunicar com qualquer outro Pod, independentemente do nó em que esteja sendo executado, sem NAT.
# O agente CNI deve ser capaz de configurar a rede para cada Pod no nó.
# O plug-in CNI geralmente é executado como um DaemonSet em cada nó do cluster

k get pods -n kube-system -o wide | grep kindnet

kindnet-7npgk   1/1     Running   0          4h50m   172.17.0.2   prgs-control-plane  <none>           <none>

# Criar um Deployment e um Service
k create deployment --image=nginx nginx
k create service clusterip nginx --tcp=80:80

k get pods -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP            NODE                 NOMINATED NODE   READINESS GATES
nginx-66686b6766-xgt78   1/1     Running   0          71s   10.244.0.32   prgs-control-plane   <none>           <none>

# Listar as interfaces no host
docker exec prgs-control-plane bash -c "ip a | grep veth"

3: veth82067b25@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth82067b25
4: veth05d59c24@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth05d59c24
5: veth8dec968f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth8dec968f
6: veth448f4893@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth448f4893
7: vethc1917bac@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global vethc1917bac
9: veth6e5b38c2@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth6e5b38c2
13: vethcaab9ce8@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global vethcaab9ce8
14: vethadd1228f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global vethadd1228f
15: vetheecc2fbe@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global vetheecc2fbe
16: veth4b1eb62f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth4b1eb62f
17: veth7b54fa9c@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth7b54fa9c
18: vethc5cf1a50@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global vethc5cf1a50
19: veth7e71391f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth7e71391f
20: veth312bf78b@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth312bf78b
22: veth18ec8eaf@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth18ec8eaf
23: vethc4ab357f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global vethc4ab357f
24: veth297ec1ad@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth297ec1ad
33: veth8b8a115d@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet 10.244.0.1/32 scope global veth8b8a115d

# Por que tantas interfaces de rede são criadas no host? Elas não entram em conflito?
👉 Como cada Pod precisa de sua própria "placa de rede virtual".
👉 No Kubernetes, um Pod não utiliza diretamente a interface do nó.
👉 Cada Pod recebe seu próprio namespace de rede no kernel do host (o que isola a rede).
👉 Em seguida, é criado um par veth:

[pod netns] eth0 <------> vethXXXX [node]

👉 É, literalmente, um “cabo Ethernet virtual”.
👉 uma extremidade está no namespace do Pod, a outra extremidade está no nó.
👉 o tráfego entra por um lado e sai pelo outro
👉 cada extremidade é uma interface: uma no nó e outra no contêiner

# Esses IPs idênticos não entram em conflito?
👉 O IP representa APENAS este endpoint.
👉 É um/32 (sem sub-rede)

# Por que o Linux permite que o MESMO endereço IP seja usado em interfaces diferentes?
👉 as rotas são ponto a ponto
👉 É utilizado o roteamento de políticas
👉 São utilizados namespaces
👉 ou o endereço é usado como próximo salto interno do CNI

# Ex.:
inet 10.244.0.1/32 scope global vethXXXX

# Na prática
pod A <-> veth A uses 10.244.0.1
pod B <-> veth B uses 10.244.0.1

pod1 ===== private network ===== node
pod2 ===== private network ===== node
pod3 ===== private network ===== node

👉 cada pod precisa de sua própria pilha TCP/IP
👉 isolamento de rede
👉 firewall independente
👉 roteamento independente
👉 política independente
👉 observabilidade independente

1 pod = 1 netns = 1 eth0 = 1 veth pair


#************************************ Depurar CNI ************************************
#
# Com essa longa lista de interfaces de rede, qual delas atende ao meu Pod (nginx-66686b6766-xgt78)?
k get pods -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP            NODE                 NOMINATED NODE   READINESS GATES
nginx-66686b6766-xgt78   1/1     Running   0          24h   10.244.0.32   prgs-control-plane   <none>           <none>



# Observação:
# O endereço 10.244.0.1/32 que você viu NÃO é o IP do pod.
# Geralmente, trata-se do endereço IP do gateway/próximo salto utilizado pelo CNI.
#
# Encontre a outra extremidade do veth
docker exec prgs-control-plane bash -c "ip link"

1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN mode DEFAULT group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
2: eth0@if93: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default
    link/ether 42:3f:a7:fb:a6:14 brd ff:ff:ff:ff:ff:ff link-netnsid 0
3: veth82067b25@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether d6:0f:81:f3:11:5c brd ff:ff:ff:ff:ff:ff link-netns cni-aa5c9c4e-2a72-db95-c2b8-ef261bf21dc2
4: veth05d59c24@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 6e:9f:6a:ca:f4:92 brd ff:ff:ff:ff:ff:ff link-netns cni-d482bde7-f7dc-48db-a241-206b452dfe87
5: veth8dec968f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 9e:2e:df:9f:50:4a brd ff:ff:ff:ff:ff:ff link-netns cni-783c6c5f-fc7e-2fb7-8ff8-f6a86b644591
6: veth448f4893@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 6e:4d:9d:c3:99:4f brd ff:ff:ff:ff:ff:ff link-netns cni-d0549ef8-4d61-2411-5185-f2c2beb295e8
7: vethc1917bac@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 3e:69:81:60:4b:26 brd ff:ff:ff:ff:ff:ff link-netns cni-7b9aade6-626a-482a-e7c6-44efc1110c76
9: veth6e5b38c2@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 9a:fe:97:44:b5:af brd ff:ff:ff:ff:ff:ff link-netns cni-d5f63792-1051-7cc6-40dc-d6ffa802ddb7
13: vethcaab9ce8@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether ae:ad:0c:28:45:41 brd ff:ff:ff:ff:ff:ff link-netns cni-3cfdf0b9-ab55-c3b1-5c37-e133367d520b
14: vethadd1228f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 8a:7f:2f:ef:55:4d brd ff:ff:ff:ff:ff:ff link-netns cni-6c883486-8117-2db6-6910-c72699ed300c
15: vetheecc2fbe@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 9a:cc:3c:88:fe:1c brd ff:ff:ff:ff:ff:ff link-netns cni-56e61d8e-039b-6183-3498-ceb21891f258
16: veth4b1eb62f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 32:b6:46:2b:53:2b brd ff:ff:ff:ff:ff:ff link-netns cni-361eb0f7-88ad-d14f-b2d4-ce658215be6f
17: veth7b54fa9c@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 22:73:10:37:38:e7 brd ff:ff:ff:ff:ff:ff link-netns cni-8c5a894e-b78d-313d-049a-9674c2d4fa46
18: vethc5cf1a50@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 7a:e8:1f:e3:63:f1 brd ff:ff:ff:ff:ff:ff link-netns cni-5fb0d73c-d699-9927-f2f5-dd61b0895b12
19: veth7e71391f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether aa:f7:79:65:12:ab brd ff:ff:ff:ff:ff:ff link-netns cni-4a174ced-70f0-df8f-e466-501e202e98d5
20: veth312bf78b@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 3a:83:09:76:5f:6c brd ff:ff:ff:ff:ff:ff link-netns cni-8d7adb2a-3de1-cbe5-f166-9742d9abe86a
22: veth18ec8eaf@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 7e:6c:60:b3:08:10 brd ff:ff:ff:ff:ff:ff link-netns cni-fe485a1a-cc55-357e-2c82-21f9a65d7eb6
23: vethc4ab357f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 6a:1a:73:13:fd:a7 brd ff:ff:ff:ff:ff:ff link-netns cni-a6898e03-71e5-be69-58d8-e30f3d83e6f9
24: veth297ec1ad@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether ae:ac:40:f1:be:93 brd ff:ff:ff:ff:ff:ff link-netns cni-3314b657-ac96-e965-b2e6-e60ed232c762
33: veth8b8a115d@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 6a:7b:2e:1f:68:11 brd ff:ff:ff:ff:ff:ff link-netns cni-bab69db5-ed3d-ef0e-4aae-2c8fc10d3c25

# Em (veth82067b25@if2), o @if2 significa que:
👉  a outra extremidade do par veth é a interface com índice 2 dentro do namespace do Pod.
👉  Você precisa verificar cada namespace de rede do CNI para descobrir qual deles pertence ao Pod.

# Inspecione o namespace (cni-aa5c9c4e-2a72-db95-c2b8-ef261bf21dc2), por
# exemplo:
docker exec prgs-control-plane bash -c "nsenter --net=/var/run/netns/cni-aa5c9c4e-2a72-db95-c2b8-ef261bf21dc2 ip link"

1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN mode DEFAULT group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
2: eth0@if3: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 3a:ba:dd:52:a3:38 brd ff:ff:ff:ff:ff:ff link-netnsid 0

# O que isso significa?
👉 o host vê o if2 (o índice do par dentro do Pod)
👉 o Pod verifica if3 (o índice do par no host)

# Observações:
#****** Como identificar a qual namespace de rede do CNI meu Pod pertence? ******
# Observações:

# Exportar a variável
export cnis=$(docker exec prgs-control-plane bash -c "ip link | egrep -o 'cni-[a-z0-9-]+'")

# Exibir
docker exec prgs-control-plane bash -c "printf '%s\n' \"${cnis}\""

# nsenter default output
2: eth0@if33: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netnsid 0
    inet 10.244.0.32/24 brd 10.244.0.255 scope global eth0
       valid_lft forever preferred_lft forever

# Expressão regular (?<=inet\s)\d+(\.\d+){3}
# (?<=...) → lookbehind positivo (olha para trás)
# inet     → texto literal que corresponda à palavra-chave inet
# \s       → um caractere de espaço em branco
# Captura o endereço IPv4 após essa correspondência, por exemplo:
# 10.244.0.32 => O IP do Pod (nginx)

while read -r cni;
do
  match=$(docker exec prgs-control-plane bash -c "nsenter --net=/var/run/netns/${cni} ip -4 addr show eth0 | grep -oP '(?<=inet\s)\d+(\.\d+){3}'")
  [[ ${match} == "10.244.0.32" ]] && echo "${cni} - ${match}"
done <<< ${cnis}

# Então, o namespace de rede que atende ao Pod do nginx é...
cni-bab69db5-ed3d-ef0e-4aae-2c8fc10d3c25 - 10.244.0.32
```

[Menu](#-menu)

# 🚀 Criar objeto - DNS

```bash
# Resolução de nomes do kube-dns
k get svc -n kube-system
NAME             TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)                  AGE
kube-dns         ClusterIP   10.96.0.10      <none>        53/UDP,53/TCP,9153/TCP   78m
metrics-server   ClusterIP   10.108.129.79   <none>        443/TCP                  73m

# Criar um Deployment e um Service
k create deployment --image=nginx nginx
k create service clusterip nginx --tcp=80:80

pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')
k exec -it $pod -- bash -c "cat /etc/resolv.conf"

search default.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5

# Quem gera esse arquivo resolv.conf?
# O próprio kubelet

👉 Pesquisa => Define os domínios de pesquisa automática.
nginx.default.svc.cluster.local
nginx.svc.cluster.local
nginx.cluster.local

👉 Servidor de nomes => IP do servidor DNS.
👉 opções    => ndots:5

# Ele controla quando um nome é considerado “absoluto” (FQDN) ou “relativo”.
# Se o nome do host tiver MENOS de 5 pontos (.), o resolvedor tenta primeiro os domínios de pesquisa.
# Ex.:
# curl google.com
# Vai tentar resolver...
# google.com.default.svc.cluster.local, google.com.svc.cluster.local e
# google.com.cluster.local antes de finalmente tentar...
# google.com

# Estes são os Pods que respondem a essas consultas
k get endpoints -n kube-system kube-dns
NAME       ENDPOINTS                                               AGE
kube-dns   10.244.0.2:53,10.244.0.4:53,10.244.0.2:53 + 3 more...   14m

k get pods -n kube-system -o wide | grep coredns
coredns-66bc5c9577-9wjg7                     1/1     Running   0          15m   10.244.0.2   prgs-control-plane   <none>           <none>
coredns-66bc5c9577-t4k6n                     1/1     Running   0          15m   10.244.0.4   prgs-control-plane   <none>           <none>

# Monitore os logs
dns=$(k get pods -n kube-system -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}' | grep '^coredns-')

while true;
do
  while read i;
  do
    k logs -n kube-system ${i}
    echo "---"
  done <<< ${dns}
  sleep 3
done

pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')
k exec -it $pod -- bash -c "curl nginx"

# Observe que os logs do CoreDNS não exibem as consultas de resolução de nomes
# Como ativamos o registro de logs e a depuração?

k get cm -n kube-system coredns
k get cm -n kube-system coredns -o yaml
k edit cm -n kube-system coredns -o yaml

apiVersion: v1
data:
  Corefile: |
    .:53 {
        log
        debug
        errors
        health {
           lameduck 5s
        }

# Após modificar o ConfigMap, reinicie os Pods
k rollout restart -n kube-system deployment coredns
deployment.apps/coredns restarted

# Execute o monitoramento novamente
[INFO] 127.0.0.1:58994 - 34124 "HINFO IN 6037978408014335337.605814283789943898. udp 56 false 512" NXDOMAIN qr,rd,ra 131 0.030715552s
[INFO] 10.244.0.18:44094 - 2374 "TXT IN _grpc_config.localhost.cluster.local. udp 65 false 1232" NXDOMAIN qr,aa,rd 147 0.000133673s
[INFO] 10.244.0.18:53621 - 42692 "TXT IN _grpc_config.localhost. udp 51 false 1232" NOERROR qr,aa,rd,ra 40 0.000665255s
[INFO] 10.244.0.18:50217 - 27442 "TXT IN _grpc_config.localhost.argocd.svc.cluster.local. udp 76 false 1232" NXDOMAIN qr,aa,rd 158 0.000451439s
[INFO] 10.244.0.18:47653 - 27301 "TXT IN _grpc_config.localhost.cluster.local. udp 65 false 1232" NXDOMAIN qr,aa,rd 147 0.000265055s
[INFO] 10.244.0.18:42682 - 225 "TXT IN _grpc_config.localhost.svc.cluster.local. udp 69 false 1232" NXDOMAIN qr,aa,rd 151 0.000098051s
[INFO] 10.244.0.18:59465 - 42232 "TXT IN _grpc_config.localhost.argocd.svc.cluster.local. udp 76 false 1232" NXDOMAIN qr,aa,rd 158 0.000412204s
[INFO] 10.244.0.18:43551 - 3161 "TXT IN _grpc_config.localhost.cluster.local. udp 65 false 1232" NXDOMAIN qr,aa,rd 147 0.000274895s
[INFO] 10.244.0.18:46699 - 41298 "TXT IN _grpc_config.localhost. udp 51 false 1232" NOERROR qr,aa,rd,ra 40 0.001113165s
[INFO] 10.244.0.18:51218 - 41659 "TXT IN _grpc_config.localhost.cluster.local. udp 65 false 1232" NXDOMAIN qr,aa,rd 147 0.00010227s
[INFO] 10.244.0.18:49290 - 65400 "TXT IN _grpc_config.localhost. udp 51 false 1232" NOERROR qr,aa,rd,ra 40 0.000420723s
[INFO] 10.244.0.18:40972 - 13505 "TXT IN _grpc_config.localhost.argocd.svc.cluster.local. udp 76 false 1232" NXDOMAIN qr,aa,rd 158 0.000533889s
[INFO] 10.244.0.18:43550 - 21969 "TXT IN _grpc_config.localhost.svc.cluster.local. udp 69 false 1232" NXDOMAIN qr,aa,rd 151 0.000305457s
[INFO] 10.244.0.18:45800 - 35989 "TXT IN _grpc_config.localhost.cluster.local. udp 65 false 1232" NXDOMAIN qr,aa,rd 147 0.000350586s
[INFO] 10.244.0.18:34607 - 33844 "TXT IN _grpc_config.localhost.argocd.svc.cluster.local. udp 76 false 1232" NXDOMAIN qr,aa,rd 158 0.00048275s
[INFO] 10.244.0.18:51297 - 16213 "TXT IN _grpc_config.localhost.svc.cluster.local. udp 69 false 1232" NXDOMAIN qr,aa,rd 151 0.000346629s
[INFO] 10.244.0.18:38990 - 39505 "TXT IN _grpc_config.localhost. udp 51 false 1232" NOERROR qr,aa,rd,ra 40 0.001392945s
[INFO] 10.244.0.11:50750 - 53043 "A IN nginx.default.svc.cluster.local. udp 49 false 512" NOERROR qr,aa,rd 96 0.000213921s
[INFO] 10.244.0.11:50750 - 44854 "AAAA IN nginx.default.svc.cluster.local. udp 49 false 512" NOERROR qr,aa,rd 142 0.000279647s


# Se você tiver um servidor DNS interno para outro domínio, como fazer para que esse domínio seja resolvível no cluster?
# Configure um encaminhamento para esse servidor DNS externo no CoreDNS.

k get cm -n kube-system coredns
k get cm -n kube-system coredns -o yaml
k edit cm -n kube-system coredns -o yaml

# Adicione um novo bloco de servidor; no meu caso, o bloco é para "interno.prgs.corp"

apiVersion: v1
data:
  Corefile: |
    .:53 {
        errors
        health {
           lameduck 5s
        }
        ready
        kubernetes cluster.local in-addr.arpa ip6.arpa {
           pods insecure
           fallthrough in-addr.arpa ip6.arpa
           ttl 30
        }
        prometheus :9153
        forward . /etc/resolv.conf {
           max_concurrent 1000
        }
        cache 30 {
           disable success cluster.local
           disable denial cluster.local
        }
        loop
        reload
        loadbalance
    }
    interno.prgs.corp {
        log
        errors
        forward . 192.168.56.56
        loadbalance
        cache 30
        reload
    }

# Reinicie os Pods
k rollout restart -n kube-system deployment coredns

# Neste cenário, o servidor DNS externo é 192.168.56.56 (vault.interno.prgs.corp aponta para ele)
#
k run --image alpine --rm -it curl sh
/ # ping 192.168.56.56
/ # apk add bind-tools
/ # host vault.interno.prgs.corp 192.168.56.56
Using domain server:
Name: 192.168.56.56
Address: 192.168.56.56#53
Aliases:

Host vault.interno.prgs.corp.default.svc.cluster.local not found: 5(REFUSED)

/ # cat /etc/resolv.conf
search default.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5

/ # host vault.interno.prgs.corp
vault.interno.prgs.corp is an alias for ns1.interno.prgs.corp.
ns1.interno.prgs.corp has address 192.168.56.56

/ # ping vault.interno.prgs.corp
PING vault.interno.prgs.corp (192.168.56.56): 56 data bytes
64 bytes from 192.168.56.56: seq=0 ttl=62 time=0.750 ms
64 bytes from 192.168.56.56: seq=1 ttl=62 time=0.519 ms
64 bytes from 192.168.56.56: seq=2 ttl=62 time=0.719 ms

#****************************** Reescrever domínio ***************************

# Qual é o caso de uso para isso?
# Vamos supor que exista um Pod com um sidecar:
# 1 - contêiner escutando na porta 3000 (Rails)
# 1 - contêiner escutando na porta 80 (Nginx)

monolito.financas.example.com
        │
        ▼
rewrite
        │
        ▼
nginx.default.svc.cluster.local
        │
        ▼
Kubernetes plugin
        │
        ▼
10.104.248.141


# O contêiner do Nginx realiza um proxy_pass para a porta do Rails quando uma solicitação precisa ser processada pelo Rails.
# Quando a solicitação é por um arquivo estático, o Nginx o serve diretamente.
# Isso pressupõe que o Nginx esteja configurado para aceitar solicitações para este host virtual apenas sob o nome
# (monolito.financas.example.com), pois o aplicativo exige certificados para esse nome dentro do Pod.

server {
    server_name monolito.financas.example.com;

    location /assets/ {
    }

    location / {
        proxy_pass http://127.0.0.1:3000;
    }
}

DNS
monolito.financas.example.com
      │
      ▼
Service monolito
      │
      ▼
Pod
      │
      ▼
Nginx
Host: monolito.financas.example.com
      │
      ├── /assets → static files
      │
      └── /users → proxy → Rails :3000


# Configurar a reescrita

k -n kube-system get svc kube-dns -o yaml
k get pod -l k8s-app=kube-dns -n kube-system --show-labels
NAMESPACE     NAME                       READY   STATUS    RESTARTS   AGE   LABELS
kube-system   coredns-66bc5c9577-v27mk   1/1     Running   0          71m   k8s-app=kube-dns,pod-template-hash=66bc5c9577
kube-system   coredns-66bc5c9577-vzmg4   1/1     Running   0          71m   k8s-app=kube-dns,pod-template-hash=66bc5c9577

k -n kube-system get configmaps
k -n kube-system get configmaps coredns -o yaml
k -n kube-system get configmaps coredns -o yaml > /tmp/coredns-backup.yaml
k -n kube-system edit configmaps coredns

# O que essa configuração faz?
#
# O CoreDNS reescreve o nome consultado antes de resolvê-lo.
#
# Com essa configuração, você está informando ao CoreDNS:
#
# "Se você receber uma consulta para <something>.example.com, transforme essa consulta em <something>.default.svc.cluster.local."
#
# Isso não significa que o CoreDNS tenha se tornado um servidor DNS autoritativo para todo o domínio example.com.
#
# Isso transforma isso em:
# monolito.financas.example.com
#
# Para isto:
# nginx.default.svc.cluster.local
#
# O CoreDNS reescreve o nome na resposta antes de enviá-la ao cliente.
#
# A diretiva `stop` informa ao plug-in de reescrita:
#
# Se uma regra neste bloco for correspondida, interrompa o processamento das demais regras de reescrita.
#
# Por que isso é particularmente interessante?
#
# Isso porque agora example.com funciona como um alias transparente para os Services do Kubernetes.
#
# Isso é importante para clientes que validam o nome (por exemplo, TLS).

....
data:
  Corefile: |
.:53 {
    rewrite stop {
        name regex ^([^.]+)\.([a-z0-9-]+)\.example\.com\. {1}.{2}.svc.cluster.local.
        answer name ^([^.]+)\.([a-z0-9-]+)\.svc\.cluster\.local\.$ {1}.{2}.example.com.
    }
    log
    debug
    errors
    health
    ....
    ....


^([^.]+)\.([a-z0-9-]+)\.example\.com\.
  │             │
  │             └── {2} = financas
  └──────────────── {1} = monolito


Regex component        |  Group  |         Matches             |  Example
---------------------------------------------------------------------------
      ^([^.]+)        |   {1}   |   The Service name          |   monolito
                      |         |   (any character            |
                      |         |   except a dot)             |
----------------------------------------------------------------------------
    ([a-z0-9-]+)      |   {2}   |   The namespace name        |  financas
                      |         |    / application            |
---------------------------------------------------------------------------
    \.example\.com    |   N/A   |   Your domain suffix        |   .example.com



# Reinicie os Pods
k rollout restart deployment coredns -n kube-system
k get pod -l k8s-app=kube-dns -n kube-system --show-labels

# O parâmetro "ndots" define quantos pontos (.) um nome precisa ter para ser considerado "absolute" para resolução.

| Queried name                  | Dots | With `ndots:2`       |
| ----------------------------- | ---- | -------------------- |
| `nginx`                       | 0    | tries `search` first |
| `nginx.financas`              | 1    | tries `search` first |
| `nginx.financas.example.com`  | 2    | treated as absolute  |
| `nginx.financas.example.com.` | 3+   | absolute             |

# Por que o Kubernetes usa ndots:5?
#
# Ele foi otimizado para facilitar a resolução de nomes internos do Kubernetes.
curl http://nginx
curl http://nginx.default

search default.svc.cluster.local
       svc.cluster.local
       cluster.local

nginx.financas.default.svc.cluster.local
ping nginx.default.svc.cluster.local

# NOTAS:

# Marketing
k create ns marketing

k neat <<< "$(
  k create deployment --image=nginx nginx -n marketing --dry-run=client -o yaml |
  yq '.spec.template.spec.dnsConfig.options += [{"name":"ndots","value":"2"}]'
)" | k apply -f -

k expose deployment nginx --type=ClusterIP --port=80 -n marketing

# Finanças
k create ns financas

k neat <<< "$(
  k create deployment --image=nginx nginx -n financas --dry-run=client -o yaml |
  yq '.spec.template.spec.dnsConfig.options += [{"name":"ndots","value":"2"}]'
)" | k apply -f -

k expose deployment nginx --type=ClusterIP --port=80 -n financas


k get svc -A
NAMESPACE        NAME         TYPE           CLUSTER-IP      EXTERNAL-IP   PORT(S)     AGE
financas         nginx        ClusterIP      10.96.25.21     <none>        80/TCP      12s
marketing        nginx        ClusterIP      10.96.181.143   <none>        80/TCP      20s

# Teste
cat <<EOF | kubectl apply -f -
apiVersion: v1
kind: Pod
metadata:
  name: ubuntu
spec:
  dnsConfig:
    options:
      - name: ndots
        value: "2"
  containers:
  - name: ubuntu
    image: ubuntu:latest
    command: [ "sleep" ]
    args: [ "infinity" ]
EOF

# Logs
k logs -n kube-system -l k8s-app=kube-dns -f

kubectl exec -it ubuntu -- /bin/bash

apt update ; apt install -y curl dnsutils iputils-ping

root@ubuntu:/# cat /etc/resolv.conf
search default.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:2

root@ubuntu:/# getent hosts nginx.financas.example.com.
10.96.25.21     nginx.financas.example.com

root@ubuntu:/# dig +short nginx.financas.svc.cluster.local.
10.96.25.21

root@ubuntu:/# getent hosts nginx.marketing.example.com.
10.96.181.143   nginx.marketing.example.com

root@ubuntu:/# dig +short nginx.marketing.svc.cluster.local.
10.96.181.143


root@ubuntu:/# dig nginx.financas.example.com

;; QUESTION SECTION:
;nginx.financas.example.com.	IN	A

;; ANSWER SECTION:
nginx.financas.example.com. 30	IN	A	10.96.25.21

root@ubuntu:/# dig nginx.marketing.example.com

;nginx.marketing.example.com.	IN	A

;; ANSWER SECTION:
nginx.marketing.example.com. 30	IN	A	10.96.181.143

root@ubuntu:/# ping -c 1 nginx.financas.example.com
PING nginx.financas.example.com (10.96.25.21) 56(84) bytes of data.

root@ubuntu:/# curl nginx.financas.example.com
<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }
body { width: 35em; margin: 0 auto;
font-family: Tahoma, Verdana, Arial, sans-serif; }
</style>
</head>
<body>
<h1>Welcome to nginx!</h1>
<p>If you see this page, nginx is successfully installed and working.
Further configuration is required for the web server, reverse proxy,
API gateway, load balancer, content cache, or other features.</p>

<p>For online documentation and support please refer to
<a href="https://nginx.org/">nginx.org</a>.<br/>
To engage with the community please visit
<a href="https://community.nginx.org/">community.nginx.org</a>.<br/>
For enterprise grade support, professional services, additional
security features and capabilities please refer to
<a href="https://f5.com/nginx">f5.com/nginx</a>.</p>

<p><em>Thank you for using nginx.</em></p>
</body>
</html>
```

[Menu](#-menu)

# 🚀 Segurança do Kubernetes - Métodos de autenticação

```bash
#
# Em sua forma mais simples, o Kubernetes oferece suporte à autenticação por meio de certificados, tokens ou autenticação básica (nome de usuário e senha).
# Opções mais avançadas incluem webhooks para verificar tokens de portador e integração com provedores de identidade externos usando o OpenID Connect (OIDC).

# Gerenciamento de usuários
# A API do Kubernetes não cria nem armazena contas de usuário.
# Em vez disso, as identidades dos usuários devem ser gerenciadas externamente, por exemplo, por meio do provedor de identidade ou do sistema de autenticação da sua organização.

# Service accounts
# Processos e Pods costumam usar contas de serviço para se autenticar ao acessar a API.
# Essas contas são criadas e gerenciadas dentro do próprio Kubernetes e são a forma
# recomendada para que as cargas de trabalho se comuniquem com o plano de controle.
# Em outras palavras, o Pod já inicia autenticado.

• --basic-auth-file
# Permite a autenticação por meio de um arquivo de nome de usuário e senha (removido no Kubernetes 1.19).

• --token-auth-file
# Utiliza tokens estáticos para autenticação.

• --oidc-issuer-url
# Conecta-se a um provedor externo de OpenID.

• --authorization-webhook-config-file
# Utiliza um serviço de webhook para decisões de autorização.


# O Kubernetes não mantém um registro de usuários humanos no etcd.
# O kube-apiserver autentica uma solicitação por meio de um ou mais mecanismos configurados e transforma as
# credenciais apresentadas em uma identidade (nome de usuário/grupos), que é então submetida à autorização,
# normalmente por meio do RBAC.
#
#
# Autenticação não significa necessariamente um certificado. O resultado da autenticação é uma identidade.
#
# Após a autenticação, vem a autorização (RBAC).

                HTTP Request
                     │
                     ▼
              kube-apiserver
                     │
              ┌──────┴──────┐
              │             │
        Authentication    Authorization
              │             │
              ▼             ▼
        "Who are you?"  "Can you do this?"
              │             │
              ▼             ▼
         username       RBAC
         groups

# Historicamente, o Kubernetes oferecia suporte à autenticação básica por HTTP. Nesse modelo, o cliente envia uma solicitação HTTP como esta:

GET /api/v1/namespaces/default/pods HTTP/1.1
Host: kubernetes.example.com
Authorization: Basic YWRtaW46c2VjcmV0

# Este valor Basic decodificado é...
YWRtaW46c2VjcmV0 => admin:secret

# Como o kube-apiserver saberia quem é o administrador?

# Você configura o servidor de API para usar um arquivo de usuário/senha.

Historically, it would look something like this:
/etc/kubernetes/basic-auth.csv
admin,super-secret-password,1000
paulo,another-password,1001

# O servidor de API pode realizar a autenticação por meio dos seguintes mecanismos:
#
#======================= Certificado =======================
#
X.509 certificate
        │
        │ CN=paulo
        ▼
kube-apiserver
        │
        ▼
username = paulo

#======================= Autenticação básica ========================
#
username + password
        │
        ▼
kube-apiserver
        │
        ▼
username = paulo

#========================== OIDC ==========================
#
JWT
 │
 ├── iss
 ├── sub
 ├── email
 └── groups
       │
       ▼
kube-apiserver
       │
       ▼
username = paulo@empresa.com
groups = devops

# Em outras palavras, o mecanismo de autenticação pode mudar, mas o resultado para o RBAC é conceitualmente semelhante:
                    Authentication
                          │
         ┌────────────────┼─────────────────┐
         │                │                 │
      X.509             Token             OIDC
         │                │                 │
         └────────────────┼─────────────────┘
                          │
                          ▼
                   User / Groups
                          │
                          ▼
                       RBAC


                    Basic Auth
                        │
                        │ user = paulo
                        ▼
                    Authentication
                        │
                        │ "paulo is authenticated"
                        ▼
                    Authorization / RBAC
                        │
                        │ RoleBinding → paulo → pod-reader
                        ▼
                    GET pods
                        │
                        ▼
                    ALLOW

# O ponto importante é separar a identidade da autorização.
#
# O CN=estagiario (estagiário) passa a ser a identidade apresentada ao Kubernetes durante a autenticação TLS.
#
# O kube-apiserver não precisa consultar o etcd para descobrir quem é o estagiário.
#
# É possível determinar a identidade a partir do certificado.
#
# Então, onde o usuário está?
#
# Fora do Kubernetes.
#
# Nesse modelo, o usuário "existe", pois é o que afirma o sistema que emitiu o certificado.
CA
│
├── estagiario's certificate
├── joao's certificate
├── maria's certificate
└── pedro's certificate

```


[Menu](#-menu)

# 🚀 Segurança do Kubernetes - Autorização

```bash
#
# Após a autenticação de uma solicitação, o Kubernetes deve determinar se a identidade autenticada possui permissão
# para realizar a ação solicitada. Esse processo é chamado de autorização.
# Sem autorização, mesmo uma solicitação válida e autenticada não pode prosseguir.

# Utiliza o Controle de Acesso Baseado em Funções (RBAC), o modo padrão e mais comum.
# O RBAC define permissões por meio de funções e associações com base em usuários, grupos e contas
# de serviço, especificando quais ações (verbos) podem ser realizadas em quais recursos.
• --authorization-mode=RBAC

# Delega as decisões de autorização a um serviço externo por meio de uma API de
# webhook, permitindo a integração com sistemas de segurança personalizados ou
# corporativos.
• --authorization-mode=Webhook

# Rejeita todas as solicitações (útil para testes ou para bloquear um cluster durante o diagnóstico de problemas).
• --authorization-mode=AlwaysDeny


# Permite todas as solicitações sem verificar permissões (não recomendado para produção, mas às vezes usado para testes).
• --authorization-mode=AlwaysAllow

sudo cat /etc/kubernetes/manifests/kube-apiserver.yaml

```


[Menu](#-menu)

# 🚀 Segurança do Kubernetes - RBAC

```bash
#
# O RBAC define permissões por meio de funções e associações com base em usuários, grupos e contas
# de serviço, especificando quais ações (verbos) podem ser realizadas em quais recursos.
#

# Defina quais verbos podem ser executados em quais recursos dentro de um grupo de API.
# Um conjunto de regras aplicadas dentro de um único namespace.
• Roles

# Semelhante às Roles, mas com escopo em todo o cluster.
• ClusterRoles

# As entidades (usuários, grupos ou contas de serviço) que podem ser vinculadas a Roles ou ClusterRoles.
• Subjects

# Defina como os sujeitos estão vinculados a Roles ou ClusterRoles específicos.
• RoleBindings / ClusterRoleBindings

# É aqui que o Kubernetes começa a "know" essa identidade.

kind: RoleBinding
metadata:
  name: estagiario-pods
  namespace: development

subjects:
- kind: User
  name: estagiario

roleRef:
  kind: Role
  name: pod-reader
  apiGroup: rbac.authorization.k8s.io

# É apenas uma regra que diz:
# se chegar uma solicitação autenticada cuja identidade seja "estagiario" (o estagiário), aplique essas permissões.
#
# O Kubernetes não possui necessariamente um cadastro de usuários.
# Ele confia na autoridade que emitiu o certificado e mantém apenas as regras de acesso.

Certificate
    ↓
Authentication
    ↓
User/Groups
    ↓
Authorization (RBAC)
    ↓
Allow / Deny

# Exemplo:
#---------------------------------------------------------------------------------------

kubectl create ns development
kubectl create ns production
kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

sudo useradd -s /bin/bash DevDan
sudo passwd DevDan

openssl genrsa -out DevDan.key 2048

openssl req -new -key DevDan.key \
    -out DevDan.csr -subj "/CN=DevDan/O=development"

sudo openssl x509 -req -in DevDan.csr \
    -CA /etc/kubernetes/pki/ca.crt \
    -CAkey /etc/kubernetes/pki/ca.key \
    -CAcreateserial \
    -out DevDan.crt -days 45

kubectl config set-credentials DevDan \
    --client-certificate=/home/student/DevDan.crt \
    --client-key=/home/student/DevDan.key

diff cluster-api-config .kube/config
kubectl config set-context DevDan-context \
    --cluster=kubernetes \
    --namespace=development \
    --user=DevDan

kubectl --context=DevDan-context get pods
Error from server (Forbidden): pods is forbidden: User "DevDan" cannot list resource "pods" in API group "" in the namespace "development"

kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
          DevDan-context                kubernetes   DevDan             development
*         kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

cat <<EOF | kubectl apply -f -
kind: Role
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  namespace: development
  name: developer
rules:
- apiGroups: ["", "extensions", "apps"]
  resources: ["deployments", "replicasets", "pods"]
  verbs: ["list", "get", "watch", "create", "update", "patch", "delete"]
EOF

cat <<EOF | kubectl apply -f -
kind: RoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  name: developer-role-binding
  namespace: development
subjects:
- kind: User
  name: DevDan
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: developer
  apiGroup: rbac.authorization.k8s.io
EOF

kubectl --context=DevDan-context get pods

kubectl --context=DevDan-context create deployment nginx --image=nginx

kubectl --context=DevDan-context get pods

kubectl --context=DevDan-context delete deploy nginx

# Produção
#---------------------------------------------------------------------------------------

cat <<EOF | kubectl apply -f -
kind: Role
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  namespace: production
  name: dev-prod
rules:
- apiGroups: ["", "extensions", "apps"]
  resources: ["deployments", "replicasets", "pods"]
  verbs: ["get", "list", "watch"]
EOF


cat <<EOF | kubectl apply -f -
kind: RoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  name: production-role-binding
  namespace: production
subjects:
- kind: User
  name: DevDan
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: dev-prod
  apiGroup: rbac.authorization.k8s.io
EOF

kubectl config set-context ProdDan-context \
    --cluster=kubernetes \
    --namespace=production \
    --user=DevDan

kubectl --context=ProdDan-context get pods
No resources found in production namespace.

kubectl --context=ProdDan-context create deployment nginx --image=nginx
error: failed to create deployment: deployments.apps is forbidden: User "DevDan" cannot create resource "deployments" in API group "apps" in the namespace "production"

kubectl -n production describe role dev-prod
Name:         dev-prod
Labels:       <none>
Annotations:  <none>
PolicyRule:
  Resources               Non-Resource URLs  Resource Names  Verbs
  ---------               -----------------  --------------  -----
  deployments             []                 []              [get list watch]
  pods                    []                 []              [get list watch]
  replicasets             []                 []              [get list watch]
  deployments.apps        []                 []              [get list watch]
  pods.apps               []                 []              [get list watch]
  replicasets.apps        []                 []              [get list watch]
  deployments.extensions  []                 []              [get list watch]
  pods.extensions         []                 []              [get list watch]
  replicasets.extensions  []                 []              [get list watch]

kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
          DevDan-context                kubernetes   DevDan             development
          ProdDan-context               kubernetes   DevDan             production
*         kubernetes-admin@kubernetes   kubernetes   kubernetes-admin
```


[Menu](#-menu)

# 🚀 Segurança do Kubernetes - Controladores de admissão

```bash
#
# Os controladores de admissão são os guardiões finais no processo de solicitação da API do Kubernetes.
# Os controladores de admissão são componentes de software dentro do servidor de API capazes de validar ou modificar solicitações.

• NamespaceLifecycle
# Impede a criação de objetos em namespaces inexistentes e garante a limpeza quando os namespaces são excluídos.

• LimitRanger
# Impõe limites de recursos (por exemplo, CPU, memória) aos pods para evitar o uso excessivo.

• ResourceQuota
# Garante que os objetos respeitem as cotas de recursos do namespace, evitando o consumo excessivo de recursos.

• PodSecurity
# Aplica os padrões de segurança dos pods (por exemplo, impedindo a criação de contêineres com privilégios).

# Os controladores de admissão também podem modificar solicitações dinamicamente.
# Os controladores de admissão de mutação interceptam solicitações de API antes
# que elas sejam persistidas e podem modificar o conteúdo dos objetos, como
# adicionar valores padrão, injetar contêineres sidecar ou atualizar
# especificações de recursos.


# Qual é a função de um controlador de admissão no Kubernetes?
A: To validate or modify requests after authentication and authorization, but before they are persisted.
```


[Menu](#-menu)

# 🚀 Segurança do Kubernetes - Contextos de segurança

```bash
#
# O Kubernetes permite aplicar contextos de segurança a Pods e contêineres, os
# quais definem restrições específicas aos processos dentro de um contêiner,
# limitando o que esses processos podem fazer para aumentar a segurança do
# cluster.
# Essas restrições ajudam a aplicar o princípio do privilégio mínimo e a
# proteger o cluster contra cargas de trabalho potencialmente inseguras.

• IDs de usuário e de grupo (UID/GID)
# Especifique como qual usuário do Linux o processo deve ser executado.

• Grupo do sistema de arquivos (fsGroup)
# Controle o acesso a volumes montados.


# Ajuste com precisão os privilégios no nível do kernel disponíveis para os processos.
# Observação: as Linux capabilities só podem ser definidas no nível do contêiner, e não no nível do Pod.
• Linux capabilities

apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  securityContext:
    runAsNonRoot: true
  containers:
  - image: nginx
    name: nginx

securityContext:
  runAsUser: 101
  runAsNonRoot: true


# No exemplo abaixo, runAsNonRoot: true garante que o contêiner seja executado como um
# usuário não root (removendo todos os privilégios de root), e capabilities.add adiciona
# Linux capabilities específicas (por exemplo, NET_ADMIN, SYS_TIME) para conceder
# privilégios de root granulares ao contêiner.
#
# O Linux moderno divide os privilégios de root em capacidades:

NET_ADMIN
SYS_TIME
NET_RAW
CHOWN
DAC_OVERRIDE
SETUID
SETGID
...

# O NET_ADMIN, por exemplo, permite operações de administração de rede.
# O processo não é o root, mas obtém certos privilégios normalmente reservados ao root.
#
# Ex.:
ip route add ...

apiVersion: v1
kind: Pod
metadata:
  name: secure-pod
spec:
  containers:
  - name: nginx
    image: nginx
    securityContext:
      runAsNonRoot: true
      capabilities:
        add:
        - NET_ADMIN
        - SYS_TIME

```


[Menu](#-menu)

# 🚀 Segurança do Kubernetes - Políticas de rede

```bash
#
# Por padrão, o Kubernetes utiliza um modelo de rede bastante permissivo:
# Todos os Pods podem se comunicar entre si, e todo o tráfego de entrada (ingress) e saída (egress) é permitido.
# Embora isso simplifique a conectividade das aplicações, não oferece nenhum isolamento entre as cargas de trabalho.

• Escopo do Namespace
# As políticas se aplicam apenas dentro do namespace em que são criadas, permitindo que você isole o tráfego no nível do namespace.
# O tráfego entre namespaces pode ser controlado usando um namespaceSelector.

• Seletores de Pod
# Use rótulos para selecionar Pods específicos dentro de um namespace.
# Assim que uma NetworkPolicy seleciona um Pod, esse Pod passa a ser restrito por padrão, criando um
# comportamento de "default-deny", no qual apenas o tráfego explicitamente permitido é autorizado.

• Regras de Ingress/Egress
# Defina qual tráfego é permitido para entrar (ingress) ou sair (egress) dos Pods, com base em seletores, blocos de IP, portas e protocolos.


# O exemplo a seguir demonstra como uma NetworkPolicy pode ser usada para restringir o tráfego dos Pods no namespace padrão.
# Esta política se aplica apenas a Pods com o rótulo role: db.
# Ele define regras tanto de Ingress (tráfego de entrada) quanto de Egress (tráfego de saída).

apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: ingress-egress-policy
  namespace: default
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - ipBlock:
        cidr: 172.17.0.0/16
        except:
        - 172.17.1.0/24
    - namespaceSelector:
        matchLabels:
          project: myproject
    - podSelector:
        matchLabels:
          role: frontend
    ports:
    - protocol: TCP
      port: 6379
  egress:
  - to:
    - ipBlock:
        cidr: 10.0.0.0/24
    ports:
    - protocol: TCP
      port: 5978


• Regras de Ingress
# Permitir o tráfego proveniente do intervalo de IPs 172.17.0.0/16, exceto para a sub-rede menor 172.17.1.0/24.
# No exemplo acima, ipBlock, namespaceSelector e podSelector são itens separados na lista "from", portanto, são combinados por uma operação ORed:
# o tráfego é permitido a partir desse intervalo de IPs, OU a partir de qualquer Pod em um namespace rotulado como project: myproject, OU a partir de Pods rotulados como role: frontend no mesmo namespace.
# (Se namespaceSelector e podSelector estivessem no mesmo item, eles seriam combinados com a operação ANDed.)
# Em todos esses casos, o tráfego deve ser tráfego TCP na porta 6379.

• Regras de saída
# Permitir tráfego TCP de saída na porta 5978 para endereços IP no intervalo 10.0.0.0/24.


• Lógica baseada em permissões
# As políticas de rede são baseadas em permissões, e não em restrições. Você especifica o que é permitido; todo o restante é rejeitado.
# Comportamento padrão de negação: assim que um Pod é selecionado por uma NetworkPolicy, ele passa a ficar "isolated."
# Qualquer tráfego que não seja explicitamente permitido por uma regra é negado por padrão.

•  Melhores práticas
# Primeiro, crie uma política dedicada de "negação por padrão" para o seu namespace; depois, adicione políticas separadas de "allow" para o tráfego necessário.
# Essa abordagem aumenta a clareza e está alinhada às práticas de segurança de nível de produção.

apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: deny-all
  namespace: default
spec:
  podSelector: {}
  policyTypes:
  - Ingress
  - Egress

# Usando matchExpressions, você pode definir condições com operadores como In, NotIn, Exists ou
# DoesNotExist para selecionar Pods com base em chaves e valores de rótulo.

apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: advanced-pod-selection
  namespace: default
spec:
  podSelector:
    matchExpressions:
    - key: env
      operator: In
      values:
        - prod
        - staging
  policyTypes:
  - Ingress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: frontend
    ports:
    - protocol: TCP
      port: 80

# Essa política garante que apenas Pods específicos (por exemplo, front-ends) possam se comunicar com Pods
# de produção ou de teste, aproveitando a flexibilidade das matchExpressions.
#
# À medida que a API NetworkPolicy continua a evoluir, o suporte a seletores e regras de tráfego mais complexos poderá se expandir.
#
#
# Observação:
# Uma política de negação padrão bloqueia todo o tráfego de entrada (ingress) para Pods que não sejam alvo de
# outras políticas de rede, sem afetar o tráfego de saída (egress).
# Isso é feito usando um podSelector vazio ({}) para selecionar todos os Pods em um namespace.

apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: default
spec:
  podSelector: {}
  policyTypes:
  - Ingress

• O podSelector vazio: {} significa que a política se aplica a todos os Pods no namespace.

• O tipo de política Ingress bloqueia todas as conexões de entrada por padrão.

• O tráfego de saída (egress) não é afetado por esta política, a menos que você também adicione regras de saída.

What happens when you create a NetworkPolicy with an empty podSelector: {} and policyTypes: [Ingress]?

A: All Pods in the namespace are denied ingress traffic by default

#===================================================================

# Para reproduzir este laboratório, você precisa de um CNI compatível com NetworkPolicies. Nos cenários abaixo, o kind foi configurado com o Cilium.
#
# Inicie o kind com suporte ao Cilium

k apply -f apps
deployment.apps/backend created
deployment.apps/database created
deployment.apps/frontend created

k get pods -o wide
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
backend-76f4f86497-p76q2    1/1     Running   0          17m   10.244.2.148   prgs-worker    <none>           <none>
database-57f5bfb9c5-tfb6b   1/1     Running   0          17m   10.244.2.181   prgs-worker    <none>           <none>
frontend-64f4b788f9-hw8hb   1/1     Running   0          17m   10.244.1.49    prgs-worker2   <none>           <none>

# Front-end:
# - Recebe tráfego externo, mas só pode se comunicar com o backend.
# - Não é possível se comunicar com o banco de dados.

# Back-end:
# - Recebe solicitações do front-end
# - Pode enviar solicitações ao banco de dados.

# Banco de dados:
# - Recebe apenas solicitações do backend.


#******************* O front-end não consegue acessar o banco de dados **********************
#
# 1) Conecte-se ao banco de dados e escute na porta (5432)

k exec -it database-57f5bfb9c5-tfb6b  -- sh
nc -lvp 5432
listening on [::]:5432 ...
connect to [::ffff:10.244.2.181]:5432 from [::ffff:10.244.1.49]:42587 ([::ffff:10.244.1.49]:42587)

# 2) Conecte-se ao front-end e tente acessar a porta (5432)
k exec -it frontend-64f4b788f9-hw8hb  -- sh
nc -v 10.244.2.181 5432
10.244.2.181 (10.244.2.181:5432) open

# Essa política permite conexões externas, mas não conexões dentro do cluster.
# O bloqueio é excessivo: como o DNS (CoreDNS) está no intervalo de endereços dos Pods (10.244.0.0/16), os nomes não podem ser resolvidos.
#
cat <<EOF | k apply -f -
kind: NetworkPolicy
apiVersion: networking.k8s.io/v1
metadata:
  name: allow-internet-only
spec:
  podSelector: {}
  policyTypes:
  - Egress
  egress:
  - to:
    - ipBlock:
        cidr: 0.0.0.0/0
        except:
        - 10.244.0.0/16
EOF

k exec -it frontend-64f4b788f9-hw8hb  -- sh
/ # apk add curl
/ # ping 4.2.2.2 -c 5
PING 4.2.2.2 (4.2.2.2): 56 data bytes
64 bytes from 4.2.2.2: seq=0 ttl=61 time=1.347 ms
64 bytes from 4.2.2.2: seq=1 ttl=61 time=0.707 ms
64 bytes from 4.2.2.2: seq=2 ttl=61 time=0.915 ms
64 bytes from 4.2.2.2: seq=3 ttl=61 time=0.682 ms
64 bytes from 4.2.2.2: seq=4 ttl=61 time=0.923 ms


cat <<EOF | k apply -f -
kind: NetworkPolicy
apiVersion: networking.k8s.io/v1
metadata:
  name: allow-internet-only
spec:
  podSelector: {}
  policyTypes:
  - Egress
  egress:
  - to:
    - ipBlock:
        cidr: 0.0.0.0/0
        except:
        - 10.244.0.0/16
---
kind: NetworkPolicy
apiVersion: networking.k8s.io/v1
metadata:
  name: allow-dns
spec:
  podSelector: {}
  policyTypes:
  - Egress
  egress:
    - to:
      - namespaceSelector:
          matchLabels:
            kubernetes.io/metadata.name: kube-system
        podSelector:
          matchLabels:
            k8s-app: kube-dns
EOF

k exec -it frontend-64f4b788f9-hw8hb  -- sh
/ # apk add curl
fetch https://dl-cdn.alpinelinux.org/alpine/v3.21/main/x86_64/APKINDEX.tar.gz
fetch https://dl-cdn.alpinelinux.org/alpine/v3.21/community/x86_64/APKINDEX.tar.gz
(1/9) Installing brotli-libs (1.1.0-r2)
(2/9) Installing c-ares (1.34.3-r0)
(3/9) Installing libunistring (1.2-r0)
(4/9) Installing libidn2 (2.3.7-r0)
(5/9) Installing nghttp2-libs (1.64.0-r0)
(6/9) Installing libpsl (0.21.5-r3)
(7/9) Installing zstd-libs (1.5.6-r2)
(8/9) Installing libcurl (8.11.1-r0)
(9/9) Installing curl (8.11.1-r0)
Executing busybox-1.37.0-r9.trigger
OK: 12 MiB in 24 packages

kubectl get networkpolicy
kubectl describe networkpolicy allow-dns

```

[Menu](#-menu)

# 🚀 Segurança do Kubernetes - Alta Disponibilidade

```bash
#
# Minha configuração
# Role     | Endereço IP privado
haproxy  | 10.10.72.153
cp       | 10.10.87.14
secondcp | 10.10.77.105
thirdcp  | 10.10.84.106
worker   | 10.10.91.64


sudo apt update ; sudo apt install -y haproxy vim
sudo mv /etc/haproxy/haproxy.cfg{,-backup}

cat <<EOF | sudo tee /etc/haproxy/haproxy.cfg
global
        log /dev/log    local0
        log /dev/log    local1 notice
        chroot /var/lib/haproxy
        stats socket /run/haproxy/admin.sock mode 660 level admin expose-fd listeners
        stats timeout 30s
        user haproxy
        group haproxy
        daemon

        # Default SSL material locations
        ca-base /etc/ssl/certs
        crt-base /etc/ssl/private

        # See: https://ssl-config.mozilla.org/#server=haproxy&server-version=2.0.3&config=intermediate
        ssl-default-bind-ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:DHE-RSA-AES128-GCM-SHA256:DHE-RSA-AES256-GCM-SHA384
        ssl-default-bind-ciphersuites TLS_AES_128_GCM_SHA256:TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256
        ssl-default-bind-options ssl-min-ver TLSv1.2 no-tls-tickets

defaults
        log     global
        mode    tcp
        option  tcplog
        option  dontlognull
        timeout connect 5000
        timeout client  50000
        timeout server  50000
        errorfile 400 /etc/haproxy/errors/400.http
        errorfile 403 /etc/haproxy/errors/403.http
        errorfile 408 /etc/haproxy/errors/408.http
        errorfile 500 /etc/haproxy/errors/500.http
        errorfile 502 /etc/haproxy/errors/502.http
        errorfile 503 /etc/haproxy/errors/503.http
        errorfile 504 /etc/haproxy/errors/504.http

frontend proxynode
   bind *:80
   bind *:6443
   stats uri /proxystats
   default_backend k8sServers

backend k8sServers
   balance roundrobin
   server cp  10.10.87.14:6443 check
   server secondcp  10.10.77.105:6443 check
   server thirdcp  10.10.84.106:6443 check

listen stats
     bind :9999
     mode http
     stats enable
     stats hide-version
     stats uri /stats
EOF


sudo systemctl restart haproxy.service
sudo systemctl status haproxy.service

# Nas VMs, adicione uma entrada ao arquivo `/etc/hosts` para que elas possam acessar o HAProxy.
# IP do HAProxy
#
# k8s-hosts
10.10.72.153 k8scp

# Verificar
http://10.10.72.153:9999/stats


# **********************************************************
# Executado no plano de controle (cp)
# **********************************************************
sudo kubeadm token create --print-join-command
sudo kubeadm join k8scp:6443 --token ayjfky.tcc4fquyqvyu820y --discovery-token-ca-cert-hash sha256:145ec0a13df32f013089b455a14bd1f2355d4871cebacc497bfbf9505e2f351f

# Carregue os certificados do control plane e obtenha uma chave de certificado para se juntar como um nó do control plane, em vez de um nó de worker.
# Ignore a mensagem de incompatibilidade de versão remota.
sudo kubeadm init phase upload-certs --upload-certs
I1013 12:55:14.497959    3673 version.go:260] remote version is much newer: v1.37.1; falling back to: stable-1.35
[upload-certs] Storing the certificates in Secret "kubeadm-certs" in the "kube-system" Namespace
[upload-certs] Using certificate key:
f56bd57296bc5d31d01dff70b9ce02db2a0ab969021046ec43d68cbafdfcc178

# **********************************************************
# Execute no secondcp
# **********************************************************
#
# Observação: adicione uma entrada ao arquivo `/etc/hosts` para que o nó possa acessar o HAProxy.
# IP do HAProxy
#
# k8s-hosts
10.10.72.153 k8scp

sudo kubeadm join k8scp:6443 \
    --token ayjfky.tcc4fquyqvyu820y \
    --discovery-token-ca-cert-hash \
    sha256:145ec0a13df32f013089b455a14bd1f2355d4871cebacc497bfbf9505e2f351f \
    --control-plane --node-name=secondcp --certificate-key \
    f56bd57296bc5d31d01dff70b9ce02db2a0ab969021046ec43d68cbafdfcc178

mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config

# **********************************************************
# Executar no thirdcp
# **********************************************************
#
# Observação: adicione uma entrada ao arquivo `/etc/hosts` para que o nó possa acessar o HAProxy.
# IP do HAProxy
#
# k8s-hosts
10.10.72.153 k8scp

sudo kubeadm join k8scp:6443 \
    --token ayjfky.tcc4fquyqvyu820y \
    --discovery-token-ca-cert-hash \
    sha256:145ec0a13df32f013089b455a14bd1f2355d4871cebacc497bfbf9505e2f351f \
    --control-plane --node-name=thirdcp --certificate-key \
    f56bd57296bc5d31d01dff70b9ce02db2a0ab969021046ec43d68cbafdfcc178

mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config

kubectl get nodes


kubectl -n kube-system exec etcd-cp -- \
  etcdctl \
  --endpoints=https://10.10.87.14:2379,https://10.10.77.105:2379,https://10.10.84.106:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key \
  endpoint status -w table

```

[Menu](#-menu)

# 🚀 Criar objeto - RBAC / CRB / RB

```bash

# RBAC (Controle de Acesso Baseado em Role)
#
# Role => um conjunto de permissões que lhe dá acesso a algo.

           AUTH            |        Authorization
-------------------------------------------------------------
                            ------ ( CRB ) ClusterRoleBinding => View
( kubeconfig user )---------|
                            ------ (  RB ) RoleBinding        => Monitoring ( ro )

# Autenticação (o processo que verifica quem você é)
#
# Exemplo: um usuário interage com o cluster por meio do kubectl, mas os mesmos comandos e
# chamadas podem ser executados por um Pod em execução; e, se esse Pod tiver privilégios
# (por meio de uma conta de serviço), ele poderá fazer alterações no cluster.

# Todas as chamadas feitas por um usuário (kubectl), dentro ou fora do cluster, passam pelo servidor de API.
#
# Como todas as chamadas passam pelo servidor de API e são autenticadas, podemos
# mapear quais permissões são concedidas.

# (CRB) ClusterRoleBinding
# Concede acesso aos recursos em todo o cluster, e não por namespace.
# Exemplo:
# Se eu conceder a um usuário permissão para ler os serviços, ele poderá ler todos os serviços de todos os namespaces.

# (RB) RoleBinding
# Fornece acesso a recursos no nível do namespace
# A vinculação é o que associa a função a um sujeito.
# A função é o que define as permissões.

# Ex.: o cluster já possui uma ClusterRole (view) integrada que fornece acesso de leitura.
# Se eu precisar monitorar o cluster, posso criar um (RB) chamado (monitoring-ro) que conceda acesso a todos os recursos no namespace de monitoramento.

```

[Menu](#-menu)

# 🚀 Criar objeto - RBAC / Criar usuário

```bash

https://kubernetes.io/docs/reference/access-authn-authz/authentication/

https://kubernetes.io/docs/reference/access-authn-authz/certificate-signing-requests/#kubernetes-signers

# O Kubernetes confia em certificados de cliente assinados por sua própria CA, no formato comum X.509.
# Podemos criar uma CSR (Solicitação de Assinatura de Certificado), e a CA do Kubernetes a assina.
# Não se cria um objeto usuário no Kubernetes (não existe o tipo: objeto usuário).
# O Kubernetes lê o nome de usuário a partir do certificado (CN).


#********************** Criação de um certificado para o usuário ***********************
#

openssl req -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout estagiario.key \
  -out estagiario.csr \
  -subj '/CN=estagiario/O=prgs/O=corp' \
  -addext 'subjectAltName = DNS:estagiario.prgs.corp'

# O CSR (BEGIN CERTIFICATE REQUEST)

cat estagiario.csr
-----BEGIN CERTIFICATE REQUEST-----
MIICqjCCAZICAQAwMzETMBEGA1UEAwwKZXN0YWdpYXJpbzENMAsGA1UECgwEcHJn
czENMAsGA1UECgwEY29ycDCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEB
AJgTlNNSpjtoBRE/RcMWOXoDAW2S3eAgGgRjZeNkocAfSkclfVJ6FwmZ1o4/CNkz
5jwULCmgXhv//d9gOVPyqyfdDNuBIrTzLrVUxZbU6ZgMyTBvnMOpExuRVYV78Pfo
wFDSro63ZOHV2t4B6fBn50fpxQ3L3Sa2q01uPB2/1rJg8kCXqX1yiPkkEGhHB18a
jkdi6J2uvEJ0Obt/cFE7mxsluAuYkNELAv77a2URpdQP1feS9NreUFWYkiQyqfHn
/ZMSurUkdETO5HthlS4ikL/UaWvkl+vNXaqPPqQMbTejz/m5lMOfeDOA3yXwzaQN
lDeokPjiDxPqSl2g1eRsGPkCAwEAAaAyMDAGCSqGSIb3DQEJDjEjMCEwHwYDVR0R
BBgwFoIUZXN0YWdpYXJpby5wcmdzLmNvcnAwDQYJKoZIhvcNAQELBQADggEBAFFg
GizQtXF2sBjGSgp9hIELjjrwdMUsa7b0y69/E+gu+Iwpe6Y1dhUS5OEMZUmWly1R
aKx/kAfdfD/9MRZH5nfLGYb8ZdrcOud4c/7juPFCFvM29aEdEKj5bQMMvUlkBhAN
oEIO74sK7OPqB6DO/NFjcU/71HZ20t0Qe6HIJlYzcbTKt1Qo6xvxFQhvFSb+ZYkR
jsrW8C/SylGO04XZOzezid1WPTg5hiUYuokGNgqh0efq6n5ExnH1yBbRABoub90f
d8caVqQbBoQymuKQmfZU5W4kVvnMjiFPUxjwWfoQSHDYNDD61pmCNh5N9EBSze2T
7wYd79Xz6MlH+gZUe9g=
-----END CERTIFICATE REQUEST-----


# Para me autenticar, preciso da chave e do certificado assinado pelo Kubernetes. O arquivo CSR é a solicitação para assinar o certificado.
#
# Crie um certificado para autenticação com o kubeconfig
#
# Como assinamos isso?

cat <<EOF | k apply -f -
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: estagiario-csr
spec:
  request: $(cat estagiario.csr | base64 -w 0)
  signerName: kubernetes.io/kube-apiserver-client
  usages:
  - client auth
EOF

# Como verificar todas as CSRs em aberto?
# Permanece como Pending até que um administrador o aprove

k get csr
NAME             AGE   SIGNERNAME                                    REQUESTOR                        REQUESTEDDURATION   CONDITION
csr-p76zx        94m   kubernetes.io/kube-apiserver-client-kubelet   system:node:prgs-control-plane   <none>              Approved,Issued
estagiario-csr   8s    kubernetes.io/kube-apiserver-client           kubernetes-admin                 <none>              Pending

# É aqui que o certificado é assinado.
# Assinar o certificado
k certificate approve estagiario-csr
certificatesigningrequest.certificates.k8s.io/estagiario-csr approved

k get csr
NAME             AGE   SIGNERNAME                                    REQUESTOR                        REQUESTEDDURATION   CONDITION
csr-p76zx        94m   kubernetes.io/kube-apiserver-client-kubelet   system:node:prgs-control-plane   <none>              Approved,Issued
estagiario-csr   49s   kubernetes.io/kube-apiserver-client           kubernetes-admin                 <none>              Approved,Issued


# Extrair o certificado
k get csr estagiario-csr -o yaml

# Como verificar se o certificado foi assinado pelo Kubernetes?
# CN do emissor = kubernetes
# CN do sujeito = estagiario
k get csr estagiario-csr -o json | jq -r '.status.certificate' | base64 -d | openssl x509 -text

Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number:
            50:1d:6b:9c:b1:99:75:42:c9:bb:34:c5:f9:d7:ed:50
        Signature Algorithm: sha256WithRSAEncryption
        Issuer: CN=kubernetes
        Validity
            Not Before: Jan 22 13:47:18 2026 GMT
            Not After : Jan 22 13:47:18 2027 GMT
        Subject: O=corp + O=prgs, CN=estagiario

# Extraia o certificado assinado pelo Kubernetes.
k get csr estagiario-csr -o json | jq -r '.status.certificate' | base64 -d > estagiario.crt

-----BEGIN CERTIFICATE-----
MIIDNzCCAh+gAwIBAgIQd1D0Xk4vcPWqO3CXPjq2FTANBgkqhkiG9w0BAQsFADAV
MRMwEQYDVQQDEwprdWJlcm5ldGVzMB4XDTI2MDUxNDEzMjcyNloXDTI3MDUxNDEz
MjcyNlowMTEaMAsGA1UEChMEY29ycDALBgNVBAoTBHByZ3MxEzARBgNVBAMTCmVz
dGFnaWFyaW8wggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQCTVUNpLq8I
uYUx1pTige4vDsLHcC61L26Z2c0A1fXPPmIN9C98fBO7uQSpFBLW/3EQbvR9Aol/
QyINq5m9pGWlQI+MkGosoe8ONH2t4LLZN8f9FyDDYBfYfaY9pSia8WBlhoAICgM0
qkQdKwuaxQttGuikazWUj1zCfWnvZxI1tYFew0IiepMVyRJg+XXJsBDDDOcXprxG
VMrcvcqhISZ35dw72SZEJ4oQUdYn8MW5fQQstXqimW9221KiAZ04Z1PoBXMOkPIp
ut8QXh1LsKpeqF1HSUAlFsP7dhuHZLADIPrtAw+2hc/LRydEj9BkTANXECJgiP3U
yr1QEzaPebrPAgMBAAGjZzBlMBMGA1UdJQQMMAoGCCsGAQUFBwMCMAwGA1UdEwEB
/wQCMAAwHwYDVR0jBBgwFoAUEw5qGh+nrYPiEz2gCIb3yIWqKFAwHwYDVR0RBBgw
FoIUZXN0YWdpYXJpby5wcmdzLmNvcnAwDQYJKoZIhvcNAQELBQADggEBAH6GHtip
KU/DsOG1N8ru+pUZY8uwNQd1KTCkhTb0X5XmRnE9op6vxr4J98e0i1uIfAqRdl58
HUyP9A7pm/JO+1UcDAM1ZsbXOSBhAp4dHsTA/2gKmXsPUsj2lbpm1AkapjDIWPnV
s/MFq3l+aBmZ7uYZUxbOTT8qKUlmppCNXQmhGq9F8nopFidH+g0d7cyXSS4VbT47
teu8gT7s9EKIgmqxbbsPtKsNMKco3Av/NIxQO+n8CfQIxJbXKWIrwFky9XKH8aXv
fbR8AOYbxaKbGmBC01eczfMdPAC/dWXYw/VoZeS3lgF6kpl9w6JvNO3EI0IoKAha
R6zl6qw7CWOuxNI=
-----END CERTIFICATE-----
```

[Menu](#-menu)

# 🚀 Criar objeto - RBAC / Criar contexto

```bash

#************ Configurando a nova credencial (estagiario) *************************
#
# Verificar o contexto atual
k config current-context
kind-prgs

# Faça backup da configuração
cp ~/.kube/config{,.bkp}

# O arquivo ~/.kube/config armazena:
#
👉 clusters
👉 usuários (credenciais/certificados)
👉 contexts

# Um contexto é a combinação de:
#
👉 cluster
👉 usuário
👉 namespace padrão

# É aqui que você cria um novo usuário no kubeconfig
# Este usuário (estagiario) utilizará seus certificados para se autenticar.
# Defina as credenciais (estagiario) no kubeconfig
k config set-credentials estagiario --client-certificate=$(pwd)/estagiario.crt --client-key=$(pwd)/estagiario.key
User "estagiario" set.

# O que acontece internamente?
# Uma entrada para o usuário "estagiário" é adicionada ao arquivo kubeconfig.

users:
- name: estagiario
  user:
    client-certificate: /path/estagiario.crt
    client-key: /path/estagiario.key

# Crie um contexto chamado (estagiário)
k config set-context estagiario --cluster kind-prgs --namespace default --user estagiario

# O que isso gera?
contexts:
- context:
    cluster: kind-prgs
    namespace: default
    user: estagiario
  name: estagiario

# Alternar para o contexto
k config use-context estagiario
Switched to context "estagiario".

# Posso ler os nós existentes?
k get nodes
Error from server (Forbidden): nodes is forbidden: User "estagiario" cannot list resource "nodes" in API group "" at the cluster scope

# Isso significa:
✅ authentication worked
❌ authorization failed

# Verifique o contexto
kubectl config current-context
estagiario

# Como verificar todos os contextos existentes e qual deles está em uso?
kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         estagiario                    kind-prgs    estagiario         default
          kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# Quem sou eu depois que o Kubernetes me autentica?
k auth whoami

# Observação:
# Os arquivos em .kube/config são referenciados por caminho (/path/certificate)
# Se você quiser incorporar o certificado e a chave no formato base64 no arquivo .kube/config, siga as etapas abaixo:
#
cp ~/.kube/config{,.kind}

export base64_cert=$(base64 -w 0 <<< $(cat estagiario.crt))
export base64_key=$(base64 -w 0 <<< $(cat estagiario.key))

kubectl config set-credentials estagiario --client-certificate=/tmp/estagiario.crt --client-key=/tmp/estagiario.key

sed -i "s/client-certificate: \/tmp\/estagiario.crt/client-certificate-data: ${base64_cert}/" ~/.kube/config
sed -i "s/client-key: \/tmp\/estagiario.key/client-key-data: ${base64_key}/" ~/.kube/config
```

[Menu](#-menu)

# 🚀 Criar objeto - RBAC / Configurar autorização

```bash

#************* Configurando a autorização para o estagiário ****************************
#
https://kubernetes.io/docs/reference/access-authn-authz/rbac/
https://kubernetes.io/docs/reference/access-authn-authz/rbac/#user-facing-roles
https://kubernetes.io/docs/reference/access-authn-authz/rbac/#clusterrole-example

# Quais recursos existem?
k api-resources
NAME                                SHORTNAMES                        APIVERSION                        NAMESPACED   KIND
bindings                                                              v1                                true         Binding
componentstatuses                   cs                                v1                                false        ComponentStatus
configmaps                          cm                                v1                                true         ConfigMap
endpoints                           ep                                v1                                true         Endpoints
events                              ev                                v1                                true         Event
limitranges                         limits                            v1                                true         LimitRange
namespaces                          ns                                v1                                false        Namespace
...
...
...

# Todos os recursos com namespace listados aqui podem ser usados em uma Role.
k api-resources | grep true

# Listar todos os recursos com namespace
k api-resources --namespaced

# Voltar ao contexto privilegiado
k config use-context kind-prgs
Switched to context "kind-prgs".

# Quais funções de cluster existem?
k get clusterrole
NAME                                                                   CREATED AT
admin                                                                  2026-05-14T13:28:04Z
argo-cd-argocd-application-controller                                  2026-05-14T13:34:17Z
argo-cd-argocd-notifications-controller                                2026-05-14T13:34:17Z
argo-cd-argocd-server                                                  2026-05-14T13:34:17Z
cluster-admin                                                          2026-05-14T13:28:04Z
edit                                                                   2026-05-14T13:28:04Z
kindnet                                                                2026-05-14T13:28:07Z
kubeadm:get-nodes                                                      2026-05-14T13:28:05Z
...
...
...

# Se eu conceder permissão no nível do cluster, estarei concedendo permissão em todos os namespaces.

cat <<EOF | kubectl apply -f -
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: estagiario-ro
rules:
- apiGroups: [""]
  resources: ["nodes"]
  verbs: ["list"]
EOF

k get clusterrole estagiario-ro
NAME            CREATED AT
estagiario-ro   2026-05-14T14:09:20Z

# Voltar ao contexto do estagiário
k config use-context estagiario
Switched to context "estagiario".

# Teste...
# Ainda está recebendo erros?
k get pods -A
Error from server (Forbidden): pods is forbidden: User "estagiario" cannot list resource "pods" in API group "" at the cluster scope


# Por que isso continua dando erro?
👉 Criamos apenas o ClusterRole; agora precisamos da vinculação para conceder a ação (list) aos Nodes (e aos Pods, que nunca receberam essa autorização).


# Voltar ao contexto privilegiado
k config use-context kind-prgs
Switched to context "kind-prgs".

cat <<EOF | kubectl apply -f -
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: estagiario-ro
subjects:
- kind: User
  name: estagiario
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: estagiario-ro
  apiGroup: rbac.authorization.k8s.io
EOF

k get clusterrolebindings estagiario-ro
NAME            ROLE                        AGE
estagiario-ro   ClusterRole/estagiario-ro   39s

# Voltar ao contexto do estagiário
k config use-context estagiario
Switched to context "estagiario".

k config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         estagiario                    kind-prgs    estagiario         default
          kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# Listar os nós
k get nodes
NAME                 STATUS   ROLES           AGE   VERSION
prgs-control-plane   Ready    control-plane   46m   v1.34.0

# Posso listar os Pods?
# Consigo listar Nodes, mas não tenho permissão para Pods.
k get pods -A
Error from server (Forbidden): pods is forbidden: User "estagiario" cannot list resource "pods" in API group "" at the cluster scope

# Voltar ao contexto privilegiado
k config use-context kind-prgs
Switched to context "kind-prgs".

k config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
          estagiario                    kind-prgs    estagiario         default
*         kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# Existe um ClusterRole integrado chamado "view", que concede permissão de leitura à maioria dos objetos no cluster
# Isso não concede acesso a Secrets (consulte a documentação)

cat <<EOF | kubectl apply -f -
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: estagiario-ro
subjects:
- kind: User
  name: estagiario
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: view
  apiGroup: rbac.authorization.k8s.io
EOF

# Não é possível alterar o roleRef de um ClusterRoleBinding existente.
The ClusterRoleBinding "estagiario-ro" is invalid: roleRef: Invalid value: {"APIGroup":"rbac.authorization.k8s.io","Kind":"ClusterRole","Name":"view"}: cannot change roleRef

# Excluir o ClusterRoleBinding
k get clusterrolebindings estagiario-ro
k delete clusterrolebindings estagiario-ro

✅ Reapply the manifest

# Alternar para o contexto do estagiário
k config use-context estagiario
Switched to context "estagiario".

kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         estagiario                    kind-prgs    estagiario         default
          kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# Teste novamente
✅ This ClusterRole ( view ) cannot see the nodes.
✅ This RBAC configuration does not allow us to list nodes

k get nodes
Error from server (Forbidden): nodes is forbidden: User "estagiario" cannot list resource "nodes" in API group "" at the cluster scope

# Consigo listar todos os Pods
k get pods -A
NAMESPACE            NAME                                                        READY   STATUS    RESTARTS   AGE
argocd               argo-cd-argocd-application-controller-0                     1/1     Running   0          47m
argocd               argo-cd-argocd-applicationset-controller-65f795bdf4-c7tc5   1/1     Running   0          47m
argocd               argo-cd-argocd-dex-server-76c9c5f56b-22rfq                  1/1     Running   0          47m
argocd               argo-cd-argocd-notifications-controller-7d746d6f96-dj8q5    1/1     Running   0          47m
argocd               argo-cd-argocd-redis-9c859c655-f6sqt                        1/1     Running   0          47m
argocd               argo-cd-argocd-repo-server-6d9f79976f-rfb52                 1/1     Running   0          47m
argocd               argo-cd-argocd-server-66b994c4fd-696cv                      1/1     Running   0          47m
argocd               gateway-nginx-7b76ff4574-b66r5                              1/1     Running   0          47m
kube-system          coredns-66bc5c9577-8wvsv                                    1/1     Running   0          54m
kube-system          coredns-66bc5c9577-pt4fh                                    1/1     Running   0          54m
kube-system          etcd-prgs-control-plane                                     1/1     Running   0          54m
kube-system          kindnet-mmlt7                                               1/1     Running   0          54m
kube-system          kube-apiserver-prgs-control-plane                           1/1     Running   0          54m
kube-system          kube-controller-manager-prgs-control-plane                  1/1     Running   0          54m
kube-system          kube-proxy-j4t4v                                            1/1     Running   0          54m
kube-system          kube-scheduler-prgs-control-plane                           1/1     Running   0          54m
kube-system          metrics-server-fcf6b4bd6-hpwvw                              1/1     Running   0          52m
local-path-storage   local-path-provisioner-7b8c8ddbd6-2llx5                     1/1     Running   0          54m
metallb-system       metallb-controller-765c495b75-6t24q                         1/1     Running   0          53m
metallb-system       metallb-speaker-7zzvt                                       4/4     Running   0          53m
nginx-gateway        ngf-nginx-gateway-fabric-76fc67668f-b8g7w                   1/1     Running   0          51m


# Se você tentar excluir...
# Sem permissão.
k delete pod -n nginx-gateway ngf-nginx-gateway-fabric-76fc67668f-b8g7w
Error from server (Forbidden): pods "ngf-nginx-gateway-fabric-76fc67668f-b8g7w" is forbidden: User "estagiario" cannot delete resource "pods" in API group "" in the namespace "nginx-gateway
```

[Menu](#-menu)

# 🚀 Criar objeto - RBAC / Role ServiceAccount + RoleBindings

```bash

# O RBAC é o mecanismo padrão para definir e aplicar permissões dentro de um cluster, garantindo que usuários e processos possam realizar apenas as ações para as quais estão explicitamente autorizados.
#
# O grupo de APIs rbac.authorization.k8s.io/v1 inclui quatro recursos estáveis:

• Role
# Define um conjunto de permissões (como acesso de leitura ou gravação) que se aplicam aos recursos dentro de um namespace específico.

• ClusterRole
# Semelhante a uma Role, mas as permissões se aplicam a todo o cluster, não se limitando a um único namespace.

• RoleBinding
# Conceda as permissões definidas em uma função (Role) a um usuário, grupo ou conta de serviço (ServiceAccount) dentro de um namespace específico.

• ClusterRoleBinding
# Conceda as permissões definidas em uma ClusterRole a um usuário, grupo ou ServiceAccount em todo o cluster.

# Implementar Roles e uma ServiceAccount
# Um cenário em que nenhum usuário é utilizado para autenticação: o RBAC se aplica aos Pods em execução no cluster.
#
# Criar uma conta de serviço
#

# É um recurso com namespace
k api-resources | grep sa
serviceaccounts                     sa                                v1                                true         ServiceAccount

k create sa kubectl-sa --dry-run=client -o yaml
k create sa kubectl-sa

# Verificar
k get sa
NAME      SECRETS   AGE
default      0         8m18s
kubectl-sa   0         14s

# Criar um Pod com a ServiceAccount
k neat <<< $(k run --image bitnami/kubectl kubectl --dry-run=client -o yaml)

cat <<EOF | kubectl apply -f -
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: kubectl
  name: kubectl
spec:
  serviceAccountName: kubectl-sa
  containers:
  - image: bitnami/kubectl
    name: kubectl
    command: [ "/bin/sh", "-c", "--" ]
    args: [ "echo 'Running....'; sleep 40;" ]
EOF

# Conecte-se ao Pod e execute os comandos do kubectl
k exec -it kubectl -- bash

I have no name! [ / ]$ kubectl get pods
Error from server (Forbidden): pods is forbidden: User "system:serviceaccount:default:kubectl-sa" cannot list resource "pods" in API group "" in the namespace "default"

I have no name! [ / ]$ kubectl get nodes
Error from server (Forbidden): nodes is forbidden: User "system:serviceaccount:default:kubectl-sa" cannot list resource "nodes" in API group "" at the cluster scope

I have no name! [ / ]$ ls /var/run/secrets/kubernetes.io/serviceaccount/token
I have no name! [ / ]$ cat /var/run/secrets/kubernetes.io/serviceaccount/token
ZMOIdLaU3Gm0VcXZdInXJHvP9xGx4JhKWSbWerbFBwt1Um_G8OsEsNBtBeMa28lrWxx7nDo8c98IzHAgug6xeQwI.....

#********************************** Criar a Role *********************************
# Como o Pod se autentica? Com o token do ServiceAccount montado acima.
#
# Agora preciso criar uma função (Role) (com acesso a apenas um único namespace)
# Observação: para restringir o acesso a um namespace, a Role deve ser criada nesse namespace.

k get ns
NAME                 STATUS   AGE
argocd               Active   17m
default              Active   24m
kube-node-lease      Active   24m
kube-public          Active   24m
kube-system          Active   24m
local-path-storage   Active   24m
metallb-system       Active   23m
nginx-gateway        Active   20m

# Se você deseja conceder permissões a Pods em um determinado namespace (por exemplo, kube-system),
# crie uma Role e uma RoleBinding nesse namespace.

# Verifique as funções (Roles) existentes.
k get role -A
NAMESPACE            NAME                                             CREATED AT
argocd               argo-cd-argocd-application-controller            2026-05-15T09:09:47Z
argocd               argo-cd-argocd-applicationset-controller         2026-05-15T09:09:47Z
argocd               argo-cd-argocd-dex-server                        2026-05-15T09:09:47Z
argocd               argo-cd-argocd-notifications-controller          2026-05-15T09:09:47Z
argocd               argo-cd-argocd-redis-secret-init                 2026-05-15T09:05:53Z
argocd               argo-cd-argocd-repo-server                       2026-05-15T09:09:47Z
argocd               argo-cd-argocd-server                            2026-05-15T09:09:47Z
kube-public          kubeadm:bootstrap-signer-clusterinfo             2026-05-15T08:58:47Z
kube-public          system:controller:bootstrap-signer               2026-05-15T08:58:47Z
kube-system          extension-apiserver-authentication-reader        2026-05-15T08:58:47Z
kube-system          kube-proxy                                       2026-05-15T08:58:48Z
kube-system          kubeadm:kubelet-config                           2026-05-15T08:58:47Z
kube-system          kubeadm:nodes-kubeadm-config                     2026-05-15T08:58:47Z
kube-system          system::leader-locking-kube-controller-manager   2026-05-15T08:58:47Z
kube-system          system::leader-locking-kube-scheduler            2026-05-15T08:58:47Z
kube-system          system:controller:bootstrap-signer               2026-05-15T08:58:47Z
kube-system          system:controller:cloud-provider                 2026-05-15T08:58:47Z
kube-system          system:controller:token-cleaner                  2026-05-15T08:58:47Z
local-path-storage   local-path-provisioner-role                      2026-05-15T08:58:50Z
metallb-system       metallb-controller                               2026-05-15T08:59:08Z
metallb-system       metallb-pod-lister                               2026-05-15T08:59:08Z
nginx-gateway        ngf-nginx-gateway-fabric-cert-generator          2026-05-15T09:02:35Z


# Crie a função (Role) no namespace (kube-system)
cat <<EOF | k apply -f -
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: prgs:kubectl-role
  namespace: kube-system
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["list"]
EOF

k get role -n kube-system prgs:kubectl-role
NAME                CREATED AT
prgs:kubectl-role   2026-05-15T09:26:29Z

#**************************** Criar o RoleBinding *********************************
#
# Observação:
# Cada sujeito deve incluir o namespace no qual está localizado.
subjects:
- kind: ServiceAccount
  name: kubectl-sa      # Name of the service account
  namespace: default    # Namespace where this SA lives


cat <<EOF | k apply -f -
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: prgs:kubectl-rolebinding
  namespace: kube-system
subjects:
- kind: ServiceAccount
  name: kubectl-sa
  namespace: default
roleRef:
  kind: Role
  name: prgs:kubectl-role
  apiGroup: rbac.authorization.k8s.io
EOF

k get rolebinding -n kube-system prgs:kubectl-rolebinding
NAME                       ROLE                     AGE
prgs:kubectl-rolebinding   Role/prgs:kubectl-role   35s

#******************************** Teste o acesso ************************************
#
cat <<EOF | k apply -f -
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: kubectl
  name: kubectl
spec:
  serviceAccountName: kubectl-sa
  containers:
  - image: bitnami/kubectl
    name: kubectl
    command: [ "/bin/sh", "-c", "--" ]
    args: [ "echo 'Running....'; sleep 40;" ]
EOF

k exec -it kubectl -- bash
I have no name! [ / ]$ kubectl get pods -n kube-system
NAME                                         READY   STATUS    RESTARTS   AGE
coredns-66bc5c9577-44xks                     1/1     Running   0          21m
coredns-66bc5c9577-tks9c                     1/1     Running   0          21m
etcd-prgs-control-plane                      1/1     Running   0          21m
kindnet-r572p                                1/1     Running   0          21m
kube-apiserver-prgs-control-plane            1/1     Running   0          21m
kube-controller-manager-prgs-control-plane   1/1     Running   0          21m
kube-proxy-xlh8z                             1/1     Running   0          21m
kube-scheduler-prgs-control-plane            1/1     Running   0          21m
metrics-server-fcf6b4bd6-wtnzq               1/1     Running   0          20m


I have no name! [ / ]$ kubectl get pods -A
Error from server (Forbidden): pods is forbidden: User "system:serviceaccount:default:kubectl-sa" cannot list resource "pods" in API group "" at the cluster scope

#********************************* E quanto aos Jobs? *************************************
#

I have no name! [ / ]$ kubectl get jobs -n kube-system
Error from server (Forbidden): jobs.batch is forbidden: User "system:serviceaccount:default:kubectl-sa" cannot list resource "jobs" in API group "batch" in the namespace "kube-system"

cat <<EOF | k apply -f -
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: prgs:kubectl-role
  namespace: kube-system
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["list"]
- apiGroups: ["batch"]
  resources: ["jobs"]
  verbs: ["list"]
EOF

I have no name! [ / ]$ kubectl get jobs -n kube-system
No resources found in kube-system namespace.

#********************************* Usando a linha de comando ********************************
#

k create sa headlamp-admin

k create clusterrolebinding headlamp-admin \
--serviceaccount=default:headlamp-admin --clusterrole=cluster-admin

k create token headlamp-admin

```

[Menu](#-menu)

# 🚀 Criar objeto - Rótulos de afinidade / seletor de nós

```bash
#
# nodeSelector é uma regra que restringe em quais nós de worker do Kubernetes um Pod pode ser agendado.
#
# Quando uma carga de trabalho (como um Pod, Deployment, DaemonSet ou StatefulSet) é criada, a solicitação é enviada ao kube-apiserver, que armazena o objeto no etcd.
#
# Em seguida, o kube-scheduler localiza um Pod sem um nó atribuído (Pending) e avalia em qual nó ele pode ser executado.
#
# Durante essa análise, o agendador (scheduler) leva em consideração vários critérios definidos no YAML e no cluster, tais como:

👉 nodeSelector
👉 nodeAffinity
👉 taints e tolerations
👉 recursos disponíveis no nó (CPU, memória)
👉 políticas de agendamento

# Após escolher o nó mais adequado, o scheduler vincula o Pod a esse nó.
#
# (O ReplicaSet, ou outro controlador, como StatefulSet ou DaemonSet, é o que cria os Pods inicialmente.)
# O kubelet no nó selecionado então inicia os contêineres.
#

k get pods -n kube-system kube-scheduler-master01
NAME                      READY   STATUS    RESTARTS      AGE
kube-scheduler-master01   1/1     Running   0            3h23m

# Listar todos os rótulos definidos nos nós.
kubectl get nodes --show-labels | tr ',' '\n'
NAME       STATUS   ROLES           AGE   VERSION   LABELS
master01   Ready    control-plane   89d   v1.35.5   beta.kubernetes.io/arch=amd64
beta.kubernetes.io/os=linux
kubernetes.io/arch=amd64
kubernetes.io/hostname=master01
kubernetes.io/os=linux
node-role.kubernetes.io/control-plane=
node.kubernetes.io/exclude-from-external-load-balancers=
worker01   Ready    worker          89d   v1.35.5   beta.kubernetes.io/arch=amd64
beta.kubernetes.io/os=linux
kubernetes.io/arch=amd64
kubernetes.io/hostname=worker01
kubernetes.io/os=linux
node-role.kubernetes.io/worker=

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: postgres
  name: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      nodeSelector:
        prgs/postgres: "true"
      containers:
      - image: nginx
        name: postgres
EOF

#
k get pods postgres-64f4bd66b8-tgnwj
NAME                        READY   STATUS    RESTARTS   AGE
postgres-64f4bd66b8-tgnwj   0/1     Pending   0          19s

# O status ficará como Pending, pois nenhum nó possui essa etiqueta.
#
# Adicione o rótulo
#
kubectl label node worker01 prgs/postgres=true

# Listar todos os Pods após adicionar o rótulo.
k get pods
NAME                          READY   STATUS              RESTARTS      AGE
nginx-0                       1/1     Running             1 (25m ago)   3h11m
nginx-1                       1/1     Running             1 (25m ago)   3h5m
nginx-paulo-78455bbb4-82vkz   1/1     Running             1 (25m ago)   3h14m
postgres-64f4bd66b8-tgnwj     0/1     ContainerCreating   0             8m54s
```

[Menu](#-menu)

# 🚀 Criar objeto - Afinidade / Afinidade de nó

```bash

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/

# Afinidade de Node => mais flexível!!!
#
# As regras de afinidade de Nodes concentram-se nos rótulos atribuídos aos nós.
# Essa abordagem permite que você tenha controle direto sobre onde os Pods são
# agendados, com base nas características ou funções dos próprios nós.
#
# Usado quando desejo que os Pods sejam executados (ou prefiro que sejam executados) em determinados workers.
#
# Ao contrário da afinidade de Pod, ela não exige que o scheduler verifique outros Pods no cluster, o que
# a torna mais eficiente e menos propensa a causar problemas de desempenho, mesmo em clusters muito
# grandes.
#

• Em: O valor do rótulo deve constar em uma lista especificada (por exemplo, a região é us-east).

• NotIn: O valor do rótulo não deve constar em uma lista especificada.

• Existe: A chave do rótulo deve existir no nó.

• DoesNotExist: A chave do rótulo não deve existir no nó.

# Assim como a afinidade de Pod, as regras de afinidade de nó podem ser obrigatórias ou preferenciais, dependendo do grau de rigor com que você deseja aplicá-las:

• Regras obrigatórias: requiredDuringSchedulingIgnoredDuringExecution

# O Pod só será agendado em um nó que atenda à regra.
# Se nenhum nó corresponder, o Pod permanece como Pending.
# Uma vez agendado, o Pod continua em execução mesmo que as etiquetas do nó sejam alteradas posteriormente (por exemplo, se uma etiqueta obrigatória for removida).

• Regras obrigatórias: requiredDuringSchedulingRequiredDuringExecution (planejado, ainda não implementado)
# Isso aplicaria a regra durante o agendamento e expulsaria o Pod caso os rótulos do
# nó não atendessem mais à condição após o agendamento.

• Regras preferenciais: preferredDuringSchedulingIgnoredDuringExecution
# O scheduler prioriza os nós que atendem à regra, mas agendará o Pod em outro nó caso não seja
# encontrada nenhuma correspondência. Trata-se de uma regra "soft", que oferece flexibilidade quando
# os nós ideais não estão disponíveis.

#*********** Affinity – Comportamento semelhante ao do nodeSelector **********************
#
# NOTAS:
#
# O valor do peso (variando de 1 a 100) determina em que medida o agendador (scheduler) deve
# priorizar a correspondência de nós em relação a outras preferências que possam estar definidas.
# Neste exemplo, o peso está definido como 1, portanto, a preferência é relativamente fraca.

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: postgres
  name: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: prgs/postgres
                operator: In
                values:
                - uma-label-inexistente
                - quick
                - fast
      containers:
      - image: nginx
        name: postgres
EOF

k get pods -A
NAME                          READY   STATUS    RESTARTS      AGE
nginx-0                       1/1     Running   1 (34m ago)   3h19m
nginx-1                       1/1     Running   1 (34m ago)   3h14m
nginx-paulo-78455bbb4-82vkz   1/1     Running   1 (34m ago)   3h23m
postgres-5b48bf944f-f5xl9     0/1     Pending   0             1s

# NOTA: mesmo comportamento que o nodeSelector
k describe pod postgres-5b48bf944f-f5xl9

Conditions:
  Type           Status
  PodScheduled   False
Volumes:
  kube-api-access-vkhw9:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason            Age   From               Message
  ----     ------            ----  ----               -------
  Warning  FailedScheduling  28s   default-scheduler  0/2 nodes are available: 1 node(s) didn't match Pod's node affinity/selector, 1 node(s) had untolerated taint(s). no new claims to deallocate, preemption: 0/2 nodes are available: 2 Preemption is not helpful for scheduling.

#****************** Affinity — Tente agendar no Node correto ***********************
#
# Tenta agendar o Pod em um nó que tenha o rótulo "prgs/postgres"; se nenhum corresponder, ele o agenda em qualquer outro nó

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: postgres
  name: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      affinity:
        nodeAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 1
            preference:
              matchExpressions:
              - key: prgs/postgres
                operator: In
                values:
                - uma-label-inexistente
      containers:
      - image: nginx
        name: postgres
EOF

# - weight: 1
#  preference:
#
# Como se trata de uma lista, o peso define qual preferência tem maior peso na escolha de um nó.
#
# No nodeAffinity, o peso é usado para classificar as preferências do scheduler
# preferred → preferência, não obrigação

cat <<EOF | kaf -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: nginx
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      affinity:
        nodeAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 5
            preference:
              matchExpressions:
              - key: prgs/apps
                operator: In
                values:
                - "true"
          - weight: 6
            preference:
              matchExpressions:
              - key: prgs/postgres
                operator: In
                values:
                - "true"
      containers:
      - image: nginx
        name: nginx
EOF

```

[Menu](#-menu)

# 🚀 Criar objeto - Afinidade / Afinidade de pod

```bash

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#an-example-of-a-pod-that-uses-pod-affinity

#
# A afinidade de Pod é uma regra usada para controlar a proximidade entre os Pods em execução.
#
# Faz com que os Pods sejam agendados próximos a outros Pods com rótulos específicos (por exemplo, para reduzir a latência entre serviços).
#
# É amplamente utilizado para:
# - distribuição de carga
# Consulte a documentação, pois a sintaxe é complicada, e verifique bem os rótulos, pois eles são fundamentais para que tudo funcione.
#
# Vamos implantar o Postgres no worker do Postgres; quero que o Pod do front-end fique no mesmo worker.

# Adicione o rótulo do nó usado pelo banco de dados
#
kubectl label node worker01 prgs/postgres=true

# Criar o Deployment
# Seu rótulo de Pod (app=database) será usado pelo podAffinity do front-end

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: database
  name: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: database
  template:
    metadata:
      labels:
        app: database
    spec:
      nodeSelector:
        prgs/postgres: "true"
      containers:
      - image: nginx
        name: postgres
EOF

# Listar os rótulos deste Pod
pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}' | grep '^postgres-')

k get pod $pod --show-labels
NAME                        READY   STATUS    RESTARTS   AGE   LABELS
postgres-684cb45d6-hbwth   1/1     Running   0          6s    app=database,pod-template-hash=684cb45d6

# Quero que o aplicativo seja executado próximo ao banco de dados, no mesmo worker.
#
# Verifique em qual nó está sendo executado o Pod rotulado como app=database
k get pods -l app=database -o wide

# Deployment com podAffinity:
# agendar em um nó (topologyKey: kubernetes.io/hostname) que já execute um Pod com a etiqueta app=database
#
cat <<EOF | kaf -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: frontend
  name: frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      affinity:
        podAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - database
            topologyKey: kubernetes.io/hostname
      containers:
      - image: nginx
        name: frontend
EOF

k get pods
NAME                       READY   STATUS    RESTARTS   AGE
frontend-58fd97f655-bqfgd  1/1     Running   0          13s
postgres-684cb45d6-hbwth   1/1     Running   0          53s
```

[Menu](#-menu)

# 🚀 Criar objeto - Afinidade / PodAntiAffinity

```bash
#****************** Afinidade — Front-end em execução em outro Node  ***********************
#
# Impede que os Pods sejam agendados no mesmo nó que outros Pods com rótulos
# específicos (por exemplo, para distribuir réplicas a fim de garantir alta
# disponibilidade).
#
# Como não tenho outro worker, vou remover o taint que impede
# Impede que os Pods sejam agendados no nó do control plane.

kubectl taint nodes master01 node-role.kubernetes.io/control-plane:NoSchedule-

#
# O que isso significa...
# O Pod NÃO deve ser executado no mesmo domínio de topologia (topologyKey: prgs/postgres) que um Pod com a etiqueta app=database
# A topologyKey NÃO é um valor arbitrário.
# É necessário referenciar um rótulo existente nos nós, e todos os nós envolvidos devem possuir esse rótulo.
#
# A topologyKey utiliza apenas a chave de rótulo do nó.
#
# Ele procura:
# Pods com app=database
#
# e, em seguida, usa a topologyKey para descobrir em qual “domínio/topologia” esse Pod está.

# É amplamente utilizado para:
# - alta disponibilidade
# - evitando um único ponto de falha

# O kube-scheduler examina os rótulos dos Pods já em execução nos nós e usa regras de afinidade
# para decidir onde colocar novos Pods. As regras utilizam operadores para comparar os rótulos
# dos Pod:

• Em: O valor do rótulo deve constar em uma lista especificada (por exemplo, app: frontend).

• NotIn: O valor do rótulo não deve constar em uma lista especificada.

• Existe: A chave do rótulo deve existir no Pod.

• DoesNotExist: A chave do rótulo não deve existir no Pod.

requiredDuringSchedulingIgnoredDuringExecution
# Ao usar requiredDuringSchedulingIgnoredDuringExecution, o scheduler só colocará o Pod em um nó se a condição for atendida.
# Se a condição se tornar falsa posteriormente, o Pod continua em execução. Isso é considerado um requisito estrito.

preferredDuringSchedulingIgnoredDuringExecution
# Ao usar preferredDuringSchedulingIgnoredDuringExecution, o agendador (scheduler) tentará colocar o Pod
# em um nó que atenda à condição, mas, caso não existam nós adequados, ele ainda assim agendará o Pod em
# outro local.
# Isso expressa uma preferência, e não uma exigência.
# Se o rótulo for removido posteriormente do Pod correspondente, o novo Pod continuará em execução;
# a regra se aplica apenas durante o agendamento.

podAffinity
# Usando o podAffinity, você pode orientar o scheduler a posicionar os Pods próximos uns dos outros (por exemplo, todos os Pods de aplicativos web próximos à sua camada de cache).

podAntiAffinity
# Usando o podAntiAffinity, você pode garantir a separação.
# As regras de anti-afinidade de Pod ajudam a distribuir os Pods pelos nós, evitando a colocação em
# locais onde outros Pods específicos já estejam em execução. Isso é especialmente útil para melhorar a
# tolerância a falhas;
# por exemplo, garantindo que várias réplicas do mesmo aplicativo não fiquem todas no mesmo nó, a fim de
# reduzir o risco de falha simultânea.


# Ex.:
#
cat <<EOF | kaf -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: frontend
  name: frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      affinity:
        podAntiAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - database
            topologyKey: prgs/postgres
      containers:
      - image: nginx
        name: frontend
EOF


k get pod -o wide
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE       NOMINATED NODE   READINESS GATES
backend-58fd97f655-bqfgd    1/1     Running   0          13m   10.244.1.163   worker01   <none>           <none>
frontend-67c8c6b765-rvg4s   1/1     Running   0          80s   10.244.0.50    master01   <none>           <none>
postgres-684cb45d6-hbwth    1/1     Running   0          13m   10.244.1.162   worker01   <none>           <none>
```

[Menu](#-menu)

# 🚀 Criar objeto - Afinidade/Tolerations

```bash
| Type             | Behavior                                         |
| ---------------- | ------------------------------------------------ |
| NoSchedule       | New Pods are not scheduled                       |
| PreferNoSchedule | Avoided, but Pods can still be scheduled         |
| NoExecute        | Also evicts running Pods that don't tolerate it  |

# Certifique-se de que as cargas de trabalho NÃO sejam agendadas nos nós do plano de controle:
# nenhum Pod será agendado no control plane, a menos que tenha uma toleration
# correspondente.

k taint nodes master01 node-role.kubernetes.io/control-plane=:NoSchedule
k describe node master01 | grep Taint

# O que é uma toleration?
# Declarado no manifesto, permite que o Pod seja agendado, por exemplo, no control plane,
# mesmo que o nó tenha um taint

tolerations:
- key: "node-role.kubernetes.io/control-plane"
  operator: "Exists"
  effect: "NoSchedule"


# E se meu taint for "NoExecute"?
# O efeito NoExecute faz duas coisas:
# Impede que novos Pods sejam agendados
# Exclui os Pods que já estão em execução e não toleram o taint

👉 Um Pod que tolera isso (sem tolerationSeconds):

# Pode ser agendado
# Não será removido
# Executa-se indefinidamente

| Taint      | With toleration   | Without toleration      | With tolerationSeconds   |
| ---------- | ----------------- | ----------------------- | ------------------------ |
| NoSchedule | Can be scheduled  | Not scheduled           | N/A (NoExecute only)     |
| NoExecute  | Scheduled + stays | Not scheduled + evicted | Stays, evicted after N s |

# Defina no manifesto onde as cargas de trabalho podem ser executadas.
# Como os workers possuem um rótulo de worker, os Pods só serão agendados nos workers.
#
nodeSelector:
  node-role.kubernetes.io/worker: ""


kubectl patch daemonset xxx -p '
spec:
  template:
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: node-role.kubernetes.io/worker
                operator: Exists
'


# Restaurar o taint padrão, para que os Pods não possam ser agendados no control plane
kubectl taint nodes master01 node-role.kubernetes.io/control-plane:NoSchedule

# Na prática, para garantir que o front-end não seja executado junto com os Pods do banco de dados, posso aplicar a anti-afinidade.

cat <<EOF | kaf -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: frontend
  name: frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      tolerations:
      - key: "node-role.kubernetes.io/control-plane"
        operator: "Exists"
        effect: "NoSchedule"
      affinity:
        podAntiAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - database
            topologyKey: prgs/postgres
      containers:
      - image: nginx
        name: frontend
EOF

# Listar todos os Pods
k get pod -o wide
NAME                       READY   STATUS    RESTARTS   AGE   IP             NODE       NOMINATED NODE   READINESS GATES
backend-58fd97f655-bqfgd   1/1     Running   0          19m   10.244.1.163   worker01   <none>           <none>
frontend-d646846c6-9jczm   1/1     Running   0          8s    10.244.0.51    master01   <none>           <none>
postgres-684cb45d6-hbwth   1/1     Running   0          20m   10.244.1.162   worker01   <none>           <none>

# As Tolerations são definidas no campo tolerations da especificação de um Pod, por exemplo:

apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  tolerations:
  - key: "server"
    operator: "Equal"
    value: "ap-east"
    effect: "NoExecute"
    tolerationSeconds: 3600

# O Pod pode tolerar o taint server=ap-east:NoExecute.

# Como tolerationSeconds está definido como 3600, o Pod permanecerá em execução por uma hora após o nó ter sido tainted.
# Assim que esse tempo expirar, o Pod será removido se o taint ainda estiver presente.

# Se o nó tiver outras taints, o Pod precisa de tolerations adicionais para corresponder a essas taints e poder ser agendado.

# Exemplo:

k get nodes
NAME                 STATUS   ROLES           AGE   VERSION
prgs-control-plane   Ready    control-plane   10m   v1.34.0
prgs-worker          Ready    worker-apps     10m   v1.34.0

# Remover a taint
k taint nodes prgs-control-plane node-role.kubernetes.io/control-plane:NoSchedule-
k describe node prgs-control-plane | grep Taint

# Adicionar a taint
k taint nodes prgs-control-plane node-role.kubernetes.io/control-plane=:NoSchedule
k describe node prgs-control-plane | grep Taint


cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: taint-deployment
spec:
  replicas: 4
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:1.20.1
        ports:
        - containerPort: 80
EOF

# Verificar
k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP            NODE
taint-deployment-5f47cf5b7c-2m6h9   1/1     Running   0          41s   10.244.1.9    prgs-worker
taint-deployment-5f47cf5b7c-46bqc   1/1     Running   0          41s   10.244.1.11   prgs-worker
taint-deployment-5f47cf5b7c-55vwk   1/1     Running   0          41s   10.244.1.12   prgs-worker
taint-deployment-5f47cf5b7c-p4878   1/1     Running   0          41s   10.244.1.10   prgs-worker

k delete deployment taint-deployment

# Aplicar um taint no worker
k taint nodes prgs-worker bubba=value:PreferNoSchedule

k describe node prgs-worker | grep Taint

| Effect             | Action                                                 |
| ------------------ | -------------------------------------------------------|
| NoSchedule         | Does not schedule new Pods without a toleration        |
| PreferNoSchedule   | Tries to avoid the node but may use it if necessary    |
| NoExecute          | Does not schedule new Pods and may evict existing Pods |


#***************************** PreferNoSchedule *******************************

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: taint-deployment
spec:
  replicas: 4
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:1.20.1
        ports:
        - containerPort: 80
EOF

# Verificar
k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP            NODE
taint-deployment-5f47cf5b7c-mwpwg   1/1     Running   0          7s    10.244.1.20   prgs-worker
taint-deployment-5f47cf5b7c-sq26h   1/1     Running   0          7s    10.244.1.19   prgs-worker
taint-deployment-5f47cf5b7c-sxkv2   1/1     Running   0          7s    10.244.1.17   prgs-worker
taint-deployment-5f47cf5b7c-t7wvk   1/1     Running   0          7s    10.244.1.18   prgs-worker

k taint nodes prgs-worker bubba=value:PreferNoSchedule-
k delete deployment taint-deployment

#********************************** NoSchedule *******************************

# Remover a taint do control plane
k taint nodes prgs-control-plane node-role.kubernetes.io/control-plane:NoSchedule-

# Aplicar um taint no worker
k taint nodes prgs-worker bubba=value:NoSchedule

k describe node prgs-worker | grep Taint

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: taint-deployment
spec:
  replicas: 4
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:1.20.1
        ports:
        - containerPort: 80
EOF


# Os Pods são agendados no control plane (não há taint ali no momento; o worker está com NoSchedule).
#
# Verificar
k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP       NODE
taint-deployment-5f47cf5b7c-hhzbg   1/1     Running   0          55s   10.244.0.7   prgs-control-plane
taint-deployment-5f47cf5b7c-rw7gd   1/1     Running   0          55s   10.244.0.5   prgs-control-plane
taint-deployment-5f47cf5b7c-s5678   1/1     Running   0          55s   10.244.0.6   prgs-control-plane
taint-deployment-5f47cf5b7c-smn7n   1/1     Running   0          55s   10.244.0.8   prgs-control-plane

k taint nodes prgs-worker bubba=value:NoSchedule-
k delete deployment taint-deployment

#************************* NoExecute com toleration *************************

# Aplicar um taint no control plane
k taint nodes prgs-control-plane node-role.kubernetes.io/control-plane:NoSchedule
k taint nodes prgs-worker bubba=value:NoExecute

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: taint-deployment
spec:
  replicas: 4
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:1.20.1
        ports:
        - containerPort: 80
EOF

# O control plane não aceita novos Pods (NoSchedule).
#
# O worker aceita apenas Pods que tenham uma toleration correspondente no manifesto.
#
# Verificar
k get po
NAME                                READY   STATUS    RESTARTS   AGE
taint-deployment-5f47cf5b7c-gkls8   0/1     Pending   0          30s
taint-deployment-5f47cf5b7c-m4sgj   0/1     Pending   0          30s
taint-deployment-5f47cf5b7c-mpd96   0/1     Pending   0          30s
taint-deployment-5f47cf5b7c-vm42h   0/1     Pending   0          30s

# Reaplique o Deployment
#
cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: taint-deployment
spec:
  replicas: 4
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      tolerations:
      - key: "bubba"
        operator: "Equal"
        value: "value"
        effect: "NoExecute"
      containers:
      - name: nginx
        image: nginx:1.20.1
        ports:
        - containerPort: 80
EOF

k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP            NODE
taint-deployment-64c85c8cb7-27p2n   1/1     Running   0          10s   10.244.1.26   prgs-worker
taint-deployment-64c85c8cb7-5vnks   1/1     Running   0          9s    10.244.1.28   prgs-worker
taint-deployment-64c85c8cb7-msd55   1/1     Running   0          9s    10.244.1.27   prgs-worker
taint-deployment-64c85c8cb7-zwwtx   1/1     Running   0          11s   10.244.1.25   prgs-worker


# Perguntas


# Qual das opções a seguir descreve melhor a etapa de filtragem no processo de agendamento?
A: Eliminating nodes that cannot meet the Pod’s requirements


# Qual efeito de um taint garante que os Pods existentes sejam removidos de um nó caso não tolerem o taint?
A: NoExecute


# Uma especificação de Pod inclui o seguinte campo:
# nodeSelector:
#   disktype: ssd
#
# O que essa configuração faz?
A: Schedules the Pod only on nodes labeled disktype=ssd

# Qual operador nas regras de afinidade faz a correspondência entre Pods ou nós com uma chave, independentemente do valor?
A: Exists

# Você está executando um banco de dados com várias réplicas. Para melhorar a confiabilidade, você deseja que o Kubernetes
# coloque essas réplicas em nós diferentes sempre que possível. Qual recurso de agendamento você deve usar?
A: Pod Anti-Affinity

# Você deseja priorizar a alocação de um Pod de aplicativo web em nós com interfaces de rede
# rápidas, mas permitir que ele seja executado em outros nós caso não haja nenhum disponível.
# Qual configuração você deve usar?
A: Node affinity with preferredDuringSchedulingIgnoredDuringExecution

# Você implanta um Pod com a seguinte toleration:
#
# tolerations:
#   - key: "maintenance"
#     operator: "Equal"
#     value: "true"
#     effect: "NoExecute"
#     tolerationSeconds: 600
#
# O que acontece se o nó estiver tainted com maintenance=true:NoExecute?
A: The Pod will remain for 600 seconds, then be evicted

```

[Menu](#-menu)

# 🚀 Criar objeto — Restrições de distribuição da topologia de afinidade/Pod

```bash

# Define regras sobre como o agendador (scheduler) distribui as cargas de trabalho entre diferentes nós (ou zonas).

https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/

https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/#example-multiple-topologyspreadconstraints

# Suponhamos que tenhamos um Deployment com 3 réplicas e eu queira que elas sejam distribuídas por 3 nós
#
# O mesmo conceito se aplica às zonas de disponibilidade, para garantir que as réplicas sejam executadas em várias zonas de disponibilidade.
#
us-east-1a
us-east-1b
us-east-1c

spec:
  topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: zone
    whenUnsatisfiable: DoNotSchedule

# maxSkew => a diferença máxima permitida no número de Pods correspondentes entre domínios de topologia.
# Suponhamos que tenhamos 2 workers e que meu Deployment tenha 5 REPLICAS.
# No meu laboratório, isso resultou em 1 Pod em execução por worker, de modo que 3
# Pods NÃO foram agendados (o control plane tainted ainda conta como um domínio com
# 0 Pods).
#
# Outro cenário =>
# Com "maxSkew" definido como 2, obtenho 2 Pods por worker e 1 Pod permanece como Pending.
#
# Quanto maior esse número, menos rígida é a distribuição
#
# topologyKey: kubernetes.io/hostname (essa etiqueta é exclusiva para cada nó)
# Na nuvem, é útil distribuir por zona de disponibilidade

# Imagine um Deployment com 10 réplicas: durante um rollout, o Kubernetes cria um novo
# ReplicaSet e, gradualmente, encerra os Pods antigos e cria novos.
#
# O problema é que os Pods, tanto do ReplicaSets antigo quanto do novo, têm o mesmo rótulo (app=nginx).
# Durante uma atualização contínua, o agendador (scheduler) pode considerar pods de
# revisões diferentes como pertencentes ao mesmo grupo ao calcular o desvio das
# restrições de distribuição de topologia (topologySpreadConstraints), uma vez que ambos
# compartilham os mesmos rótulos.
#
# Sem essa configuração, os Pods antigos e novos podem influenciar a
# distribuição uns dos outros, causando um balanceamento inesperado durante o
# rollout.

matchLabelKeys:
  - pod-template-hash

# Ao usar matchLabelKeys com pod-template-hash, o scheduler passa a considerar apenas os pods
# que possuem o mesmo valor de pod-template-hash (ou seja, da mesma revisão do Deployment) ao
# calcular o desvio.
# Assim, os Pods da nova versão não interferem no balanceamento dos Pods da
# versão antiga, e vice-versa.


cat <<EOF | kaf -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: frontend
  name: frontend
spec:
  replicas: 5
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      topologySpreadConstraints:
          - maxSkew: 1
            topologyKey: kubernetes.io/hostname
            whenUnsatisfiable: DoNotSchedule
            labelSelector:
              matchLabels:
                app: frontend
            matchLabelKeys:
              - pod-template-hash
      containers:
      - image: alpine
        name: frontend
        command:
          - sleep
          - "9999999999999"
EOF

# Tenho apenas 2 nós de worker
kgn
NAME                 STATUS   ROLES             AGE    VERSION
prgs-control-plane   Ready    control-plane     139m   v1.32.0
prgs-worker          Ready    worker-apps       139m   v1.32.0
prgs-worker2         Ready    worker-postgres   139m   v1.32.0


# Apenas 2 Pods foram agendados
k get pod
NAME                        READY   STATUS    RESTARTS   AGE
frontend-77876bddc7-hcz94   0/1     Pending   0          4m41s
frontend-77876bddc7-jsmr9   0/1     Pending   0          4m41s
frontend-77876bddc7-qct74   0/1     Pending   0          4m41s
frontend-77876bddc7-s7x78   1/1     Running   0          4m41s
frontend-77876bddc7-x6f4c   1/1     Running   0          4m41s

# Outro exemplo
# 3 Pods por nó; portanto, 6 Pods são agendados e 4 permanecem em Pending, pois não há workers suficientes

cat <<EOF | kaf -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: frontend
  name: frontend
spec:
  replicas: 10
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      topologySpreadConstraints:
          - maxSkew: 3
            topologyKey: kubernetes.io/hostname
            whenUnsatisfiable: DoNotSchedule
            labelSelector:
              matchLabels:
                app: frontend
            matchLabelKeys:
              - pod-template-hash
      containers:
      - image: alpine
        name: frontend
        command:
          - sleep
          - "9999999999999"
EOF

# Com o comando describe, você pode ver que ele levou em consideração o control plane, mas, devido ao seu taint (e à
# ausência de uma toleration correspondente), nenhum Pods pode ser agendado no control plane.
#
k describe pod frontend-c86867df9-fnjdr
  Warning  FailedScheduling  3m31s  default-scheduler  0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 node(s) didn't match pod topology spread constraints. preemption: 0/3 nodes are available: 1 Preemption is not helpful for scheduling, 2 No preemption victims found for incoming pod.


kubectl rollout restart deploy

k rollout restart deployment/frontend
k rollout restart -n default deployment frontend
```

[Menu](#-menu)

# 🚀 Criar objeto - CRD

```bash
# Como o Kubernetes funciona, de forma simplificada

API Server
   ↓
Resources (Pod, Deployment, Service)

🧾 A “contract” that tells Kubernetes: “there is a new type of object here”
🧩 An extension of the Kubernetes API / without an Operator, a CRD does little on its own

# Cluster com CRDs
API Server
   ↓
Built-in resources + your custom resources


| Concept              | Function                    |
| -------------------- | --------------------------- |
| CRD                  | Defines a new resource type |
| Custom Resource (CR) | Instance of that type       |
| Operator             | Automates behavior          |


# Criar meu CRD
cat <<EOF | k apply -f -
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  name: databases.mycompany.com
spec:
  group: mycompany.com
  names:
    kind: Database
    plural: databases
    singular: database
  scope: Namespaced
  versions:
  - name: v1
    served: true
    storage: true
    schema:
      openAPIV3Schema:
        type: object
        properties:
          spec:
            type: object
            properties:
              engine:
                type: string
              version:
                type: string
EOF

k get crd databases.mycompany.com
NAME                      CREATED AT
databases.mycompany.com   2026-06-15T12:52:23Z


cat <<EOF | k apply -f -
apiVersion: mycompany.com/v1
kind: Database
metadata:
  name: postgres-db
spec:
  engine: postgres
  version: "15"
EOF

k get databases
NAME          AGE
postgres-db   22s


✅ The CRD does nothing alone.

✅ It only defines: "This type of object exists"

✅ The behavior comes from a controller / Operator

# Lista de CRDs
k get crd

# Descreva um CRD
k describe crd <crd-name>

# Excluir uma instância de CRD
k delete <resource-name> <name>

# Os recursos personalizados no Kubernetes podem ser aprimorados com ganchos opcionais,
# como finalizadores, para gerenciar seu ciclo de vida, e esquemas de validação para
# garantir o cumprimento das regras de configuração.
#
# Um Finalizador é um gancho assíncrono que permite realizar tarefas de limpeza antes que um Recurso Personalizado seja excluído.
# Quando é emitida uma solicitação de exclusão para um objeto (por exemplo, kubectl delete backup a-backup-object),
# O Kubernetes não o remove imediatamente.
# Em vez disso, ele define um carimbo de data/hora nos metadados do objeto (metadata.deletionTimestamp).
# Em seguida, o controlador procura por quaisquer finalizadores configurados e executa sua lógica de limpeza.
# O recurso só é excluído depois que todos os finalizadores concluírem suas tarefas e forem removidos.
#
# Finalizadores e validação, juntos, fornecem medidas de segurança:
# Os finalizadores garantem que os objetos sejam limpos corretamente, e a validação garante que os objetos sejam criados com configurações válidas.
# Ambos os recursos ajudam a manter a consistência, a confiabilidade e a segurança no seu cluster do Kubernetes.

kubectl get crd   # CRDs are cluster-scoped

```

[Menu](#-menu)

# 🚀 Criar objeto - API agregada

```bash
#
# Neste modelo, você implementa, de fato, um servidor de API do Kubernetes.
#
# Conceitualmente:

                 kube-apiserver
                       │
                 API Aggregation
                       │
             ┌─────────┴─────────┐
             │                   │
       Built-in API         your API
       /api/v1              /apis/mycompany.com
                                 │
                                 ▼
                           API server
                           that you wrote

GET    /apis/mycompany.com/v1/databases
POST   /apis/mycompany.com/v1/databases
DELETE /apis/mycompany.com/v1/databases/foo

|                             | CRD + Controller | Aggregated API             |
| --------------------------- | ---------------- | -------------------------- |
| Who provides the API?       | `kube-apiserver` | Your API Server            |
| Do you write an API server? | ❌               | ✅                         |
| Do you write a controller?  | ✅               | ✅                         |
| Storage                     | usually etcd     | anything, you decide       |
| Complexity                  | lower            | higher                     |
| Common use case             | Operators        | advanced API extensions    |

```

[Menu](#-menu)

# 🚀 Criar objeto - Operador

```bash
# O que é um operador?

🔁 A controller (Deployment/Pod) running within the cluster

# Monitora recursos personalizados
# Toma decisões
# Cria/atualiza recursos reais (Pods, PVCs, Services)

| Concept              | Function                   |
| ---------------------| ---------------------------|
| CRD                  | Defines new resource type  |
| Custom Resource (CR) | Instance of this type      |
| Operator             | Automates behavior         |

In this example, when you create: Database postgres-db

The Operator could automatically:

create a StatefulSet
create a PVC
create a Service
manage backups
handle upgrades

```

[Menu](#-menu)

# 🚀 Atualização do cluster — Ferramentas e melhores práticas

```bash
# Para este laboratório, utilizaremos máquinas virtuais provisionadas com KVM
# Atualmente, o cluster está executando a versão 1.34
# Plano de controle => master01
# Worker => worker01

# NOTA:
# Sempre atualize uma versão secundária por vez
#
# Cuidado com as APIs obsoletas

https://kubernetes.io/docs/reference/using-api/deprecation-guide/


k get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   87d   v1.34.4
worker01   Ready    worker          87d   v1.34.4

# kubent
# Ajuda a identificar APIs obsoletas
https://github.com/doitintl/kube-no-trouble

sh -c "$(curl -sSL https://git.io/install-kubent)"
kubent --help

# Apresenta uma lista de fatores que podem causar problemas.
# Ele faz uma varredura no cluster e mostra o que precisa ser alterado
# Altere as versões da API antes de realizar a atualização

# Quero atualizar para a versão 1.35
kubent -t 1.35
10:44AM INF >>> Kube No Trouble `kubent` <<<
10:44AM INF version 0.7.3 (git sha 57480c07b3f91238f12a35d0ec88d9368aae99aa)
10:44AM INF Initializing collectors and retrieving data
10:44AM INF Target K8s version is 1.35.0
10:45AM INF Retrieved 5 resources from collector name=Cluster
10:45AM INF Retrieved 43 resources from collector name="Helm v3"
10:45AM INF Loaded ruleset name=custom.rego.tmpl
10:45AM INF Loaded ruleset name=deprecated-1-16.rego
10:45AM INF Loaded ruleset name=deprecated-1-22.rego
10:45AM INF Loaded ruleset name=deprecated-1-25.rego
10:45AM INF Loaded ruleset name=deprecated-1-26.rego
10:45AM INF Loaded ruleset name=deprecated-1-27.rego
10:45AM INF Loaded ruleset name=deprecated-1-29.rego
10:45AM INF Loaded ruleset name=deprecated-1-32.rego
10:45AM INF Loaded ruleset name=deprecated-future.rego

# Observe que nada foi relatado; portanto, as APIs obsoletas não causarão falhas no cluster durante a atualização.

#************************ Como simular o Kubent com alterações **************************
#
# Obtenha a versão compatível da API do flowcontrol
kubectl api-resources | grep flow
flowschemas                                      flowcontrol.apiserver.k8s.io/v1   false        FlowSchema
prioritylevelconfigurations                      flowcontrol.apiserver.k8s.io/v1   false        PriorityLevelConfiguration

# flowcontrol.apiserver.k8s.io é o mecanismo de Prioridade e Equidade (APF) da API do Kubernetes.
#
# Ele controla:
👉 Quem pode utilizar a API
👉 quanto cada cliente pode consumir
👉 como a fila de solicitações é organizada
👉 Proteção contra sobrecarga do kube-apiserver

# Em resumo:
👉 O APF impede que um único cliente “sobrecarregue” a API do Kubernetes.

# Suponha que você esteja executando o cluster na versão 1.31 e queira atualizá-lo para a versão 1.32
kubent -t 1.32
4:54PM INF >>> Kube No Trouble `kubent` <<<
4:54PM INF version 0.7.3 (git sha 57480c07b3f91238f12a35d0ec88d9368aae99aa)
4:54PM INF Initializing collectors and retrieving data
4:54PM INF Target K8s version is 1.32.0
4:54PM INF Retrieved 15 resources from collector name=Cluster
4:54PM INF Retrieved 33 resources from collector name="Helm v3"
4:54PM INF Loaded ruleset name=custom.rego.tmpl
4:54PM INF Loaded ruleset name=deprecated-1-16.rego
4:54PM INF Loaded ruleset name=deprecated-1-22.rego
4:54PM INF Loaded ruleset name=deprecated-1-25.rego
4:54PM INF Loaded ruleset name=deprecated-1-26.rego
4:54PM INF Loaded ruleset name=deprecated-1-27.rego
4:54PM INF Loaded ruleset name=deprecated-1-29.rego
4:54PM INF Loaded ruleset name=deprecated-1-32.rego
4:54PM INF Loaded ruleset name=deprecated-future.rego
__________________________________________________________________________________________
>>> Deprecated APIs removed in 1.32 <<<
------------------------------------------------------------------------------------------
KIND         NAMESPACE     NAME          API_VERSION                            REPLACE_WITH (SINCE)
FlowSchema   <undefined>   cilium-pods   flowcontrol.apiserver.k8s.io/v1beta3   flowcontrol.apiserver.k8s.io/v1 (1.32.0)


#******************************* Exportar manifestos *************************************
#
https://github.com/msfidelis/kubedump

```

[Menu](#-menu)

# 🚀 Atualização do cluster — Control Plane/Masters

```bash

# O que é implantado no momento da atualização
k get nodes -o wide
NAME       STATUS   ROLES           AGE   VERSION   INTERNAL-IP     EXTERNAL-IP   OS-IMAGE             KERNEL-VERSION       CONTAINER-RUNTIME
master01   Ready    control-plane   89d   v1.34.4   10.100.100.11   <none>        Ubuntu 22.04.5 LTS   5.15.0-177-generic   containerd://1.7.28
worker01   Ready    worker          89d   v1.34.4   10.100.100.20   <none>        Ubuntu 22.04.5 LTS   5.15.0-171-generic   containerd://1.7.28

k get pods -A
NAMESPACE            NAME                                                        READY   STATUS      RESTARTS        AGE
default              my-job-ggqs6                                                0/1     Completed   0               76d
default              my-job2-jjp4r                                               0/1     Completed   0               76d
default              my-job3-x2ht7                                               0/1     Completed   0               76d
default              nginx-0                                                     1/1     Running     4 (107s ago)    78d
default              nginx-1                                                     1/1     Running     4 (107s ago)    78d
default              nginx-paulo-78455bbb4-kx5w5                                 1/1     Running     2 (107s ago)    75d
kube-flannel         kube-flannel-ds-qxqqp                                       1/1     Running     7 (108s ago)    89d
kube-flannel         kube-flannel-ds-zzgvm                                       1/1     Running     7 (107s ago)    89d
kube-system          coredns-66bc5c9577-7vrjp                                    1/1     Running     7 (108s ago)    89d
kube-system          coredns-66bc5c9577-lnjr9                                    1/1     Running     7 (108s ago)    89d
kube-system          etcd-master01                                               1/1     Running     7 (108s ago)    89d
kube-system          kube-apiserver-master01                                     1/1     Running     7 (108s ago)    89d
kube-system          kube-controller-manager-master01                            1/1     Running     7 (108s ago)    89d
kube-system          kube-proxy-fg27m                                            1/1     Running     7 (107s ago)    89d
kube-system          kube-proxy-zf2fv                                            1/1     Running     7 (108s ago)    89d
kube-system          kube-scheduler-master01                                     1/1     Running     7 (108s ago)    89d
kube-system          metrics-server-755bdffd6c-trrcm                             1/1     Running     7 (108s ago)    89d
local-path-storage   local-path-storage-local-path-provisioner-f555d4fc6-qrlqp   1/1     Running     3 (107s ago)    76d
metallb-system       metallb-controller-765c495b75-c757j                         1/1     Running     7 (108s ago)    89d
metallb-system       metallb-speaker-lsp9j                                       4/4     Running     28 (108s ago)   89d
metallb-system       metallb-speaker-rhs68                                       4/4     Running     28 (107s ago)   89d

https://docs.aws.amazon.com/eks/latest/userguide/update-cluster.html

https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/

# Para este laboratório, o cluster foi criado com o kubeadm, já que esse cenário é abordado na prova.
#
# Todos os comandos abaixo devem ser executados no master (control plane)
#
# Mostrar as versões disponíveis
#
apt list -a kubeadm
Listing... Done
kubeadm/unknown 1.34.8-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubeadm/unknown 1.34.7-1.1 amd64
kubeadm/unknown 1.34.6-1.1 amd64
kubeadm/unknown 1.34.5-1.1 amd64
kubeadm/unknown,now 1.34.4-1.1 amd64 [installed,upgradable to: 1.34.8-1.1]
kubeadm/unknown 1.34.3-1.1 amd64
kubeadm/unknown 1.34.2-1.1 amd64
kubeadm/unknown 1.34.1-1.1 amd64
kubeadm/unknown 1.34.0-1.1 amd64

# Meu repositório está na versão 1.34, portanto, apenas atualizações de patch dentro da versão 1.34 estão disponíveis.

# Atualize a lista de repositórios.
# Estou executando esses comandos como root

curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.35/deb/Release.key | gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.35/deb/ /" | tee /etc/apt/sources.list.d/kubernetes.list
apt-get update -y

# Listar novamente as versões disponíveis
apt list -a kubeadm
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubeadm/unknown 1.35.4-1.1 amd64
kubeadm/unknown 1.35.3-1.1 amd64
kubeadm/unknown 1.35.2-1.1 amd64
kubeadm/unknown 1.35.1-1.1 amd64
kubeadm/unknown 1.35.0-1.1 amd64
kubeadm/now 1.34.4-1.1 amd64 [installed,upgradable to: 1.35.5-1.1]

# Ao fazer login na máquina, o próprio Ubuntu indica que há atualizações disponíveis.

Expanded Security Maintenance for Applications is not enabled.

44 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

apt list --upgradable

Listing... Done
apparmor/jammy-updates 3.0.4-2ubuntu2.5 amd64 [upgradable from: 3.0.4-2ubuntu2.4]
cloud-init/jammy-updates 25.3-0ubuntu1~22.04.1 all [upgradable from: 25.2-0ubuntu1~22.04.1]
containerd/jammy-updates 2.2.1-0ubuntu1~22.04.1 amd64 [upgradable from: 1.7.28-0ubuntu1~22.04.1]
coreutils/jammy-updates 8.32-4.1ubuntu1.3 amd64 [upgradable from: 8.32-4.1ubuntu1.2]
cri-tools/unknown 1.35.0-1.1 amd64 [upgradable from: 1.34.0-1.1]
distro-info-data/jammy-updates 0.52ubuntu0.12 all [upgradable from: 0.52ubuntu0.11]
iproute2/jammy-updates 5.15.0-1ubuntu2.1 amd64 [upgradable from: 5.15.0-1ubuntu2]
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubectl/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubelet/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubernetes-cni/unknown 1.8.0-1.1 amd64 [upgradable from: 1.7.1-1.1]

# Se você simplesmente executar a atualização, esses pacotes serão ignorados ( kubeadm
# kubectl kubelet ), pois estão marcados como (hold) e, portanto, não serão
# atualizados.
# Nesta etapa, apenas os demais pacotes são atualizados
#
apt upgrade

Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
Calculating upgrade... Done
Get another security update through Ubuntu Pro with 'esm-apps' enabled:
  containerd
Learn more about Ubuntu Pro at https://ubuntu.com/pro
The following NEW packages will be installed:
  linux-headers-5.15.0-179 linux-headers-5.15.0-179-generic linux-image-5.15.0-179-generic linux-modules-5.15.0-179-generic netplan-generator python3-netplan
The following packages have been kept back:
  kubeadm kubectl kubelet
The following packages will be upgraded:
  apparmor cloud-init containerd coreutils cri-tools distro-info-data iproute2 kubernetes-cni landscape-common libapparmor1 libldap-2.5-0 libldap-common libnetplan0 libnftables1
  libnss-systemd libpam-systemd libsystemd0 libudev1 linux-headers-generic linux-headers-virtual linux-image-virtual linux-virtual lshw netplan.io nftables python3-attr runc snapd
  sosreport systemd systemd-sysv systemd-timesyncd tzdata ubuntu-advantage-tools ubuntu-minimal ubuntu-pro-client ubuntu-pro-client-l10n ubuntu-server ubuntu-standard udev
40 upgraded, 6 newly installed, 0 to remove and 3 not upgraded.
4 standard LTS security updates
Need to get 188 MB of archives.
After this operation, 195 MB of additional disk space will be used.
Do you want to continue? [Y/n] Y

# Os pacotes do Kubernetes não foram atualizados
kubectl version
Client Version: v1.34.4
Kustomize Version: v5.7.1
Server Version: v1.34.4

# NOTA: se uma janela sugerindo a reinicialização de serviços aparecer durante a atualização, desmarque as opções relacionadas a:
👉 - kubelet.service
👉 - containerd.service

# Listar os pacotes que podem ser atualizados
apt list --upgradable
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubectl/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubelet/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]

# Como verificar quais pacotes estão em espera
# Na saída abaixo, os pacotes que começam com ( hi ) estão em espera e não serão atualizados.
#
dpkg -l | grep kube
hi  kubeadm                          1.34.4-1.1                              amd64        Command-line utility for administering a Kubernetes cluster
hi  kubectl                          1.34.4-1.1                              amd64        Command-line utility for interacting with a Kubernetes cluster
hi  kubelet                          1.34.4-1.1                              amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.7.1-1.1                               amd64        Binaries required to provision kubernetes container networking

# Devo liberar todas elas?
# NÃO!!!
# Observação: inicialmente, apenas o kubeadm

apt-mark unhold kubeadm
Canceled hold on kubeadm.

# Assim que for liberado, seu status muda para (ii)
#
dpkg -l | grep kube
ii  kubeadm                          1.34.4-1.1                              amd64        Command-line utility for administering a Kubernetes cluster
hi  kubectl                          1.34.4-1.1                              amd64        Command-line utility for interacting with a Kubernetes cluster
hi  kubelet                          1.34.4-1.1                              amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.7.1-1.1                               amd64        Binaries required to provision kubernetes container networking

# Atualizar o kubeadm
apt install kubeadm

# NOTA: se uma janela sugerindo a reinicialização de serviços aparecer durante a atualização, desmarque as opções relacionadas a:
👉 kubelet.service
👉 containerd.service

kubeadm version
kubeadm version: &version.Info{Major:"1", Minor:"35", EmulationMajor:"", EmulationMinor:"", MinCompatibilityMajor:"", MinCompatibilityMinor:"", GitVersion:"v1.35.5", GitCommit:"6636cbce3bbef91ff61d36658757179426f9e1b2", GitTreeState:"clean", BuildDate:"2026-05-12T09:53:04Z", GoVersion:"go1.25.9", Compiler:"gc", Platform:"linux/amd64"}

# kubeadm upgrade --help
kubeadm upgrade plan
COMPONENT   NODE       CURRENT   TARGET
kubelet     master01   v1.34.4   v1.35.5
kubelet     worker01   v1.34.4   v1.35.5

Upgrade to the latest stable version:

COMPONENT                 NODE       CURRENT   TARGET
kube-apiserver            master01   v1.34.4   v1.35.5
kube-controller-manager   master01   v1.34.4   v1.35.5
kube-scheduler            master01   v1.34.4   v1.35.5
kube-proxy                           1.34.4    v1.35.5
CoreDNS                              v1.12.1   v1.13.1
etcd                      master01   3.6.5-0   3.6.6-0

You can now apply the upgrade by executing the following command:

# Atualizar agora
kubeadm upgrade apply v1.35.5
[upgrade] Reading configuration from the "kubeadm-config" ConfigMap in namespace "kube-system"...
[upgrade] Use 'kubeadm init phase upload-config kubeadm --config your-config-file' to re-upload it.
[upgrade/preflight] Running preflight checks
[upgrade] Running cluster health checks
[upgrade/preflight] You have chosen to upgrade the cluster version to "v1.35.5"
[upgrade/versions] Cluster version: v1.34.4
[upgrade/versions] kubeadm version: v1.35.5
[upgrade] Are you sure you want to proceed? [y/N]: y
[upgrade/preflight] Pulling images required for setting up a Kubernetes cluster
[upgrade/preflight] This might take a minute or two, depending on the speed of your internet connection
[upgrade/preflight] You can also perform this action beforehand using 'kubeadm config images pull'
[upgrade/control-plane] Upgrading your static Pod-hosted control plane to version "v1.35.5" (timeout: 5m0s)...
[upgrade/staticpods] Writing new Static Pod manifests to "/etc/kubernetes/tmp/kubeadm-upgraded-manifests4021411400"
[upgrade/staticpods] Preparing for "etcd" upgrade
[upgrade/staticpods] Renewing etcd-server certificate
[upgrade/staticpods] Renewing etcd-peer certificate
[upgrade/staticpods] Renewing etcd-healthcheck-client certificate
...
...
[addons] Applied essential addon: CoreDNS
[addons] Applied essential addon: kube-proxy
[upgrade] SUCCESS! A control plane node of your cluster was upgraded to "v1.35.5".

[upgrade] Now please proceed with upgrading the rest of the nodes by following the right order.


# Mesmo após a atualização, ainda aparece a versão antiga (esta coluna refere-se à versão do kubelet, que ainda não foi atualizada)
kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   89d   v1.34.4
worker01   Ready    worker          89d   v1.34.4

# Esvaziar o nó
# O comando --delete-emptydir-data é necessário porque alguns Pods utilizam o emptyDir (armazenamento local efêmero).
kubectl drain master01 --ignore-daemonsets --delete-emptydir-data

Warning: ignoring DaemonSet-managed Pods: kube-flannel/kube-flannel-ds-qxqqp, kube-system/kube-proxy-qm6qq, metallb-system/metallb-speaker-lsp9j
evicting pod metallb-system/metallb-controller-765c495b75-c757j
evicting pod kube-system/metrics-server-755bdffd6c-trrcm
pod/metallb-controller-765c495b75-c757j evicted
pod/metrics-server-755bdffd6c-trrcm evicted
node/master01 drained

# Atualize os demais pacotes
apt-mark unhold kubectl kubelet
Canceled hold on kubectl.
Canceled hold on kubelet.

# NOTA: se uma janela sugerindo a reinicialização de serviços aparecer durante a atualização, desmarque as opções relacionadas a:
👉 kubelet.service
👉 containerd.service

apt install kubectl kubelet
apt-mark hold kubectl kubelet kubeadm


kubectl version
Client Version: v1.35.5
Kustomize Version: v5.7.1
Server Version: v1.35.5

# Agora reinicie o serviço
systemctl restart kubelet

kubectl get nodes
NAME       STATUS                     ROLES           AGE   VERSION
master01   Ready,SchedulingDisabled   control-plane   89d   v1.35.5
worker01   Ready                      worker          89d   v1.34.4

# O drain marcou o nó como não agendável (isolado); remova o isolamento.
kubectl uncordon master01
node/master01 uncordoned

# Verificar
kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   89d   v1.35.5
worker01   Ready    worker          89d   v1.34.4

```

[Menu](#-menu)

# 🚀 Atualização do cluster — Plano de dados / Trabalhadores

```bash

# Assim como na atualização do control plane, as etapas são:
# - verifique os pacotes retidos
# - atualizar o sistema operacional
# - Desbloqueie apenas o kubeadm inicialmente
# - Atualize a configuração do nó ( kubeadm upgrade node )
# - drain
# - Atualize os demais componentes (kubectl e kubelet)
# - reinicie o kubelet
# - uncordon

curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.35/deb/Release.key | gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.35/deb/ /" | tee /etc/apt/sources.list.d/kubernetes.list
apt-get update -y


# Listar as versões disponíveis
apt list -a kubeadm
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubeadm/unknown 1.35.4-1.1 amd64
kubeadm/unknown 1.35.3-1.1 amd64
kubeadm/unknown 1.35.2-1.1 amd64
kubeadm/unknown 1.35.1-1.1 amd64
kubeadm/unknown 1.35.0-1.1 amd64
kubeadm/now 1.34.4-1.1 amd64 [installed,upgradable to: 1.35.5-1.1]

# Como verificar quais pacotes estão em espera
# Na saída abaixo, os pacotes que começam com ( hi ) estão em espera e não serão atualizados.
dpkg -l | grep kube
hi  kubeadm                          1.34.4-1.1                              amd64        Command-line utility for administering a Kubernetes cluster
hi  kubectl                          1.34.4-1.1                              amd64        Command-line utility for interacting with a Kubernetes cluster
hi  kubelet                          1.34.4-1.1                              amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.7.1-1.1                               amd64        Binaries required to provision kubernetes container networking

# Atualizar o sistema operacional
apt upgrade

# Listar os pacotes que podem ser atualizados
# Deve exibir apenas os pacotes retidos
#
apt list --upgradable
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubectl/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubelet/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]

# Observação: se uma janela sugerindo a reinicialização de serviços aparecer durante a atualização, desmarque as opções relacionadas a:
# - kubelet.service
# - containerd.service

# Devo liberar todas elas?
# NÃO!!!
# Observação: inicialmente, apenas o kubeadm
apt-mark unhold kubeadm
Canceled hold on kubeadm.

# Atualizar o kubeadm
apt install kubeadm

# NOTA: se uma janela sugerindo a reinicialização de serviços aparecer durante a atualização, desmarque as opções relacionadas a:
👉 kubelet.service
👉 containerd.service

kubeadm version
kubeadm version: &version.Info{Major:"1", Minor:"35", EmulationMajor:"", EmulationMinor:"", MinCompatibilityMajor:"", MinCompatibilityMinor:"", GitVersion:"v1.35.5", GitCommit:"6636cbce3bbef91ff61d36658757179426f9e1b2", GitTreeState:"clean", BuildDate:"2026-05-12T09:53:04Z", GoVersion:"go1.25.9", Compiler:"gc", Platform:"linux/amd64"}

# Ao contrário do plano de controle (control plane) (plano de atualização/aplicação), nos workers você executa a atualização diretamente no nó.
# kubeadm upgrade
kubeadm upgrade node
[upgrade] Reading configuration from the "kubeadm-config" ConfigMap in namespace "kube-system"...
[upgrade] Use 'kubeadm init phase upload-config kubeadm --config your-config-file' to re-upload it.
W0521 06:14:53.191140   37001 utils.go:69] The recommended value for "bindAddress" in "KubeProxyConfiguration" is: ::; the provided value is: 0.0.0.0
[upgrade/preflight] Running pre-flight checks
[upgrade/preflight] Skipping prepull. Not a control plane node.
[upgrade/control-plane] Skipping phase. Not a control plane node.
[upgrade/kubeconfig] Skipping phase. Not a control plane node.
...
...

# Atualize os demais componentes.
apt-mark unhold kubectl kubelet

# Observação:
# Conecte-se ao control plane e esvazie o worker01
#
kubectl drain worker01 --ignore-daemonsets --delete-emptydir-data
evicting pod metallb-system/metallb-controller-765c495b75-4rfdm
evicting pod default/my-job-ggqs6
evicting pod default/my-job2-jjp4r
evicting pod default/my-job3-x2ht7
evicting pod default/nginx-0
evicting pod default/nginx-1
evicting pod default/nginx-paulo-78455bbb4-kx5w5
evicting pod kube-system/coredns-7d764666f9-9n9gk
evicting pod kube-system/coredns-7d764666f9-d7v9j
evicting pod kube-system/metrics-server-755bdffd6c-sn8g4
evicting pod local-path-storage/local-path-storage-local-path-provisioner-f555d4fc6-qrlqp
...
...
error when evicting pods/"nginx-1" -n "default" (will retry after 5s): Cannot evict pod as it would violate the pod's disruption budget.
error when evicting pods/"nginx-0" -n "default" (will retry after 5s): Cannot evict pod as it would violate the pod's disruption budget.

# Tenho pods protegidos por um PDB.
kubectl get pdb -A
NAMESPACE   NAME        MIN AVAILABLE   MAX UNAVAILABLE   ALLOWED DISRUPTIONS   AGE
default     nginx-pdb   N/A             0                 0                     76d

# Excluir o PDB
kubectl delete pdb nginx-pdb -n default

kubectl drain worker01 --ignore-daemonsets --delete-emptydir-data
node/worker01 already cordoned
Warning: ignoring DaemonSet-managed Pods: kube-flannel/kube-flannel-ds-zzgvm, kube-system/kube-proxy-gp4kn, metallb-system/metallb-speaker-rhs68
evicting pod default/nginx-1
evicting pod default/nginx-0
pod/nginx-0 evicted
pod/nginx-1 evicted
node/worker01 drained

# Atualize os pacotes no worker01
apt install kubectl kubelet

# NOTA: se uma janela sugerindo a reinicialização de serviços aparecer durante a atualização, desmarque as opções relacionadas a:
👉 kubelet.service
👉 containerd.service

dpkg -l | grep kube
ii  kubeadm                          1.35.5-1.1                                       amd64        Command-line utility for administering a Kubernetes cluster
ii  kubectl                          1.35.5-1.1                                       amd64        Command-line utility for interacting with a Kubernetes cluster
ii  kubelet                          1.35.5-1.1                                       amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.8.0-1.1                                        amd64        Binaries required to provision kubernetes container networking

# Coloque os pacotes em espera novamente
apt-mark hold kubectl kubelet kubeadm
kubectl set on hold.
kubelet set on hold.
kubeadm set on hold.

# Agora reinicie o serviço
systemctl restart kubelet

# Observação:
# Os comandos abaixo devem ser executados no control plane
kubectl get nodes
NAME       STATUS                     ROLES           AGE   VERSION
master01   Ready,SchedulingDisabled   control-plane   89d   v1.35.5
worker01   Ready                      worker          89d   v1.34.4

# O drain marcou o nó como não agendável (isolado); remova o isolamento.
kubectl uncordon worker01
node/worker01 uncordoned

# Verificar
kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   89d   v1.35.5
worker01   Ready    worker          89d   v1.35.5
```

[Menu](#-menu)

# 🚀 Atualização do cluster – Manutenção nos membros do cluster

```bash
# Os Pods do DaemonSet não podem ser movidos (1 Pod em cada nó)
# Mova todos os Pods em execução no worker (prgs-worker2) para outros nós.
k drain prgs-worker2
k drain prgs-worker2 --ignore-daemonsets
k drain prgs-worker2 --ignore-daemonsets --delete-emptydir-data
node/prgs-worker2 already cordoned
Warning: ignoring DaemonSet-managed Pods: kube-system/kindnet-6vxfh, kube-system/kube-proxy-jrxg8, metallb-system/metallb-speaker-9vkng
evicting pod kube-system/metrics-server-7bb58f4dcb-bxswj
evicting pod ingress-nginx/ingress-nginx-controller-5f4f4d9787-t7x8k
evicting pod default/nginx-1
evicting pod ingress-nginx/ingress-nginx-admission-patch-7w88w
pod/ingress-nginx-admission-patch-7w88w evicted
pod/ingress-nginx-controller-5f4f4d9787-t7x8k evicted
pod/nginx-1 evicted
pod/metrics-server-7bb58f4dcb-bxswj evicted
node/prgs-worker2 drained

# Manutenção no worker2
# Não é possível agendar nada no worker2
k get node
NAME                 STATUS                     ROLES             AGE    VERSION
prgs-control-plane   Ready                      control-plane     172m   v1.31.2
prgs-worker          Ready                      worker-apps       172m   v1.31.2
prgs-worker2         Ready,SchedulingDisabled   worker-postgres   172m   v1.31.2

# Ele permanece no estado Pending porque esse Pod do StatefulSet não pode ser
# movido para outro nó (por exemplo, ele está vinculado ao volume desse nó).
k get pod -o wide
NAME      READY   STATUS    RESTARTS   AGE     IP            NODE          NOMINATED NODE   READINESS GATES
nginx-0   1/1     Running   0          8m3s    10.244.1.26   prgs-worker   <none>           <none>
nginx-1   0/1     Pending   0          3m32s   <none>        <none>        <none>           <none>

# Após a manutenção, coloque o nó de volta em operação
kubectl uncordon prgs-worker2

k get nodes
NAME                 STATUS   ROLES             AGE    VERSION
prgs-control-plane   Ready    control-plane     3h     v1.31.2
prgs-worker          Ready    worker-apps       179m   v1.31.2
prgs-worker2         Ready    worker-postgres   179m   v1.31.2

k get pods
NAME      READY   STATUS    RESTARTS   AGE
nginx-0   1/1     Running   0          12m
nginx-1   1/1     Running   0          7m53s
```

[Menu](#-menu)

# 🚀 Dicas - CrashLoopBackOff

```bash
https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/

https://kubernetes.io/docs/concepts/containers/images/#imagepullbackoff

# Geralmente causado por um problema no aplicativo (contêiner):
# o processo iniciado pelo comando é encerrado com um código diferente de 0, e o
# erro geralmente pode ser visto nos logs do Pod.

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: chashloop
  name: chashloop
spec:
  replicas: 3
  selector:
    matchLabels:
      app: chashloop
  template:
    metadata:
      labels:
        app: chashloop
    spec:
      containers:
      - image: alpine
        name: chashloop
        command:
          - ls
          - -l
          - abacate
EOF

k get pod
chashloop-5c5b77669f-6xxdj   0/1     CrashLoopBackOff   1 (4s ago)   20s
chashloop-5c5b77669f-hbrfz   0/1     CrashLoopBackOff   1 (3s ago)   20s
chashloop-5c5b77669f-qqsp5   0/1     CrashLoopBackOff   1 (1s ago)   20s


# Descreva o Pod
k describe pod chashloop-5c5b77669f-qqsp5

# O comando describe mostra o status do contêiner e o comando que ele executa

Controlled By:  ReplicaSet/chashloop-5c5b77669f
Containers:
  chashloop:
    Container ID:  containerd://7c2b4f285e1c1f0f92b410c53135f8b7866bb5f7efe97436220259243b2fe587
    Image:         alpine
    Image ID:      docker.io/library/alpine@sha256:56fa17d2a7e7f168a043a2712e63aed1f8543aeafdcee47c58dcffe38ed51099
    Port:          <none>
    Host Port:     <none>
    Command:
      ls
      -l
      abacate
    State:          Waiting
      Reason:       CrashLoopBackOff
    Last State:     Terminated
      Reason:       Error
      Exit Code:    1
      Started:      Fri, 24 Jan 2025 11:07:48 -0300
      Finished:     Fri, 24 Jan 2025 11:07:48 -0300
    Ready:          False


# Você também pode verificar os logs

k logs chashloop-5c5b77669f-qqsp5
ls: abacate: No such file or directory
```

[Menu](#-menu)

# 🚀 Dicas - ImagePullBackOff

```bash
# Não foi possível recuperar a imagem

cat <<EOF | k apply -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: imagepullerror
  name: imagepullerror
spec:
  replicas: 3
  selector:
    matchLabels:
      app: imagepullerror
  template:
    metadata:
      labels:
        app: imagepullerror
    spec:
      containers:
      - image: alpine:paulera
        name: imagepullerror
        command:
          - sleep
          - infinity
EOF


k get pod -o wide
NAME                              READY   STATUS         RESTARTS   AGE   IP            NODE          NOMINATED NODE   READINESS GATES
imagepullerror-7bfdbb568d-52kgd   0/1     ErrImagePull   0          11s   10.244.1.10   prgs-worker   <none>           <none>
imagepullerror-7bfdbb568d-82w45   0/1     ErrImagePull   0          11s   10.244.1.9    prgs-worker   <none>           <none>
imagepullerror-7bfdbb568d-dbk5b   0/1     ErrImagePull   0          11s   10.244.1.8    prgs-worker   <none>           <none>

# NOTA: como o contêiner nunca foi iniciado, não há registros; portanto, use o comando describe para descobrir o que aconteceu.

k describe pod imagepullerror-7bfdbb568d-dbk5b

iled to resolve reference "docker.io/library/alpine:paulera": docker.io/library/alpine:paulera: not found
  Warning  Failed     22s (x4 over 2m3s)  kubelet            Error: ErrImagePull
  Normal   BackOff    10s (x6 over 2m3s)  kubelet            Back-off pulling image "alpine:paulera"
  Warning  Failed     10s (x6 over 2m3s)  kubelet            Error: ImagePullBackOff

# Erros comuns
👉  Certificado HTTPS de um registro privado
👉  Se o registro utilizar um certificado autoassinado, ele deverá ser importado para o nó.
👉  Autenticação

cat <<EOF | k apply -f -
apiVersion: v1
data:
  .dockerconfigjson: xxxxxxxxxxxxxx=
kind: Secret
metadata:
  creationTimestamp: null
  name: regcred
  namespace: web
type: kubernetes.io/dockerconfigjson
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: web
  name: web-deploy
  namespace: web
spec:
  replicas: 5
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      imagePullSecrets:
        - name: regcred
      containers:
      - name: web
        image: registry.meudominio.com/app-web:1.0.0
        imagePullPolicy: Always
EOF
```

[Menu](#-menu)

# 🚀 Dicas - Node NotReady

```bash
```

[Menu](#-menu)

# 🚀 Explorando a documentação - Kubectl

```bash
k explain deployment

k explain deployment.metadata

k explain deployment.spec

k explain deployment.spec.template

k explain deployment.spec.template.spec.containers
```

[Menu](#-menu)


# 🚀 Plug-ins

```bash
# Krew
# Um gerenciador de plug-ins que ajuda a instalar plug-ins do kubectl.
https://krew.sigs.k8s.io/


k krew search | grep neat
k krew install neat
k krew list

# Neat
# Este plugin remove informações e metadados desnecessários, como registros de data e hora e status.

k neat <<< $(k get pods -n kube-system metrics-server-755bdffd6c-trrcm -o yaml)
k neat <<< $(k get pods -n kube-system metrics-server-755bdffd6c-trrcm -o yaml) > /tmp/metric-server.yaml

# Tail

# Para instalar um plugin, use o comando install seguido do nome do plugin (por exemplo, k krew install tail).
# O plugin tail permite visualizar logs de vários Pods:

kubectl tail --ns frontend

# ksniff

# Para capturar o tráfego do contêiner webcont em um Pod chamado nginx-123456-abcd, execute:
k krew install sniff
k sniff nginx-123456-abcd -c webcont

```
