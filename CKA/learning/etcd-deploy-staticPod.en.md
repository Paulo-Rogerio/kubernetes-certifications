# 🚀 Learning etcd

- [1) VM Requirements](#1-vm-requirements)
- [2) Starting the VMs](#2-starting-the-vms)
- [3) etcd as a Static Pod](#3-etcd-as-a-static-pod)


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
```

#### Default Password for All VMs

All VMs have a default password, already set in cloud-init: **123456**.

## 2) Starting the VMs

[Clone the repository](https://github.com/Paulo-Rogerio/kubernetes-certifications.git) and go to the **01-kvm** directory. In this directory, you will find a **hosts.txt** file, which defines how many hosts your lab will have.

```bash
#=================================================================
# Learning K8S
#=================================================================
# master01    2048  3  10.100.100.11  noble-server-cloudimg-amd64.img
# worker01    2048  3  10.100.100.20  noble-server-cloudimg-amd64.img

#=================================================================
# Learning ETCD
#=================================================================
master01  2048  3  10.100.100.11  noble-server-cloudimg-amd64.img
master02  2048  3  10.100.100.12  noble-server-cloudimg-amd64.img

#=================================================================
# Learning K8S - MultiMaster
#=================================================================
# master01    2048  3  10.100.100.11  noble-server-cloudimg-amd64.img
# master02    2048  3  10.100.100.12  noble-server-cloudimg-amd64.img
# worker01    2048  3  10.100.100.20  noble-server-cloudimg-amd64.img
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

## 3) etcd as a Static Pod


After deploying the VMs, connect to **master01** and **master02**. In this lab, we will deploy an internal **etcd**, maintained and managed by **Kubernetes** as a **Static Pod**.


Connect to master01:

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

#### NOTE: The same script is used on both nodes.

Connect to master02 and follow the same steps.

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
