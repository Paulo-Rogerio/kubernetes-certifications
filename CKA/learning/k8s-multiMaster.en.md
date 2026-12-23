# 🚀 Learning Kubernetes

- [1) VM Requirements](#1-vm-requirements)
- [2) Starting the VMs](#2-starting-the-vms)
- [3) Deploying Kubernetes with Multiple Control Plane Nodes](#3-deploying-kubernetes-with-multiple-control-plane-nodes)
- [4) Cluster Information](#4-cluster-information)


## 1) VM Requirements

To run this lab, you need **KVM** installed on the host, since it will emulate all the required VMs.

#### Cloud Images

You need to download the image in **qcow2** format, which is already prepared to run with cloud-init. [Official Download](https://cloud-images.ubuntu.com/).

#### Image Directory

The script expects the images to be located in **/var/lib/libvirt/images/**.

#### SSH Key

You need a modern, secure SSH key pair of type **id_ed25519** (private and public), based on the Ed25519 algorithm, for passwordless authentication on the servers.

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

#### Add Entries to Your /etc/hosts

This makes SSH connections much easier.

```bash
# CKA Studies
#==============================
10.100.100.10       vip
10.100.100.11       master01
10.100.100.12       master02
10.100.100.13       master03
10.100.100.20       worker01
```

#### Default Password

All VMs have a default password, already set in cloud-init: **123456**.

## 2) Starting the VMs

[Clone the repository](https://github.com/Paulo-Rogerio/kubernetes-certifications.git) and go to the **01-kvm** directory. In this directory, you will find a **hosts.txt** file, which defines how many hosts your lab will have.

```bash
#===========================================================================
# Learning K8S
#===========================================================================
# Vm Name  |  Ram  | vCPU  |     Ip        |   Imagem Cloud Init
#===========================================================================
master01     2048     3      10.100.100.11   jammy-server-cloudimg-amd64.img
master02     2048     3      10.100.100.12   jammy-server-cloudimg-amd64.img
worker01     2048     3      10.100.100.20   jammy-server-cloudimg-amd64.img
#===========================================================================
# Learning ETCD
#===========================================================================
# master01   2048     3      10.100.100.11    jammy-server-cloudimg-amd64.img
# master02   2048     3      10.100.100.12    jammy-server-cloudimg-amd64.img
# master03   2048     3      10.100.100.13    jammy-server-cloudimg-amd64.img
```

The installer creates this network for you, so **DO NOT** change the **10.100.100.** range. The network is created in **NAT** mode to avoid any conflicts.

#### Starting the VMs

This script creates everything that is needed.

```bash
sh deploy.sh
```

Connect to the newly created VM.

```bash
ssh root@master01
```

#### Removing the VMs

Remove the VMs when you finish the lab.

```bash
sh remove.sh
```

## 3) Deploying Kubernetes with Multiple Control Plane Nodes

After deploying the VMs, connect to **master01**, **master02** and **worker01**.

This setup deploys an internal **etcd**, maintained and managed by the **kubelet**.


```bash
ssh root@master01
cd /root/kubernetes-certifications/CKA/03-k8s/multiMaster
bash deploy.sh

kubectl get nodes

NAME       STATUS   ROLES           AGE     VERSION
master01   Ready    control-plane   47s     v1.34.4
```

After deploying **master01**, connect to **master02** and follow the same steps.

```bash
ssh root@master02
cd /root/kubernetes-certifications/CKA/03-k8s/multiMaster
bash deploy.sh
kubectl get nodes

NAME       STATUS   ROLES           AGE     VERSION
master01   Ready    control-plane   3m58s   v1.34.4
master02   Ready    control-plane   23s     v1.34.4
```

After deploying the **control plane nodes**, connect to **worker01** and follow the same steps.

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

## 4) Cluster Information

### Installed kubeadm Version

```bash
kubeadm version -o short
```

### Default Configuration Used by kubeadm init

```bash
kubeadm config print init-defaults
```

### Generating a Join Token

```bash
echo "$(kubeadm token create --print-join-command)" > join.sh

kubeadm join 10.100.100.10:6443 \
  --token yw814a.mk47hgqt1yayq26k \
  --discovery-token-ca-cert-hash sha256:7613f7a62eb387ebc300bdd56bcf35782cbf0fea5bc7e622d58bb2b364b08730
```
