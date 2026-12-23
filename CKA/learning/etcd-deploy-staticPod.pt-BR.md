# 🚀 Aprendendo sobre o etcd

- [1) Requisitos da VM](#1-requisitos-da-vm)
- [2) Iniciando as VMs](#2-iniciando-as-vms)
- [3) O etcd como um Static Pod](#3-o-etcd-como-um-static-pod)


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

## 3) O etcd como um Static Pod


Após implantar as VMs, conecte-se ao **master01** e ao **master02**. Neste laboratório, implantaremos um **etcd** interno, mantido e gerenciado pelo **Kubernetes** como um **Static Pod**.


Conecte-se ao master01:

```bash
ssh root@master01
cd kubernetes-certifications/CKA/02-etcd/etcd-staticPod/

bash deploy.sh

crictl ps -a | grep etcd
crictl logs 992e3500eddf6
systemctl status kubelet

+------------------+---------+----------+-----------------------+----------------------------+------------+
|        ID        | STATUS  |   NAME   |      PEER ADDRS       |        CLIENT ADDRS        | IS LEARNER |
+------------------+---------+----------+-----------------------+----------------------------+------------+
| 564yru980out75ut | started | master01 | https://master01:2380 | https://10.100.100.11:2379 |      false |
| 7rurjt778iuo98tg | started | master02 | https://master02:2380 | https://10.100.100.12:2379 |      false |
+------------------+---------+----------+-----------------------+----------------------------+------------+
```

#### NOTA: O mesmo script é usado em ambos os nós.

Conecte-se ao master02 e siga as mesmas etapas.

```bash
ssh root@master02
cd kubernetes-certifications/CKA/02-etcd/etcd-staticPod/

bash deploy.sh

crictl ps -a | grep etcd
crictl logs 992e3500eddf6
systemctl status kubelet

+------------------+---------+----------+-----------------------+----------------------------+------------+
|        ID        | STATUS  |   NAME   |      PEER ADDRS       |        CLIENT ADDRS        | IS LEARNER |
+------------------+---------+----------+-----------------------+----------------------------+------------+
| 564yru980out75ut | started | master01 | https://master01:2380 | https://10.100.100.11:2379 |      false |
| 7rurjt778iuo98tg | started | master02 | https://master02:2380 | https://10.100.100.12:2379 |      false |
+------------------+---------+----------+-----------------------+----------------------------+------------+
```
