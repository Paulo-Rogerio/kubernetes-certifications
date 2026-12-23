# 🚀 Aprendendo sobre o etcd

- [1) Requisitos da VM](#1-requisitos-da-vm)
- [2) Iniciando as VMs](#2-iniciando-as-vms)
- [3) etcd com o systemd](#3-etcd-com-o-systemd)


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

#### Senha padrão para todas as VMs

Todas as VMs possuem uma senha padrão, já definida no cloud-init: **123456**.

## 2) Iniciando as VMs

[Clone o repositório](https://github.com/Paulo-Rogerio/kubernetes-certifications.git) e acesse o diretório **01-kvm**. Nesse diretório, você encontrará um arquivo **hosts.txt**, que define quantos hosts seu laboratório terá.

```bash
#=================================================================
# Aprendendo sobre o K8S
#=================================================================
# master01    2048  3  10.100.100.11  noble-server-cloudimg-amd64.img
# worker01    2048  3  10.100.100.20  noble-server-cloudimg-amd64.img

#=================================================================
# Aprendendo sobre o ETCD
#=================================================================
master01  2048  3  10.100.100.11  noble-server-cloudimg-amd64.img
master02  2048  3  10.100.100.12  noble-server-cloudimg-amd64.img

#=================================================================
# Aprendendo K8S - MultiMaster
#=================================================================
# master01    2048  3  10.100.100.11  noble-server-cloudimg-amd64.img
# master02    2048  3  10.100.100.12  noble-server-cloudimg-amd64.img
# worker01    2048  3  10.100.100.20  noble-server-cloudimg-amd64.img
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

## 3) etcd com o systemd

Para fins de aprendizado, existem duas maneiras de executar **o etcd**:

* Como um serviço **do systemd**
* Como um **Static Pod**

Ambas as implementações foram criadas para ajudar você a entender como o serviço funciona.

Após implantar as VMs, conecte-se ao **master01** e ao **master02**.

Isso implanta um **etcd** externo, mantido pelo sistema operacional e gerenciado pelo **systemd**.

```bash
ssh root@master01
cd kubernetes-certifications/CKA/02-etcd/etcd-systemd/
bash deploy-master01.sh
systemctl status etcd
```

Conecte-se ao master02 e siga as mesmas etapas.

```bash
ssh root@master02
cd kubernetes-certifications/CKA/02-etcd/etcd-systemd/
bash deploy-master02.sh
systemctl status etcd
```

#### NOTA: Inicializamos três VMs, mas o etcd foi instalado apenas em dois membros. Isso foi feito propositalmente, para que possamos aprender a gerenciar o etcd.

É possível gerenciar os dados do etcd a partir de qualquer nó.

Os scripts para gerenciar **dados** estão localizados em: */root/kubernetes-certifications/CKA/02-etcd/etcd-manager/data*

```bash
cd /root/kubernetes-certifications/CKA/02-etcd/etcd-manager/data
bash 02-list-members.sh

+------------------+---------+----------+-----------------------+----------------------------+------------+
|        ID        | STATUS  |   NAME   |      PEER ADDRS       |        CLIENT ADDRS        | IS LEARNER |
+------------------+---------+----------+-----------------------+----------------------------+------------+
| 3713bd59c3918478 | started | master01 | https://master01:2380 | https://10.100.100.11:2379 |      false |
| 43450b1d21f3b96a | started | master02 | https://master02:2380 | https://10.100.100.12:2379 |      false |
+------------------+---------+----------+-----------------------+----------------------------+------------+
```

Os scripts para gerenciar o **cluster** estão localizados em: */root/kubernetes-certifications/CKA/02-etcd/etcd-manager/cluster/systemd*

Esta implementação baseada em **systemd** serve apenas para mostrar como o serviço se comporta. Não vou detalhar os procedimentos aqui, pois o exame **CKA** aborda a implementação baseada em **Static Pod**.
