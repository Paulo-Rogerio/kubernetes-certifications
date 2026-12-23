# 🚀 Restaurando o cluster do etcd

- [1) O etcd como um Static Pod](#1-o-etcd-como-um-static-pod)
- [1.1) Verificando o status do backup](#11-verificando-o-status-do-backup)
- [1.2) Limpeza do etcd](#12-limpeza-do-etcd)
- [1.3) Restaurando o backup do etcd](#13-restaurando-o-backup-do-etcd)
- [1.4) Substituindo os manifestos do etcd](#14-substituindo-os-manifestos-do-etcd)
- [1.5) Verificando a restauração](#15-verificando-a-restauração)


## 1) O etcd como um Static Pod

O procedimento abaixo remove todos os dados de todos os membros, o que torna o cluster inutilizável.

## 1.1) Verificando o status do backup

Verifique o status do backup. Como o backup foi feito no **master03**, este script detecta quando o backup está faltando no host atual e o copia para lá.

#### ***NOTA: Este script deve ser executado em cada nó.***

```bash
cd /root/kubernetes-certifications/CKA/02-etcd/etcd-manager/cluster/staticPod/restore

sh 01-status-backup.sh

+----------+----------+------------+------------+---------+
|   HASH   | REVISION | TOTAL KEYS | TOTAL SIZE | VERSION |
+----------+----------+------------+------------+---------+
| b54064ca |       13 |          8 |      20 kB |   3.6.0 |
+----------+----------+------------+------------+---------+
```

## 1.2) Limpeza do etcd

#### ***NOTA: AS ETAPAS ABAIXO PODEM SER EXECUTADAS A PARTIR DE QUALQUER MEMBRO. TODOS OS NÓS PODEM SE COMUNICAR ENTRE SI USANDO CHAVES SSH.***

O kubelet executa **o etcd** como um Static Pod. O script interrompe o serviço do **kubelet** e remove os dados armazenados em **/var/lib/etcd**.

O script executa isso em todos os membros do cluster (**master01**, **master02** e **master03**).

```bash
sh 02-cleanup.sh

○ kubelet.service - kubelet: The Kubernetes Node Agent
     Loaded: loaded (/lib/systemd/system/kubelet.service; enabled; vendor preset: enabled)
    Drop-In: /usr/lib/systemd/system/kubelet.service.d
             └─10-kubeadm.conf
             /etc/systemd/system/kubelet.service.d
             └─20-etcd-service-manager.conf, kubelet.conf
     Active: inactive (dead) since Tue 2026-02-17 15:16:10 -03; 10ms ago
       Docs: https://kubernetes.io/docs/
    Process: 15776 ExecStart=/usr/bin/kubelet --config=/etc/systemd/system/kubelet.service.d/kubelet.conf (code=exited, status=0/SUCCESS)
   Main PID: 15776 (code=exited, status=0/SUCCESS)
        CPU: 1min 40.132s
```


## 1.3) Restaurando o backup do etcd

A restauração deve ser feita **MEMBRO** por **MEMBRO**; portanto, é necessário conectar-se a cada membro e executar o script **03-rescue-backup.sh**.

Você pode iniciar a restauração em qualquer membro, já que **TODOS** eles já estão sem dados **do etcd**.

#### Restaurar cada membro individualmente


#### ***NOTA: Este script deve ser executado em cada nó.***

```bash
sh 03-rescue-backup.sh

2026-02-17T15:22:28-03:00	info	snapshot/v3_snapshot.go:305	restoring snapshot	{"path": "/backup/etcd.db", "wal-dir": "/var/lib/etcd/member/wal", "data-dir": "/var/lib/etcd", "snap-dir": "/var/lib/etcd/member/snap", "initial-memory-map-size": 10737418240}
2026-02-17T15:22:28-03:00	info	bbolt	backend/backend.go:203	Opening db file (/var/lib/etcd/member/snap/db) with mode -rw------- and with options: {Timeout: 0s, NoGrowSync: false, NoFreelistSync: true, PreLoadFreelist: false, FreelistType: , ReadOnly: false, MmapFlags: 8000, InitialMmapSize: 10737418240, PageSize: 0, NoSync: false, OpenFile: 0x0, Mlock: false, Logger: 0xc0000642d0}
2026-02-17T15:22:28-03:00	info	bbolt	bbolt@v1.4.3/db.go:321	Opening bbolt db (/var/lib/etcd/member/snap/db) successfully
2026-02-17T15:22:28-03:00	info	schema/membership.go:138	Trimming membership information from the backend...
2026-02-17T15:22:28-03:00	info	bbolt	backend/backend.go:203	Opening db file (/var/lib/etcd/member/snap/db) with mode -rw------- and with options: {Timeout: 0s, NoGrowSync: false, NoFreelistSync: true, PreLoadFreelist: false, FreelistType: , ReadOnly: false, MmapFlags: 8000, InitialMmapSize: 10737418240, PageSize: 0, NoSync: false, OpenFile: 0x0, Mlock: false, Logger: 0xc00051e018}
2026-02-17T15:22:28-03:00	info	bbolt	bbolt@v1.4.3/db.go:321	Opening bbolt db (/var/lib/etcd/member/snap/db) successfully
2026-02-17T15:22:28-03:00	info	membership/cluster.go:424	added member	{"cluster-id": "30dde90c3b4a982b", "local-member-id": "0", "added-peer-id": "6f9a16d488597713", "added-peer-peer-urls": ["https://10.100.100.11:2380"], "added-peer-is-learner": false}
2026-02-17T15:22:28-03:00	info	membership/cluster.go:424	added member	{"cluster-id": "30dde90c3b4a982b", "local-member-id": "0", "added-peer-id": "7371c966708fc406", "added-peer-peer-urls": ["https://10.100.100.13:2380"], "added-peer-is-learner": false}
2026-02-17T15:22:28-03:00	info	membership/cluster.go:424	added member	{"cluster-id": "30dde90c3b4a982b", "local-member-id": "0", "added-peer-id": "8cd2a87e18f78509", "added-peer-peer-urls": ["https://10.100.100.12:2380"], "added-peer-is-learner": false}
2026-02-17T15:22:28-03:00	info	bbolt	backend/backend.go:203	Opening db file (/var/lib/etcd/member/snap/db) with mode -rw------- and with options: {Timeout: 0s, NoGrowSync: false, NoFreelistSync: true, PreLoadFreelist: false, FreelistType: , ReadOnly: false, MmapFlags: 8000, InitialMmapSize: 10737418240, PageSize: 0, NoSync: false, OpenFile: 0x0, Mlock: false, Logger: 0xc0000647c8}
2026-02-17T15:22:28-03:00	info	bbolt	bbolt@v1.4.3/db.go:321	Opening bbolt db (/var/lib/etcd/member/snap/db) successfully
2026-02-17T15:22:28-03:00	info	snapshot/v3_snapshot.go:333	restored snapshot	{"path": "/backup/etcd.db", "wal-dir": "/var/lib/etcd/member/wal", "data-dir": "/var/lib/etcd", "snap-dir": "/var/lib/etcd/member/snap", "initial-memory-map-size": 10737418240}

```

## 1.4) Substituindo os manifestos do etcd

Agora que os dados foram restaurados, precisamos atualizar o manifesto **YAML** em todos os membros para que todos iniciem o cluster com o estado **new**.

O script também inicia o kubelet.

#### ***NOTA: Este script deve ser executado em cada nó.***

```bash
sh 04-replace-manifests.sh

Start Kubelet....
```

```bash
crictl ps
CONTAINER           IMAGE               CREATED             STATE               NAME                ATTEMPT             POD ID              POD                 NAMESPACE
ac1b857294cb0       a3e246e9556e9       35 seconds ago      Running             etcd                0                   44fbcf6b6bd97       etcd-master03       kube-system
```

## 1.5) Verificando a restauração

```bash
#!/usr/bin/env bash

cat > /root/etcdctl.env <<EOF
export ETCDCTL_ENDPOINTS=https://master01:2379,https://master02:2379,https://master03:2379
export ETCDCTL_CACERT=/etc/kubernetes/pki/etcd/ca.crt
export ETCDCTL_CERT=/etc/kubernetes/pki/etcd/peer.crt
export ETCDCTL_KEY=/etc/kubernetes/pki/etcd/peer.key
EOF

source /root/etcdctl.env
etcdctl member list --write-out=table
echo
echo
etcdctl endpoint health --write-out=table
echo
echo
etcdctl endpoint status --write-out=table

+------------------+---------+----------+----------------------------+----------------------------+------------+
|        ID        | STATUS  |   NAME   |         PEER ADDRS         |        CLIENT ADDRS        | IS LEARNER |
+------------------+---------+----------+----------------------------+----------------------------+------------+
| 6f9a16d488597713 | started | master01 | https://10.100.100.11:2380 | https://10.100.100.11:2379 |      false |
| 7371c966708fc406 | started | master03 | https://10.100.100.13:2380 | https://10.100.100.13:2379 |      false |
| 8cd2a87e18f78509 | started | master02 | https://10.100.100.12:2380 | https://10.100.100.12:2379 |      false |
+------------------+---------+----------+----------------------------+----------------------------+------------+


+-----------------------+--------+-------------+-------+
|       ENDPOINT        | HEALTH |    TOOK     | ERROR |
+-----------------------+--------+-------------+-------+
| https://master03:2379 |   true |  9.071282ms |       |
| https://master01:2379 |   true | 16.339434ms |       |
| https://master02:2379 |   true | 17.009107ms |       |
+-----------------------+--------+-------------+-------+


+-----------------------+------------------+---------+-----------------+---------+--------+-----------------------+-------+-----------+------------+-----------+------------+--------------------+--------+--------------------------+-------------------+
|       ENDPOINT        |        ID        | VERSION | STORAGE VERSION | DB SIZE | IN USE | PERCENTAGE NOT IN USE | QUOTA | IS LEADER | IS LEARNER | RAFT TERM | RAFT INDEX | RAFT APPLIED INDEX | ERRORS | DOWNGRADE TARGET VERSION | DOWNGRADE ENABLED |
+-----------------------+------------------+---------+-----------------+---------+--------+-----------------------+-------+-----------+------------+-----------+------------+--------------------+--------+--------------------------+-------------------+
| https://master01:2379 | 6f9a16d488597713 |   3.6.5 |           3.6.0 |   20 kB |  16 kB |                   20% |   0 B |      true |      false |         2 |         10 |                 10 |        |                          |             false |
| https://master02:2379 | 8cd2a87e18f78509 |   3.6.5 |           3.6.0 |   20 kB |  16 kB |                   20% |   0 B |     false |      false |         2 |         10 |                 10 |        |                          |             false |
| https://master03:2379 | 7371c966708fc406 |   3.6.5 |           3.6.0 |   20 kB |  16 kB |                   20% |   0 B |     false |      false |         2 |         10 |                 10 |        |                          |             false |
+-----------------------+------------------+---------+-----------------+---------+--------+-----------------------+-------+-----------+------------+-----------+------------+--------------------+--------+--------------------------+-------------------+
```
