# 🚀 Aprendendo sobre o Kubernetes

- [1) Requisitos da VM](#1-requisitos-da-vm)
- [2) Iniciando as VMs](#2-iniciando-as-vms)
- [3) Implantando o Kubernetes com vários Nodes de Control Plane](#3-implantando-o-kubernetes-com-vários-nodes-de-control-plane)
- [4) Informações sobre o cluster](#4-informações-sobre-o-cluster)


## 1) Requisitos da VM

Para executar este laboratório, é necessário ter **o KVM** instalado no host, pois ele irá emular todas as VMs necessárias.

#### Imagens na nuvem

Você precisa baixar a imagem no formato **qcow2**, que já está preparada para ser executada com o cloud-init. [Download oficial](https://cloud-images.ubuntu.com/).

#### Diretório de imagens

O script espera que as imagens estejam localizadas em **/var/lib/libvirt/images/**.

#### Chave SSH

Você precisa de um par de chaves SSH moderno e seguro do tipo **id_ed25519** (privada e pública), baseado no algoritmo Ed25519, para autenticação sem senha nos servidores.

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

#### Adicione entradas ao seu arquivo /etc/hosts

Isso facilita muito as conexões via SSH.

```bash
# Estudos do CKA
#==============================
10.100.100.10       vip
10.100.100.11       master01
10.100.100.12       master02
10.100.100.13       master03
10.100.100.20       worker01
```

#### Senha padrão

Todas as VMs possuem uma senha padrão, já definida no cloud-init: **123456**.

## 2) Iniciando as VMs

[Clone o repositório](https://github.com/Paulo-Rogerio/kubernetes-certifications.git) e acesse o diretório **01-kvm**. Nesse diretório, você encontrará um arquivo **hosts.txt**, que define quantos hosts seu laboratório terá.

```bash
#===========================================================================
# Aprendendo sobre o K8S
#===========================================================================
# Vm Name  |  Ram  | vCPU  |     Ip        |   Imagem Cloud Init
#===========================================================================
master01     2048     3      10.100.100.11   jammy-server-cloudimg-amd64.img
master02     2048     3      10.100.100.12   jammy-server-cloudimg-amd64.img
worker01     2048     3      10.100.100.20   jammy-server-cloudimg-amd64.img
#===========================================================================
# Aprendendo sobre o ETCD
#===========================================================================
# master01   2048     3      10.100.100.11    jammy-server-cloudimg-amd64.img
# master02   2048     3      10.100.100.12    jammy-server-cloudimg-amd64.img
# master03   2048     3      10.100.100.13    jammy-server-cloudimg-amd64.img
```

O instalador cria essa rede para você; portanto, **NÃO** altere o intervalo **10.100.100.** A rede é criada no modo **NAT** para evitar conflitos.

#### Iniciando as VMs

Este script cria tudo o que é necessário.

```bash
sh deploy.sh
```

Conecte-se à VM recém-criada.

```bash
ssh root@master01
```

#### Removendo as VMs

Remova as VMs ao concluir o laboratório.

```bash
sh remove.sh
```

## 3) Implantando o Kubernetes com vários Nodes de Control Plane

Após implantar as VMs, conecte-se ao **master01**, ao **master02** e ao **worker01**.

Essa configuração implanta um **etcd** interno, mantido e gerenciado pelo **kubelet**.


```bash
ssh root@master01
cd /root/kubernetes-certifications/CKA/03-k8s/multiMaster
bash deploy.sh

kubectl get nodes

NAME       STATUS   ROLES           AGE     VERSION
master01   Ready    control-plane   47s     v1.34.4
```

Após implantar o **master01**, conecte-se ao **master02** e siga as mesmas etapas.

```bash
ssh root@master02
cd /root/kubernetes-certifications/CKA/03-k8s/multiMaster
bash deploy.sh
kubectl get nodes

NAME       STATUS   ROLES           AGE     VERSION
master01   Ready    control-plane   3m58s   v1.34.4
master02   Ready    control-plane   23s     v1.34.4
```

Após implantar os **nós do plano de controle**, conecte-se ao **worker01** e siga as mesmas etapas.

```bash
ssh root@worker01
cd /root/kubernetes-certifications/CKA/03-k8s/multiMaster
bash deploy.sh
kubectl get nodes

NAME       STATUS   ROLES           AGE     VERSION
master01   Ready    control-plane   6m56s   v1.34.4
master02   Ready    control-plane   3m21s   v1.34.4
worker01   Ready    <none>          63s     v1.34.4
```

## 4) Informações sobre o cluster

### Versão do kubeadm instalada

```bash
kubeadm version -o short
```

### Configuração padrão usada pelo comando kubeadm init

```bash
kubeadm config print init-defaults
```

### Gerando um token de adesão

```bash
echo "$(kubeadm token create --print-join-command)" > join.sh

kubeadm join 10.100.100.10:6443 \
  --token yw814a.mk47hgqt1yayq26k \
  --discovery-token-ca-cert-hash sha256:7613f7a62eb387ebc300bdd56bcf35782cbf0fea5bc7e622d58bb2b364b08730
```
