# 🚀 Menu

- [Kubernetes Architecture - Components](#-kubernetes-architecture---components)
- [Kubernetes Architecture - Terminology](#-kubernetes-architecture---terminology)
- [Kubernetes Architecture - Setup](#-kubernetes-architecture---setup)
- [Command Line - Contexts](#-command-line---contexts)
- [Command Line - Nodes](#-command-line---nodes)
- [Command Line - Exploring the API](#-command-line---exploring-the-api)
- [Command Line - Labels vs Annotations](#-command-line---labels-vs-annotations)
- [Command Line - Helm Charts](#-command-line---helm-charts)
- [Command Line - Kustomize](#-command-line---kustomize)
- [Create Object - Pod / StaticPod](#-create-object---pod--staticpod)
- [Create Object - Pod / Init Containers](#-create-object---pod--init-containers)
- [Create Object - Pod / Priority & Preemption](#-create-object---pod--priority--preemption)
- [Create Object - Pod / Replace Entrypoint](#-create-object---pod--replace-entrypoint)
- [Create Object - Pod / Multi-Container Pods](#-create-object---pod--multi-container-pods)
- [Create Object - Pod / Accessing a Pod Without kubectl via nsenter](#-create-object---pod--accessing-a-pod-without-kubectl-via-nsenter)
- [Create Object - Pod / Lifecycle](#-create-object---pod--lifecycle)
- [Create Object - Pod / Debugging with Ephemeral Containers](#-create-object---pod--debugging-with-ephemeral-containers)
- [Create Object - Namespace](#-create-object---namespace)
- [Create Object - Deployment](#-create-object---deployment)
- [Create Object - Scale Deployment](#-create-object---scale-deployment)
- [Create Object - Resource Requests](#-create-object---resource-requests)
- [Create Object - Resource Limits](#-create-object---resource-limits)
- [Create Object - ReplicaSet](#-create-object---replicaset)
- [Create Object - ReplicaSet Rollout](#-create-object---replicaset-rollout)
- [Create Object - Rollout maxSurge / maxUnavailable](#-create-object---rollout-maxsurge--maxunavailable)
- [Create Object - Liveness / Readiness Probes](#-create-object---liveness--readiness-probes)
- [Create Object - DaemonSet](#-create-object---daemonset)
- [Create Object - StatefulSet](#-create-object---statefulset)
- [Create Object - PDB / PodDisruptionBudget](#-create-object---pdb--poddisruptionbudget)
- [Create Object - Jobs](#-create-object---jobs)
- [Create Object - CronJobs](#-create-object---cronjobs)
- [Create Object - Services ClusterIP](#-create-object---services-clusterip)
- [Create Object - Services NodePort](#-create-object---services-nodeport)
- [Create Object - Services LoadBalancer](#-create-object---services-loadbalancer)
- [Create Object - Services ExternalName](#-create-object---services-externalname)
- [Create Object - Services Headless Service](#-create-object---services-headless-service)
- [Create Object - kubectl proxy](#-create-object---kubectl-proxy)
- [Create Object - Ingress Controller](#-create-object---ingress-controller)
- [Create Object - Ingress Multiple Paths](#-create-object---ingress-multiple-paths)
- [Create Object - Ingress Error 503](#-create-object---ingress-error-503)
- [Create Object - Ingress TLS](#-create-object---ingress-tls)
- [Create Object - Gateway API](#-create-object---gateway-api)
- [Create Object - Service Mesh](#-create-object---service-mesh)
- [Create Object - IPVS vs iptables](#-create-object---ipvs-vs-iptables)
- [Create Object - Traffic Policy](#-create-object---traffic-policy)
- [Create Object - Deployment Strategies](#-create-object---deployment-strategies)
- [Create Object - Deploy Canary](#-create-object---deploy-canary)
- [Create Object - Deploy Blue Green](#-create-object---deploy-blue-green)
- [Create Object - ConfigMap vs Secrets](#-create-object---configmap-vs-secrets)
- [Create Object - ConfigMap](#-create-object---configmap)
- [Create Object - ConfigMap Vhost Ingress](#-create-object---configmap-vhost-ingress)
- [Create Object - Secrets](#-create-object---secrets)
- [Create Object - Storage PV](#-create-object---storage-pv)
- [Create Object - Storage Local Ephemeral Volumes](#-create-object---storage-local-ephemeral-volumes)
- [Create Object - Storage PVC](#-create-object---storage-pvc)
- [Create Object - Storage PVC ResourceQuota](#-create-object---storage-pvc-resourcequota)
- [Create Object - Storage StorageClass](#-create-object---storage-storageclass)
- [Create Object - Storage Access Modes](#-create-object---storage-access-modes)
- [Create Object - Storage CSIDriver](#-create-object---storage-csidriver)
- [Create Object - Storage / Policy Delete Vs Policy Retain](#-create-object---storage--policy-delete-vs-policy-retain)
- [Create Object - Storage / Policy Retain using PV and PVC Manually](#-create-object---storage--policy-retain-using-pv-and-pvc-manually)
- [Create Object - Storage / Policy Retain using StorageClass](#-create-object---storage--policy-retain-using-storageclass)
- [Create Object - Storage / Recover PVC / Attach PVC to an Existing PV](#-create-object---storage--recover-pvc--attach-pvc-to-an-existing-pv)
- [Create Object - Storage / Re-Create PV and Attach PVC to Existing Data](#-create-object---storage--re-create-pv-and-attach-pvc-to-existing-data)
- [Create Object - HPA / VPA](#-create-object---hpa--vpa)
- [Create Object - CNI](#-create-object---cni)
- [Create Object - DNS](#-create-object---dns)
- [Create Object - RBAC / CRB / RB](#-create-object---rbac--crb--rb)
- [Create Object - RBAC / Create User](#-create-object---rbac--create-user)
- [Create Object - RBAC / Create Context](#-create-object---rbac--create-context)
- [Create Object - RBAC / Configuring Authorization](#-create-object---rbac--configuring-authorization)
- [Create Object - RBAC / Role ServiceAccount + RoleBindings](#-create-object---rbac--role-serviceaccount--rolebindings)
- [Create Object - Affinity / Node-Selector Labels](#-create-object---affinity--node-selector-labels)
- [Create Object - Affinity / Node-Affinity](#-create-object---affinity--node-affinity)
- [Create Object - Affinity / Pod-Affinity](#-create-object---affinity--pod-affinity)
- [Create Object - Affinity / PodAntiAffinity](#-create-object---affinity--podantiaffinity)
- [Create Object - Affinity / Tolerations](#-create-object---affinity--tolerations)
- [Create Object - Affinity / Pod Topology Spread Constraints](#-create-object---affinity--pod-topology-spread-constraints)
- [Create Object - CRD](#-create-object---crd)
- [Create Object - Aggregated API](#-create-object---aggregated-api)
- [Create Object - Operator](#-create-object---operator)
- [Kubernetes Secure - Authentication Methods](#-kubernetes-secure---authentication-methods)
- [Kubernetes Secure - Authorization](#-kubernetes-secure---authorization)
- [Kubernetes Secure - RBAC](#-kubernetes-secure---rbac)
- [Kubernetes Secure - Admission Controllers](#-kubernetes-secure---admission-controllers)
- [Kubernetes Secure - Security Contexts](#-kubernetes-secure---security-contexts)
- [Kubernetes Secure - Network Policies](#-kubernetes-secure---network-policies)
- [Kubernetes Secure - High Availability](#-kubernetes-secure---high-availability)
- [Cluster Upgrade - Tools and Best Practices](#-cluster-upgrade---tools-and-best-practices)
- [Cluster Upgrade - Control Plane / Masters](#-cluster-upgrade---control-plane--masters)
- [Cluster Upgrade - Data Plane / Workers](#-cluster-upgrade---data-plane--workers)
- [Cluster Upgrade - Maintenance on Cluster Members](#-cluster-upgrade---maintenance-on-cluster-members)
- [Tips - CrashLoopBackOff](#-tips---crashloopbackoff)
- [Tips - ImagePullBackOff](#-tips---imagepullbackoff)
- [Tips - Node NotReady](#-tips---node-notready)
- [Exploring the Documentation - Kubectl](#-exploring-the-documentation---kubectl)
- [Plugins](#-plugins)

# 🚀 Kubernetes Architecture - Components

![alt text](assets/architecture/kubernetes-architecture.png "kubernetes architecture")

[Menu](#-menu)

# 🚀 Kubernetes Architecture - Terminology

```bash

👉 Control Plane
# The control plane hosts several critical components, including the API server, scheduler, controller managers,
# and a storage system responsible for maintaining the persistent state of the cluster, container configurations, and networking settings.

👉 Node
# Every Kubernetes node, whether it is a control plane node or a worker node, runs three core components:
# - the kubelet
# - kube-proxy
# - a container runtime, such as containerd or CRI-O.
#
# Note:
# The Konnectivity service, introduced as a beta feature in Kubernetes v1.18,
# enhances network efficiency by separating user-initiated traffic from server-initiated traffic.
#
# Key responsibilities of the kubelet:

• Processes PodSpecs: Accepts and interprets PodSpecs from the kube-apiserver.

• Monitors Resource Availability: Ensures that storage, Secrets, and ConfigMaps are correctly provisioned before deployment.

• Mounts Volumes: Ensures persistent or ephemeral storage volumes are mounted to the Pod as specified.

• Handles Secrets and ConfigMaps: Retrieves and injects configuration data and secrets securely into the Pod environment.

• Communicates with the Container Runtime: Passes the necessary instructions to the container runtime engine
  (e.g., containerd or CRI-O) to start and manage containers.

👉 Pod
# A pod consists of one or more containers that share an IP address, storage access, and a namespace.
# A Pod can contain multiple containers that are tightly coupled and need to share storage volumes, networking, or runtime context.
# All containers in a Pod start in parallel, which means their startup order is not guaranteed.
# Networking within a Pod is also shared. Each Pod is assigned a single IP address, which is used by all containers inside it.
#
# How does IP reservation happen?
# As with all Pods, there is also a hidden pause container, which is responsible for reserving the Pod’s IP address
# and setting up its network namespace before the application and sidecar containers start.

👉 API Server
# The API server is the primary interface for interacting with Kubernetes.
# Users can communicate with it using kubectl (a local client), by developing custom clients, or by running curl commands.
# The kube-apiserver on the control plane acts as the cluster’s front end and sole gateway to etcd, ensuring all changes flow through it for consistency.
# On worker nodes, the kubelet applies configurations, manages pods, and reports status back to the control plane.
# It processes all API requests, validates them, and configures data for API objects such as Pods, Services, and Deployments.
# All updates to etcd pass through the kube-apiserver, which serializes requests to prevent conflicts.
#
# For example, if two simultaneous requests attempt to update the same value, the first succeeds,
# while the second receives an HTTP 409 error due to a version mismatch.

👉 Kube-Scheduler
# When a request to run a container is received, the kube-scheduler processes the pod specification (podSpec)
# and assigns the workload to a suitable worker node. In short: it chooses which node the Pod will run on.
# The kube-scheduler determines the optimal placement of Pods across worker nodes.
# It evaluates factors such as resource availability (e.g., CPU, memory, or storage volumes), node labels,
# taints and tolerations, and quota restrictions to assign Pods to nodes.

• Scoring Stage

# Once the scheduler has a list of eligible nodes, it ranks them to determine the best node for the Pod.
# Each node is assigned a score based on the scheduler’s default configuration or custom policies.

• Plugins

# To implement scheduling logic at these extension points, Kubernetes uses plugins.
# A plugin provides a particular scheduling behavior (for example, filtering nodes based on resource availability or
# scoring nodes based on affinity rules).
# By enabling or disabling plugins at different extension points, you can fine-tune how Pods are placed across nodes.

• Profile

# A profile defines how the kube-scheduler should behave by specifying which plugins run
# at different extension points in the scheduling process.
# Each profile allows you to tailor the scheduling process for specific workloads by enabling, disabling, or adjusting plugins.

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

• queueSort – Orders Pods in the scheduling queue (only one plugin can be active).

• preFilter – Performs initial checks on Pods or the cluster, potentially marking Pods as unschedulable.

• filter – Eliminates nodes that cannot run a Pod.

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

• postFilter – Handles cases where no nodes pass the Filter stage, potentially enabling preemption.

• preScore – Prepares data for scoring nodes.

• score – Assigns scores to nodes to determine the best fit for a Pod.

• reserve – Reserves resources on the selected node before binding.

• permit – Approves or denies scheduling decisions based on custom policies.

• preBind – Performs tasks before binding a Pod to a node.

• bind – Performs the actual binding of the Pod to the node.

• postBind – Performs tasks after binding a Pod.

• multiPoint – Allows plugins to operate across multiple extension points for advanced customization.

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

# A Pod can select this profile via schedulerName.

apiVersion: v1
kind: Pod
metadata:
  name: teste
spec:
  schedulerName: custom-scheduler
  containers:
    - name: nginx
      image: nginx

# Filter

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

# All profiles run in the same scheduler process and share its infrastructure.
# Each Pod indicates which scheduler profile should process it.

👉 Kube-controller-manager
# The kube-controller-manager is a core control loop daemon that continuously monitors the cluster’s state via the kube-apiserver.

👉 Kubelet

# It is a system process (often managed by systemd), not a container, responsible for receiving pod specifications,
# downloading necessary resources, and coordinating with the local container runtime
# (e.g., containerd or another compatible engine) to manage container execution.

👉 Kube-proxy

# It works together with the network plugin to establish and manage networking rules,
# enabling communication between containers within the cluster and facilitating external access when required.

👉 Operators

# Operators increase the cluster’s ability to handle complex workloads efficiently.
# They enable you to manage applications or resources with the same declarative model that Kubernetes applies to native objects.
# They extend the cluster API.
# An Operator is a custom controller that watches custom resources (CRDs) and automatically performs actions to maintain an application in the desired state.
# Example:
# You’ve deployed a new application in Kubernetes, but your Pods don’t match the desired replicas defined in your Deployment.
# Which Kubernetes component is responsible for fixing this automatically?
# A: The Deployment controller. It manages ReplicaSets, which in turn manage the creation and scaling of Pods based on a shared PodSpec.

👉 Init Containers
# Init Containers are specialized containers that run to completion before the main application containers start.
# They are meant to perform setup tasks or verify conditions necessary for the application to operate correctly.

👉 Services
# They provide a stable way to expose applications running within the cluster, either to other applications inside the cluster or to external users.
# Each Service gets a persistent virtual IP address that routes traffic to the appropriate Pods behind the scenes.
# This abstraction ensures that clients do not need to track the ever-changing IPs of individual Pods.

👉 Namespaces and Quotas
# Namespaces in Kubernetes serve to isolate objects for resource control and multi-tenancy.
# Some objects exist at the cluster level, while others are confined to a single namespace.
# Because namespaces segment resources, Pods must use Services to communicate across namespaces.
#
# Namespaces provide a way to organize resources within a Kubernetes cluster, enabling you to partition a single cluster into virtual clusters.
# This is particularly useful for multi-tenant environments or separating development, testing, and production workloads.
#
# Resource quotas, applied within namespaces, allow you to limit the amount of CPU, memory, or other resources that can be consumed,
# ensuring fair resource allocation and preventing any single workload from overwhelming the cluster.
#
# A ResourceQuota can be applied at the namespace level to define hard limits on various resource types,
# including CPU, memory, storage, and object counts (e.g., the number of Pods, Services, or PersistentVolumeClaims).
# This is very useful for multi-tenant environments where resource fairness and isolation are required.

👉 Networking and Policies
# Kubernetes defines the following key networking requirements for pod-to-pod communication:

• All Pods must be able to communicate with each other across nodes without restrictions.

• All nodes must be able to communicate with all Pods in the cluster.

• No Network Address Translation (NAT) should be used.

#
# Network policies further enhance security and control by defining rules for how Pods communicate with each other,
# allowing you to restrict traffic based on labels, namespaces, or other criteria.

• Cilium is an eBPF-based networking and security platform that provides advanced networking, security, and observability features.

• Flannel offers a simple overlay network for basic pod-to-pod connectivity.

• Calico supports robust network policies and hybrid cloud deployments.

• Multus enables multiple network interfaces per pod for complex use cases.

| CNI         | Pod-to-Pod Connectivity | NetworkPolicy    | Notes                                                                                |
| ----------- | ----------------------- | ---------------- | ------------------------------------------------------------------------------------ |
| **Cilium**  |  ✅                     | ✅               | eBPF-based implementation with advanced security and observability features.         |
| **Calico**  |  ✅                     | ✅               | One of the most established NetworkPolicy implementations; can use iptables or eBPF. |
| **Flannel** |  ✅                     | ❌ (not native)  | Focused on providing a simple overlay network.                                       |
| **Multus**  | Not a primary CNI       | No               | Meta-plugin: only lets you attach multiple network interfaces to a Pod.              |

👉 StorageClass
# Kubernetes provides flexible storage options to support stateful applications.
# Persistent storage is managed through constructs like Persistent Volumes (PVs) and Persistent Volume Claims (PVCs),
# which allow Pods to access storage resources dynamically.

👉 Cloud-controller-manager
# The cloud-controller-manager was introduced to handle cloud-specific tasks previously managed by the kube-controller-manager,
# enabling faster integration with external cloud providers without modifying the core Kubernetes logic.
# Note:
# To enable the cloud-controller-manager, each kubelet must use the --cloud-provider=external flag.
# The kube-controller-manager includes several built-in controllers,
# and additional functionality can be introduced via Custom Resource Definitions (CRDs).


👉 ReplicaSet
# The default and most feature-rich operator for managing containers is a Deployment,
# which does not directly control pods but instead manages ReplicaSets.
# A ReplicaSet ensures that the required number of pods is maintained by creating or terminating them based on the PodSpec.

```

[Menu](#-menu)

# 🚀 Kubernetes Architecture - Setup

- [Single Control Plane Node](https://github.com/Paulo-Rogerio/kubernetes-certifications/blob/main/CKA/learning/k8s-singleMaster.en.md)
- [Multiple Control Plane Nodes (HA)](https://github.com/Paulo-Rogerio/kubernetes-certifications/blob/main/CKA/learning/k8s-multiMaster.en.md)

```bash
# Manual Setup (for learning)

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

#*************** Save This Info to Join Nodes ****************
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

# 🚀 Command Line - Contexts

```bash
k config get-contexts
k config set-context <name-context> --namespace='<namespace>'
k config set-context kubernetes-admin@kubernetes --namespace='metallb-system'
k config set-context kubernetes-admin@kubernetes --namespace=''
k config use-context estagiario

# Applies to the current context
k config set-context --current --namespace=default

# Show which user is authenticated
k auth whoami


# SelfSubjectAccessReview
# This API checks permissions for the requesting user, useful for verifying your own access or delegating tasks.
k auth can-i get pods

# LocalSubjectAccessReview
# This API evaluates permissions for a specific user or group within a single namespace, ideal for namespace-specific checks.
# Check whether user r can see pods
k auth can-i get pods --as=r
k auth can-i list pods --as=r

# To verify permissions for another user, such as bob, use the --as flag.
kubectl auth can-i create deployments
kubectl auth can-i create deployments --as bob
kubectl auth can-i create deployments --as bob --namespace developer

# SelfSubjectRulesReview
# This API lists all allowed actions for a user within a specified namespace, providing a comprehensive view of their permissions.
# List permissions
kubectl auth can-i --list --namespace dev


# View kubeconfig
kubectl config view

# Merge 2 kubeconfig files
KUBECONFIG=~/.kube/config:~/.kube/kube_outro_cluster_config kubectl config view --flatten > ~/.kube/kube-merge

# AWS ( EKS )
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

# 🚀 Command Line - Nodes

```bash
k get nodes

# Node IPs
k get nodes -o wide

# Node manifests (YAML)
k get nodes -o yaml

# Requires Metrics Server.
# Having MetalLB deployed allows you to use ExternalIP
k top nodes

helm repo add metrics-server https://kubernetes-sigs.github.io/metrics-server/
helm repo update
helm upgrade \
  --install \
  --namespace kube-system \
  --create-namespace metrics-server metrics-server/metrics-server \
  --set-string args[0]=--kubelet-insecure-tls \
  --set-string args[1]="--kubelet-preferred-address-types=InternalIP\,Hostname\,ExternalIP"

# Set a label
nodes=$(k get nodes --no-headers | awk '$3 == "<none>" {print $1}')
for i in ${nodes[@]}
do
  k label node ${i} node-role.kubernetes.io/worker=""
done

# Stop scheduling new Pods on the worker (cordon), then allow it again (uncordon)
k cordon worker01
k uncordon worker01
```
[Menu](#-menu)

# 🚀 Command Line - Exploring the API

```bash
# Highest verbosity level
k get pods -A -v9

# Viewing the Certificates
k config view --raw -o jsonpath='{.users[?(@.name=="kind-prgs")].user.client-certificate-data}' \
| base64 -d \
| openssl x509 -text -noout

# Extracting Certificates
base64 -d <<< $(k config view --raw -o jsonpath='{.users[?(@.name=="kind-prgs")].user.client-key-data}') > prgs.key

base64 -d <<< $(k config view --raw -o jsonpath='{.users[?(@.name=="kind-prgs")].user.client-certificate-data}') > prgs.crt

base64 -d <<< $(k config view --raw -o jsonpath='{.clusters[?(@.name=="kind-prgs")].cluster.certificate-authority-data}') > ca.crt

port=$(docker inspect prgs-control-plane \
  --format='{{(index (index .NetworkSettings.Ports "6443/tcp") 0).HostPort}}')

curl --cacert ca.crt --cert prgs.crt --key prgs.key  "https://127.0.0.1:${port}/api/v1/pods?limit=500"

# Querying the API
k config view --raw -o jsonpath='{.users[0].user.client-certificate-data}' | base64 -d > /tmp/cert.crt
k config view --raw -o jsonpath='{.users[0].user.client-key-data}' | base64 -d > /tmp/cert.key
curl \
  -k \
  --cert /tmp/cert.crt \
  --key /tmp/cert.key \
  --cacert /etc/kubernetes/pki/ca.crt \
  https://127.0.0.1:6443/api/v1/pods?limit=500

openssl x509 -in /tmp/cert.crt -text

# Create a Pod via curl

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

# Querying anonymous routes
curl -k https://127.0.0.1:6443/version
curl -k https://127.0.0.1:6443/healthz
curl -k https://127.0.0.1:6443/livez
curl -k https://127.0.0.1:6443/readyz

# Check whether the cluster accepts anonymous requests
cat /etc/kubernetes/manifests/kube-apiserver.yaml | grep anonymous

# List Pods
k get pod

# List all Pods
k get pod -A

# Extract manifests
k get pods -n kube-system etcd-master01 -o json
k get pods -n kube-system etcd-master01 -o yaml

# Labels
k get pod -A --show-labels
k get pod -n kube-system etcd-master01
k get pod -A -l <label>=<value>
k get pod -A -l component=etcd

# Pod IPs
k get pod -A -o wide

# "Watch" changes in real time.
k get pod -A -w

k edit pod -n kube-system etcd-master01
k describe pod -n kube-system etcd-master01
k delete pod -n kube-system etcd-master01

# Logs
k logs -n <namespace> <pod>
k logs -n kube-system etcd-master01

# Enable verbose output, showing the underlying API calls
kubectl -v
kubectl --v=10 get pods firstpod

# Open a shell in a container
k exec -it -n <namespace> <pod> -- bash
k exec -it -n kube-flannel kube-flannel-ds-77m55 -- bash
k exec -it -n kube-flannel kube-flannel-ds-77m55 -- bash -c "pwd; ls"

# Install strace
sudo apt install -y strace
kubectl get endpoints
strace -e openat kubectl get endpoints

# The results are cached in /home/paulo/.kube/cache/discovery/<cluster-name>
cd /home/paulo/.kube/cache/discovery/master01
ls
find .

# Exploring the API structure
cat v1/serverresources.json | jq
cat v1/serverresources.json | jq | grep kind

# API versioning levels
# Alpha:
👉 Features are considered experimental, disabled by default, and may contain significant bugs.
👉 They are not guaranteed to be backward compatible, and functionality may change or disappear entirely between releases.

# Beta:
👉 They are expected to support backward compatibility as they evolve, although occasional issues and bugs may still arise.

# Stable:
👉 Stable APIs are identified by a version number alone, such as v1. These APIs are considered production-ready and are fully supported.

kubectl get --raw /apis

# It only lists:
# - API groups
# - available versions
# - the preferred version of each group

# Then, to discover the resources of a specific group, you query another endpoint:
kubectl get --raw /apis/apps/v1

# Generate a JSON Web Token (JWT), issued by the API server, for the default ServiceAccount of the current namespace.
export token=$(kubectl create token default)

curl https://localhost:6443/apis --header "Authorization: Bearer $token" -k

base64 -d <<< $token
{"alg":"RS256","kid":"QKfMtxXyVfRFlBa9QSFO2TMxfcM_6qhd5QT6A3Rz_dw"}

curl https://k8scp:6443/apis --header "Authorization: Bearer $token" -k
curl https://k8scp:6443/api/v1 --header "Authorization: Bearer $token" -k
curl https://k8scp:6443/api/v1/namespaces --header "Authorization: Bearer $token" -k

# Using kubectl proxy
kubectl proxy -h
kubectl proxy --api-prefix=/ &
curl http://127.0.0.1:8001/api/

```

[Menu](#-menu)

# 🚀 Command Line - Labels vs Annotations

```bash
# Annotations in Kubernetes are metadata in the form of key-value pairs used to store additional
# information that is not used to filter or select objects.
#
# Main features:
- Flexible content: allows long, structured, human-readable text.

# Common data:
- Records versions, history, timestamps and contacts (such as the creator's email).

# Integration:
- Stores links and references to systems outside Kubernetes.

# Difference from Labels:
- Labels: short identifiers used to search, filter and organize resources.
- Annotations: detailed information used by tools, automation and teams, with no effect on selection.

# Note: Using annotations effectively helps improve observability, makes automation more powerful,
and supports smoother integration with external tools.

End users do not query by annotations, but Prometheus uses them internally for automation and target discovery (Service Discovery).

Example: Automatic Target Discovery (Scraping)
prometheus.io/scrape: "true" Tells Prometheus: "Metrics can be scraped from this Pod"
prometheus.io/port: "8080" Specifies the port where the metrics are exposed.
prometheus.io/path: "/metrics" Specifies the HTTP path of the metrics endpoint.

Example:
kubectl annotate pods --all description='Production Pods' -n prod

# To update an existing annotation, include the --overwrite flag to avoid errors.

kubectl annotate --overwrite pod webpod description="Old Production Pods" -n prod

kubectl create deploy ghost --image=ghost
kubectl annotate deployment/ghost kubernetes.io/change-cause="kubectl create deploy ghost --image=ghost"


```

[Menu](#-menu)

# 🚀 Command Line - Helm Charts

```bash
#
# A Chart is a collection of files to deploy an application.
# It is a collection of Kubernetes manifests bundled with metadata and templates.
# A good place to start is Artifact Hub (https://artifacthub.io/packages/search), with charts provided by vendors, or you can write your own.
# Search the current Charts in the Artifact Hub for available stable echo servers.
# Repos change often, so the following output may be different from what you see.
#

# In which scenarios is a Helm Chart not recommended?
#
# Example: automatically creating cluster-wide PersistentVolumes

# A PersistentVolume represents a physical or logical resource of the cluster (NFS, iSCSI, Fiber Channel, local disk, Ceph, etc.)
# The application should only request storage via a PersistentVolumeClaim (PVC).
# A PV is a shared cluster resource.
#
# A PV can be consumed by different workloads (depending on the access mode).
#
# Imagine a Chart that creates:

kind: PersistentVolume
metadata:
  name: nfs-pv

Error: persistentvolumes "nfs-pv" already exists

# Dynamic provisioning exists precisely to avoid this.

StorageClass
        │
        ▼
PVC --------> CSI Driver
                  │
                  ▼
             PersistentVolume

# The application should only create:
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

# NOTES:

# What is the difference between template and include?

{{ template "fullname" . }} => Template executes a named template and writes the result directly to the output.

{{ include "fullname" . }} => Include does exactly the same rendering, but returns a string. This means you can pipe this string to other functions.

# Example:
{{ include "fullname" . | upper }}
{{ include "fullname" . | lower }}
{{ include "fullname" . | replace "-" "_" }}
{{ include "fullname" . | quote }}

#--------------------------
# Build
.Release.Name       = api
<CHART_PATH>        = backend
.Chart.Name         = backend (comes from Chart.yaml, not from the folder name)
.Values.environment = production

# Usage
helm install <RELEASE_NAME> <CHART_PATH>
helm install api backend --set environment=production

#--------------------------
Rendered result:

metadata:
  name: api-backend-production

#********************************************
# Search charts in the added repositories
helm search repo gitlab

# Search Redis charts on Artifact Hub
helm search hub redis

# Add repositories
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo add gitlab https://charts.gitlab.io
helm repo add ealenn https://ealenn.github.io/charts

# After adding a repository, run update.
helm repo update

# List existing repositories
helm repo list

# Search for a specific chart
helm search repo gitlab/gitlab-runner

# Render the YAML locally
helm template frontend -n production .

# Download
helm pull gitlab/gitlab-runner --untar
cd gitlab-runner
ls

# The --debug option will create a lot of output. The output will typically suggest ways to access the software.
helm upgrade -i tester ealenn/echo-server --debug
helm upgrade -i tester ealenn/echo-server --dry-run --debug

# Remove
helm uninstall tester

find $HOME -name *echo*
~/.cache/helm/repository/echo-server-0.5.0.tgz

# Add the Metrics Server repository
helm repo add metrics-server https://kubernetes-sigs.github.io/metrics-server/

# Download
helm pull metrics-server/metrics-server --untar

# Option 1
#
# Edit values.yaml
# Default values for metrics-server.
# This is a YAML-formatted file.
# Declare variables to be passed into your templates.
image:
  repository: registry.k8s.io/metrics-server/metrics-server
##
defaultArgs:
  - --cert-dir=/tmp
  - --kubelet-preferred-address-types=InternalIP,ExternalIP,Hostname
  - --kubelet-use-node-status-port
  - --metric-resolution=15s
  - --kubelet-insecure-tls    # <---- add this line

# Option 2
#
# Pass the values on the command line
helm install \
  --namespace kube-system \
  --create-namespace metrics-server metrics-server/metrics-server \
  --set-string args[0]=--kubelet-insecure-tls \
  --set-string args[1]="--kubelet-preferred-address-types=InternalIP\,Hostname\,ExternalIP"

kubectl get pods -n kube-system | grep metrics
```

[Menu](#-menu)

# 🚀 Command Line - Kustomize

```bash
#
# To preview the rendered YAML after applying Kustomize, you can use something like:
#
kubectl kustomize ./dir

# To apply the customized resources directly to your cluster, you can do:
kubectl apply -k ./dir

# The kustomization.yaml file defines the resources (Kubernetes manifests such as deployment.yaml or service.yaml) you want to manage and the modifications
# (instructions for customizing these resources) you want to apply to them.

# Kustomize promotes modularity by organizing configurations into bases and overlays.

# Base
# These are directories that contain the shared, common configuration for an application.
# For example, a Deployment definition that should be consistent across all environments.

# Overlays
# They allow you to apply environment-specific changes without duplicating or editing the base files.
# For instance, a development overlay might increase replica counts or update image tags, while a production overlay keeps them stable.

# To modify resources, Kustomize supports several powerful mechanisms.

# Patches
# They allow fine-grained changes to specific resources, such as adding a new environment variable or modifying a single field.
# Kustomize supports two types of patches:
# strategic merge patches (they allow you to modify specific fields in a resource, such as updating replicas or adding environment variables).
# JSON patches (JSON 6902) (they allow you to apply precise, low-level changes using the JSON patch syntax).

# Transformers
# They apply broad, consistent modifications across multiple resources, such as injecting a label or annotation into every object in a deployment.

# Generators
# They create resources dynamically, such as ConfigMaps or Secrets, often from literal values or external files at deployment time. This ensures sensitive or environment-specific data can be managed without hardcoding it into YAML.

# To ensure maintainability and scalability, organize your Kustomize files into a clean hierarchy with separate base and overlay directories.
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

# base     -> provides the shared structure that every environment needs,
#             i.e. what is common to all deployments.

# overlays -> provides environment-specific changes.
#
# The ( name: goapp ) entry in base/kustomization.yaml is an alias (goapp) that is
# referenced by each environment's kustomization.

# Overlays define what will be replaced at build time.
# In this example, a complete resource is added (the namespace),
# while only part of another resource is patched (the deployment).


#-----------------------------------
# Base Deployment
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
# Base Service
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
# Base Kustomization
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
# Overlay Kustomization - Sandbox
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
# Overlay Deployment - Sandbox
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
# Overlay Namespace - Sandbox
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
# Overlay Kustomization - Production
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
# Overlay Deployment - Production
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
# Overlay Namespace - Production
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
# Build - Display Only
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
# Build and Apply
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

# In a CI/CD pipeline, how can I replace the image?
# By editing the overlay's kustomization.yaml directly
#
cd overlays/sandbox
export tag=1.34
kustomize edit set image goapp=nginx:${tag}

# Delete the deployed resources
k delete -k myapp/overlays/dev/
```

[Menu](#-menu)

# 🚀 Create Object - Pod / StaticPod

```bash
# Create Resources
k apply -f <file-name.yml>

# Apply all manifests in the current directory.
k apply -f .
k apply -f ./<dir>

# Apply a manifest from a URL
k apply -f https://<url>

# List resource types and whether they are cluster-scoped or namespaced
kubectl api-resources

# Create the Pod and delete it when the session ends
k run <pod-name> --image=<image-name> --rm
# Example:
k run demo --image alpine --rm -it -- sh

# Generate the YAML for a Pod plus a Service of type ClusterIP
# By default, --expose only creates ClusterIP Services
k run demo --image nginx --port=80 --expose --dry-run=client -o yaml

# What if I want a Service of type NodePort?
# After creating it, apply a patch to set a specific high port.
# Default range: 30000-32767
#
k run demo --image nginx --port=80
k expose pod demo --port=80 --target-port=80 --type=NodePort
k patch svc demo -p '{"spec":{"ports":[{"port":80,"targetPort":80,"nodePort":30007}]}}'

# What if I need to change the range?
# kubectl get pods -n kube-system kube-apiserver-master01 -o yaml
# Add this entry:
- --service-node-port-range=20000-40000

# Add a label to a pod
k label pod <pod-name> <label-key>=<label-value>

# List pods with their labels
k get po --show-labels

# List pods with a specific label
k get po --selector <label-key>=<label-value>

# Remove a label from a pod
k label po <pod-name> <label-key>-

```
[Menu](#-menu)

# 🚀 Create Object - StaticPod

```bash

# Every Pod whose YAML manifest is in this path is a static Pod
ls /etc/kubernetes/manifests/

# Static Pods are not managed by the scheduler (API server); they are handled exclusively by the kubelet.
# The kubelet (the component that runs on each node) is the agent that controls the node.

systemctl list-units --type=service --state=active
systemctl status kubelet

# The kubelet is configured to read any manifest in /etc/kubernetes/manifests
# Note that on worker nodes this directory is empty.

# If we place a manifest in this directory on a worker, the Pod starts immediately.
# If you try to delete it, it is recreated.

# Used mainly by the control plane. Because it is tied to a single node, IT IS NOT SCALABLE.

# At startup, the kubelet reads YAML files in the staticPodPath directory and creates Pods defined
# in them without involving the scheduler. These are called static Pods and are used to bootstrap the control plane.
# The following four YAML files in /etc/kubernetes/manifests/ start the core control plane components:

• kube-apiserver.yaml
# Starts the API server Pod, which handles all API requests.

• etcd.yaml
# Starts the etcd Pod, the distributed key-value store for cluster data.

• kube-controller-manager.yaml
# Starts the controller manager Pod, which runs controllers like the ReplicaSet controller.

• kube-scheduler.yaml
# Starts the scheduler Pod, which assigns Pods to nodes.

```
[Menu](#-menu)

# 🚀 Create Object - Pod / Init Containers

```bash

# What are init containers?
# Init containers are not part of the Pod's main process; they usually perform prerequisite tasks (e.g., cloning a repo).

# How can we simulate this?
# The busybox image contains the essential Linux binaries, but it is not a distro where you can run apt/yum/apk.

k run --image busybox --rm -it demo sh

# Keep looping until the name resolves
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

# Create the Service in another terminal.
# After that, the loop above gets a response.

k create service clusterip mymysql --tcp=80:80
k delete svc mymysql


# Applying the scenario above:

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

# A Pod can have several init containers; the application container only starts after all of them complete successfully.

k get pods
nginx   0/1     Init:0/1   0          25s

k logs nginx
Defaulted container "nginx" out of: nginx, waitfordns (init)
Error from server (BadRequest): container "nginx" in pod "nginx" is waiting to start: PodInitializing

# Here, 2 containers are created in the same Pod (nginx => the application, and waitfordns => my pre-deploy step).
# To read the logs of the "pre-deploy" container called waitfordns:

k logs nginx -c waitfordns -f
Clone repo....
```

[Menu](#-menu)

# 🚀 Create Object - Pod / Priority & Preemption

```bash
#
# Check each Pod's priorityClassName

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
# Did it return nothing?
# That's because the priority field does not exist in the Deployment object. In Kubernetes, priority is a property of the Pod, not the Deployment.
# A Deployment only contains a Pod Template (.spec.template.spec) that will be used to create the Pods.
#
# The flow is:
#
# 1. The Deployment has priorityClassName inside .spec.template.spec.
# 2. The ReplicaSet creates the Pods.
# 3. When a Pod is created, the Priority admission controller resolves the PriorityClass.
# 4. The Pod receives a numeric value in .spec.priority.

k get pod -n kube-system metrics-server-76f9c96799-flfwk -o jsonpath='{.spec.priority}'
2000000000


# How do I check the existing PriorityClasses?
k get priorityclass
NAME                      VALUE        GLOBAL-DEFAULT   AGE   PREEMPTIONPOLICY
system-cluster-critical   2000000000   false            41m   PreemptLowerPriority
system-node-critical      2000001000   false            41m   PreemptLowerPriority

# Creating one: if you don't set a preemptionPolicy, the default is PreemptLowerPriority
cat <<EOF | k apply -f -
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: critical-app-prgs
value: 100000
globalDefault: false
description: "Critical apps PRGS"
EOF

# Creating one with an explicit preemptionPolicy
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


👉 PreemptionPolicy is not a Kubernetes object.

👉 You don't create a resource called PreemptionPolicy.

👉 It is just a field within the definition of a PriorityClass.

k get priorityclass high-priority-no-preempt-prgs -o yaml
k get priorityclass system-cluster-critical -o jsonpath='{.preemptionPolicy}'


# Summary
| Object        | Field                                    |
| ------------- | ---------------------------------------- |
| Deployment    | .spec.template.spec.priorityClassName    |
| Pod           | .spec.priorityClassName                  |
| Pod           | .spec.priority  (resolved numeric value) |
| PriorityClass | .value                                   |


# PriorityClass
#
# A PriorityClass allows you to define which Pods are most important when the cluster runs out of resources.
#
# PriorityClass decides who is more important.
#
# A PriorityClass does not mean that the Pod cannot be removed.
#
# A PriorityClass only assigns a numeric priority value to Pods.
#
# With preemptionPolicy: Never, it only means:
#
# The Pod is placed ahead in the scheduler queue,
#
# but it will not preempt lower-priority Pods to get resources.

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

# If Pods compete for resources:

# system-cluster-critical wins.
# high                    beats medium.
# medium                  beats default.
# default                 beats low.

# When the cluster is unable to schedule new pods, Kubernetes can remove less important pods to make space for more important ones.

What does the scheduler do?

👉 Is there a node with free resources?
    ↓
No
    ↓
👉 Are there pods with lower priority?
    ↓
Yes
    ↓
👉 If I remove some of them, will the Pod fit?
    ↓
Yes
    ↓
👉 Preempt lower-priority Pods

#************************************************************************
# If I don't set a PriorityClass on every Pod, what happens?
#************************************************************************

# Creating a Deployment without a priorityClassName does not mean the Pod has no priority:
# the Pod gets priority: 0 (unless a PriorityClass has globalDefault: true).
k create deployment --image=nginx nginx-paulo

k get pod nginx-paulo-78455bbb4-9pmsn -o jsonpath='{.spec.priority}'
0

# Where is this specified?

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


# What does the Pod removal flow look like?
#
# The Deployment controls the ReplicaSet, which knows how many replicas are desired.
# If a very critical Deployment uses a PriorityClass, e.g. ( 100000 ),
# the scheduler finds Pods with priority = 0
# and terminates those low-priority Pods to free up enough compute resources
# for the high-priority Pod to run.
#
# The question is:
# If the Pod (nginx-paulo) is controlled by a Deployment, once it is terminated the Deployment will try to bring it back,
# since the current replica count dropped to 0. How is this handled?
#

# Scenario:
# You have:

Pod A (nginx-paulo)
priority = 0

Pod B (app-critica)
priority = 100000

# The cluster does not have enough resources to schedule Pod B.

👉 Step 1 - The scheduler detects a lack of resources

# The Scheduler tries to place Pod B on some node:
# 0/3 nodes available:
# Insufficient cpu
# Insufficient memory

👉 Step 2 - The scheduler looks for victims

# Since Pod B has a much higher priority:

100000 > 0

# the scheduler looks for lower-priority Pods that can be removed.
# It finds:

nginx-paulo
priority = 0

👉 Step 3 - Preemption

# The Scheduler marks Pod nginx-paulo for removal.
# You will see events similar to:

Preempting pod nginx-paulo

or

Preempted by higher priority pod

👉 Step 4 - The Deployment notices the loss

# Suppose the Deployment is:

replicas: 1

Before:

Desired: 1
Current: 1

# After preemption:

Desired: 1
Current: 0

# The Deployment (through its ReplicaSet) immediately creates a new Pod.

👉 Step 5 - The new Pod stays Pending

The new Pod inherits:

priority = 0

and tries to get scheduled.

# But now the critical Pod has already occupied the freed resources.

Result:

nginx-paulo-new    Pending
Final state
app-critica        Running
priority=100000

nginx-paulo-new    Pending
priority=0

# The Deployment still wants:

replicas: 1

# but cannot reach this state because there are no resources available.
# How this looks in practice:

Deployment:

k get deploy nginx-paulo

# It will show something like:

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

# When will the Pod start running again?
# When any of the following happens:

# The critical Pod is removed.
# A new node joins the cluster.
# Resources are released.
# The cluster scales out.

# At this point the Scheduler will try again:

Pending -> Running


#***********************************************************************
# How the scheduler chooses which Pods to preempt
#***********************************************************************

# The mechanism that decides whether to "kill" Pods is preemption,
# performed by the scheduler when a high-priority Pod cannot be scheduled due to lack of resources.
#
# Preemption is what removes less important Pods.
#
# Does the scheduler remove just any lower-priority Pods?
# No.
# It tries to find the smallest possible set of pods to free up resources.

# Notes:

# Node:
👉 Free CPU = 500m

# New Pod:
👉 CPU = 2 cores
👉 Priority = 100000

# Existing Pods:
Pod1 Priority=0 CPU=500m
Pod2 Priority=0 CPU=500m
Pod3 Priority=0 CPU=1000m

# The scheduler realizes:
👉 Pod3 alone frees 1 CPU
Not enough.

👉 Pod1 + Pod2 + Pod3
Frees 2 CPUs
Enough.

# Scheduler → PriorityClass/Preemption (who enters the node).
# Kubelet → QoS/Eviction (who leaves the node when it runs low on memory).

#************************************************************************
# How to implement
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
👉 Are there Pods that cannot be preempted?
#***********************************************************************

Yes.

👉 If I set...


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


# The preemptionPolicy property is configured in the PodSpec (Deployment, StatefulSet, DaemonSet, Pod, etc.)
# and controls whether that pod can preempt other pods during scheduling.
#

| Value                | Meaning                                     |
| -------------------- | ------------------------------------------- |
| PreemptLowerPriority | Default. Can preempt lower-priority Pods.   |
| Never                | Never preempts other Pods to get scheduled. |


k describe priorityclass critical-app

k get pod <pod> -o jsonpath='{.spec.priority}'

k get events -A --sort-by=.lastTimestamp

# View pods that have been evicted
k get pods -A --field-selector=status.phase=Failed

# View events related to preemption
k get events -A | grep -i preempt

# View scheduler events
k get events -A --field-selector reason=FailedScheduling

# View the preemption policy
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

# 🚀 Create Object - Pod / Replace Entrypoint

```bash
# The Pod starts and then exits, because the image's entrypoint expects a command
# e.g. terraform plan, terraform apply
#
k neat <<< $(k run --image hashicorp/terraform terraform --dry-run=client -o yaml) | k apply -f -

# Option 1: override the command with a long sleep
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

# Option 2: override the command with an infinite while loop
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

# 🚀 Create Object - Pod / Multi-Container Pods

```bash

# Create multiple containers in the same Pod.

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

# Access the debug container
k exec -it multicontainers -c debug -- sh
ps fax
```
[Menu](#-menu)

# 🚀 Create Object - Pod / Accessing a Pod Without kubectl via nsenter

```bash
# Which node is the Pod running on?
k get pods -o wide


# Install the jq package
apt update && apt install jq
crictl ps | grep multicontainers

# To access a Pod without kubectl, connect via SSH to the worker where the Pod is running
# and use crictl to access the container directly from the worker.
crictl ps | grep multicontainers

dfa92a11e4461       a40c03cbb81c5       22 hours ago        Running             debug               0                   73cd0774bbfec       multicontainers         default
84cdb66aba237       5cdef4ac3335f       22 hours ago        Running             nginx               0                   73cd0774bbfec       multicontainers         default

# Access the container directly
crictl exec -it dfa92a11e4461 sh

# Another way to access this Pod is with nsenter
# nsenter (namespace enter) => runs a program inside the namespaces of another process
# -n (network namespace) => runs the command inside the network namespace of that process
nsenter --help

# Access the container running the sleep process from the Pod's perspective (same network namespace).
#
# Inspect the container and get its PID
crictl inspect dfa92a11e4461 | jq -r '.info.pid'
148192

# ****NOTE:**** If you DO NOT PASS "-n" (container perspective, using its network namespace), the command runs
# from the host's perspective (host network) and you will not be able to reach the service.
nsenter -t 148192 -n ls /
nsenter -t 148192 -n curl localhost
```

[Menu](#-menu)

# 🚀 Create Object - Pod / Lifecycle

```bash

# https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/

# A Pod is given a deadline to shut down gracefully, which is 30 seconds by default. In other words, the application must finish within this interval and exit with status code 0.

# After 30 seconds, the kubelet sends a SIGKILL to the application, killing the process immediately.

# We can hook into this lifecycle: configure the YAML so that an action runs before the container is stopped, and allow a bit more than the default 30 seconds.

# Example:
k get pods nginx -o wide
nginx   1/1     Running   0          42h   10.244.1.12   worker01   <none>           <none>

# Deploy another Pod with a lifecycle hook
# When this Pod is terminated, it first sends a curl request to Nginx.
# In practice, it could be a Slack notification saying the Pod was recycled.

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

# Watch the logs
k logs nginx -f

# When you delete the Pod ( pod-lifecycle ), a curl request should show up in the logs above.
k delete pod pod-lifecycle -n default

# You should see the request in the Nginx Pod logs
10.244.1.16 - - [23/Feb/2026:14:27:47 +0000] "GET / HTTP/1.1" 200 615 "-" "curl/8.14.1" "-"

# If the command (curl/script) takes more than 30 seconds to run, you can adjust this by setting
# a value that fits your needs.
- terminationGracePeriodSeconds: 60

```

[Menu](#-menu)

# 🚀 Create Object - Pod / Debugging with Ephemeral Containers

```bash
# Ephemeral containers
#
# Ephemeral containers are a powerful, stable feature designed to aid in troubleshooting
# by allowing you to add a temporary container to a running Pod without restarting or recreating it.
# This is particularly useful for debugging intermittent or hard-to-reproduce issues.
#
# Ephemeral containers are temporary containers you can attach to an existing Pod to perform diagnostic tasks,
# such as inspecting the Pod’s environment or running debugging tools.
#
# Unlike regular containers defined in the Pod’s specification (podSpec),
# ephemeral containers are added dynamically via the ephemeralcontainers sub-resource of the Kubernetes API.
#
# Below are some key characteristics of ephemeral containers:

• Ephemeral containers are not restarted automatically if they exit.

• They cannot use certain Pod resources, such as ports, volume mounts, or resource requests/limits,
to avoid interfering with the Pod’s primary workload.

• Unlike regular containers, ephemeral containers are added through the Kubernetes API using the ephemeralcontainers endpoint,
not defined in the PodSpec. As a result, you cannot create them using kubectl edit.

• They share namespaces, such as network and PID, with the target container,
allowing you to inspect running processes and connectivity issues directly.

#
# Example:
# Generate a template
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


# Now run a debug container in the Pod
kubectl debug -it nginx-847974dbd8-jk9cs \
  -n production \
  --image=ubuntu:24.04 \
  --target=nginx \
  --profile=general

• nginx-847974dbd8-jk9cs:
# Target Pod name.

• -n production:
# The command must run in the same namespace as the target Pod.

• --target=nginx:
# The --target parameter expects the name of the container that is running inside the pod.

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

# In another terminal, check the ephemeral containers
k describe pod nginx-847974dbd8-jk9cs -n production
k get pod nginx-847974dbd8-jk9cs -n production -o json | jq '.spec.ephemeralContainers'

# NOTES:
# Each execution of `kubectl debug` with `--target=nginx` adds a new ephemeral container. It does not reuse the previous one.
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

# Ephemeral containers are not removed when you exit the shell.
# The container terminates, but the ephemeral container definition remains in the Pod.

k get pod nginx-847974dbd8-jk9cs -n production \
  -o jsonpath='{range .status.ephemeralContainerStatuses[*]}{.name}{" -> "}{.state}{"\n"}{end}'

debugger-tsgkj -> {"running":{"startedAt":"2026-09-18T08:25:06Z"}}
debugger-x4gv7 -> {"terminated":{"containerID":"containerd://b8eafb452cf30aaf1403eeb3af3e6b2423abdfb23152ce74eda7f8414210ccd0","exitCode":0,"finishedAt":"2026-09-18T08:24:33Z","reason":"Completed","startedAt":"2026-09-18T08:22:23Z"}}

# NOTES:

# There is no `kubectl delete ephemeral-container` command to simply remove one of them.
# By design, they are temporary—intended for debugging—but the API does not allow them to be removed individually from the Pod;
# to get rid of them, you typically recreate the Pod.

```

[Menu](#-menu)

# 🚀 Create Object - Namespace

```bash
cat <<EOF | k apply -f -
apiVersion: v1
kind: Namespace
metadata:
  name: prgs
EOF

# It is a cluster-scoped object
k api-resources | grep namespace

# Creating it from the command line
k create ns familia

$ kubectl get ns linuxcon -o yaml

$ kubectl get ns/linuxcon -o yaml

# If you don't remember how to declare the manifest
k neat <<< $(k create ns familia --dry-run=client -o yaml)
k neat <<< $(k create ns familia --dry-run=client -o yaml)

# We will cover Resource Limits later, but since we are on the namespace topic
# and this feature applies to namespaces, we will address it here.
#
# LimitRange works as a "customs policy" for the Namespace.
# Instead of having to manually write the limits and requests blocks in each Deployment file,
# LimitRange does this automatically for any Pod created there.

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

# Create the LimitRange in the namespace
kubectl create -f low-resource-range.yaml -n low-usage-limit

# Check
kubectl get limitrange -A

kubectl -n low-usage-limit get pods

kubectl -n low-usage-limit get pod limited-hog-2556092078-wnpnv -o yaml

```
[Menu](#-menu)

# 🚀 Create Object - Deployment

```bash
# Deployment => stateless applications (scalable applications)
# Stateless: does not depend on stored state.
# Being stateless is what allows the application to scale.
#
# A Deployment is a controller that manages ReplicaSets and their associated Pods,
# ensuring the desired state (e.g., number of replicas, pod configuration) is maintained.
# At the top is a Deployment, which manages a ReplicaSet, and in turn, the ReplicaSet ensures the correct number of Pods are running.


k create deployment --image=nginx nginx-paulo

k neat <<< $(k get deployment nginx-paulo -o yaml)

# The Deployment ensures the Pod is recreated, even if it is deleted.
k delete pod nginx-paulo-5b98995fcc-25zj6

k delete deployment nginx-paulo

# This output is cleaner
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

# Scale deployment replicas
k scale deploy <deployment-name> --replicas=2

# Update container image in a deployment
k set image deploy <deployment-name> nginx=<image-name>

# All of these create a Deployment...
#
# ***** If the commands below all create Deployments, what is the difference between them? **********
#
k create deployment nginx --image=nginx
k create -f first.yaml
k apply -f first.yaml
k replace -f first.yaml --force
#
# ************************************************************************************************

# First, let's create a Deployment

k create deployment nginx --image=nginx
k get deployments.apps nginx -o yaml  > first.yaml

# Remove these fields ( creationTimestamp:, resourceVersion:, uid: and everything from status: onward )
vi first.yaml

k delete deployments.apps nginx
k create -f first.yaml

# ( k create ) always creates a new object. If the Deployment already exists, the command fails.
# The command below should not show a last-applied-configuration annotation, because this is a brand-new object.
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


# apply performs a smart update (patch).
# The last-applied-configuration annotation is only created by apply, not by create.
# It stores a complete copy of the manifest that was applied.
#
# It compares:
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

# replace sends the entire object, i.e.:
# "Forget the current object and replace it with this one."
#
# What about --force?
# That changes things completely.
# It literally does:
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

# Note the output:
deployment deleted
deployment replaced

| Command            | Update        | Recreates object | Keeps UID | Rolling update        |
| ------------------ | ------------- | ---------------- | --------- | --------------------- |
| apply -f           | ✅            | ❌               | ✅        | ✅                    |
| replace -f         | ✅ (full PUT) | ❌               | ✅        | Depends on the change |
| replace --force -f | ❌            | ✅               | ❌        | ❌                    |
| delete + create    | ❌            | ✅               | ❌        | ❌                    |

# We will cover Services later, but out of curiosity...
# If we want to expose this Deployment, can we do it?
#
k expose deployment/nginx
error: couldn't find port via --port flag or introspection

# Why not?
# The Deployment must define the port the container listens on.
        ports:
        - containerPort: 80
          protocol: TCP

# After adding the port:
k expose deployment/nginx
service/nginx exposed

k get svc nginx
NAME    TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
nginx   ClusterIP   10.96.240.171   <none>        80/TCP    35s

```
[Menu](#-menu)

# 🚀 Create Object - Self-Healing

```bash
# Self-Healing → fixes faults automatically.
#
# It is the ability of Kubernetes to automatically fix problems.

| Concept         | What it does                                 |
| --------------- | -------------------------------------------- |
| Self-healing    | Maintains the desired state (recreates Pods) |
| Resource limits | Sets maximum consumption                     |
| Eviction        | Removes Pods due to resource pressure        |
| Preemption      | Removes Pods based on priority               |
```

[Menu](#-menu)

# 🚀 Create Object - Scale Deployment

```bash
k scale --help
k scale deployment nginx-paulo --replicas 10
k scale deploy/dev-web --replicas=4
```
[Menu](#-menu)

# 🚀 Create Object - Resource Requests

```bash
# Memory  => Limits   ( Hard ) => 1G
#         => Requests ( Soft ) => 200M

# CPU     => Limits   ( Hard )
#         => Requests ( Soft )

# Soft limit => the limit the system actually enforces right now.
# A process can open 1024 file descriptors
ulimit -n
1024

ulimit -n 4096
4096

# Hard limit => the maximum value the soft limit can be raised to.

# A process can have 1,048,576 simultaneous files/sockets
# This is the maximum the soft limit can reach
ulimit -Hn
1048576

# ==========================================================================
# Requests are about the resources available on the worker (where the workload will run)
# Note:
# Requests are always used when a Pod is placed on a node.
# They are taken into account when choosing the node for the Pod.
# The kube-scheduler decides which worker the Pod will run on by evaluating these resources.
# ==========================================================================
#
# The requests value is what the scheduler takes into account
# to decide which worker the Pod
# will run on. If it is set to 200M, for example, and the worker has 500MB free, the Pod can go there,
# because it is within what the worker can support.

# Manifest requests: 1 CPU / 4 GB RAM
k apply -f manifesto.yaml

# The scheduler will only schedule this Pod on a node that has at least 1 CPU and 4 GB of RAM available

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

# How do I check node capacity?
k get nodes
k describe node <node-name>
k top nodes

# CPU:
# Expressed as a number of vCPUs or in millicores
# 100m (10% of a CPU) = millicpu or millicore
# 0.1 (10% of a CPU)
# Memory:
# Expressed in M/G, e.g. 500M
```
[Menu](#-menu)

# 🚀 Create Object - Resource Limits

```bash

# This configuration ensures that the container has guaranteed access to a minimum amount of resources while preventing it from consuming more than the specified limits, protecting other workloads on the node. Resource parameters can also be set at the Pod level.

k explain
k explain deployment.spec
k explain deployment.spec.template
k explain deployment.spec.template.spec
k explain deployment.spec.template.spec.containers
k explain deployment.spec.template.spec.containers.resources
k explain deployment.spec.template.spec.containers.resources.requests

# Cgroup => Container resource limits
#
# Cgroups (Control Groups) are a feature of the Linux kernel that allow you to:
# - Limit CPU
# - Limit memory
# - Limit I/O
# - Control number of processes
# - Measure consumption
#
# Container runtimes (Docker, containerd, CRI-O) use cgroups to enforce these limits.

# Units in YAML manifests
# 100m ( 10% of a CPU ) millicpu / millicore
# 0.1  ( 10% of a CPU )
# Memory is expressed in M/G, e.g. 500M

# If the container exceeds its memory limit (512M in the example below)
# 👉 Kernel runs OOM Killer
# 👉 The container dies

# But what if you don't define a limit?
# 👉 The container can consume all of the node’s memory
# 👉 It may cause a node-wide OOM
# 👉 It can get other Pods killed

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

# 🚀 Create Object - ReplicaSet

```bash
# It is a cluster object responsible for ensuring that a specific number of Pods is always running.

# A ReplicaSet manages the lifecycle of Pods, ensuring the specified number of replicas are running and handling failures:
# if a Pod fails or is deleted, the ReplicaSet automatically creates a replacement.

# Retrieve the manifest
k neat <<< $(k get deployment nginx-paulo -o yaml)

k get rs
NAME                    DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4   1         1         1       12m

# Changing the image forces a new ReplicaSet to be created.
k neat <<< $(k get deployment nginx-paulo -o yaml) | sed 's/image: nginx/image: httpd/' | k apply -f -

k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    0         0         0       14m
nginx-paulo-7bd98bdb44   1         1         1       26s

# The ReplicaSet scaled to zero is kept for rollback purposes.
# Deployments are what create ReplicaSets.
#
# How does a ReplicaSet know which Pods to manage?
# A: Labels guide the ReplicaSet so it can identify the Pods it manages.
# Labels are also used to direct a Pod to a given worker.
# The Deployment manages the Pods that carry a certain label, through matchLabels.
#
# Label scope in a Deployment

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

# Show labels at the Deployment level only
k get deployment --show-labels
NAME          READY   UP-TO-DATE   AVAILABLE   AGE   LABELS
nginx-paulo   1/1     1            1           27m   app=nginx-paulo,environment=development

k get pods --show-labels
NAME                           READY   STATUS    RESTARTS   AGE   LABELS
nginx-paulo-7bd98bdb44-p9qk8   1/1     Running   0          15m   app=nginx-paulo,pod-template-hash=7bd98bdb44

# To add a label to the Pod, set it under spec.template.metadata.labels

# Set labels at the Pod level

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

# Filtering by label
k get pod -l app=nginx-paulo
k get pod -n kube-system -l k8s-app=kube-dns


#**********************************************************************
# Create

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

# Check
kubectl describe rs rs-one
Name:         rs-one
Namespace:    default
Selector:     system=ReplicaOne
...

# Delete
kubectl delete rs rs-one --cascade=orphan
replicaset.apps "rs-one" deleted

# Check that the Pods are still running
kubectl get po
NAME           READY   STATUS    RESTARTS   AGE
rs-one-2p9x4   1/1     Running   0          7m
rs-one-3c6pb   1/1     Running   0          7m

kubectl get po -L system
NAME           READY   STATUS    RESTARTS   AGE   SYSTEM
rs-one-2p9x4   1/1     Running   0          7m    ReplicaOne
rs-one-3c6pb   1/1     Running   0          7m    ReplicaOne

# The ReplicaSet is gone
kubectl describe rs rs-one
Error from server (NotFound): replicasets.apps "rs-one" not found

# Re-Create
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

# We will now isolate a Pod from its ReplicaSet. Begin by editing the label of a Pod: change the system: label from ReplicaOne to IsolatedPod.

kubectl edit pod rs-one-c2qs9
# or
kubectl get pod rs-one-c2qs9 -o yaml
# or
kubectl label pod rs-one-c2qs9 system=IsolatedPod --overwrite
# or
kubectl label pod rs-one-c2qs9 system=ReplicaOne --overwrite
# or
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

# Questions
# 1) Why do the Pods survive after the ReplicaSet is deleted?
--cascade=orphan

It deletes the ReplicaSet, but not its children (the Pods).

The ReplicaSet has an ownerReference on the Pods:
ownerReferences:
- kind: ReplicaSet
  name: rs-one

Without "orphan", the Pods would have been deleted too.

# 2) When the ReplicaSet is recreated, shouldn't it create new Pods?
Desired: 2 Pods
Existing: 2 Pods
There are already 2 matching Pods, so nothing needs to be created.

# 3) Does the new ReplicaSet manage the old Pods created by the first ReplicaSet?
Yes. The orphaned Pods kept the label, which lets the new ReplicaSet find them.
selector:
  matchLabels:
    system: ReplicaOne

# 4) When a Pod is isolated, a third one is created. Why? Is it related to the number of replicas?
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

# 5) Why did the label change make Kubernetes treat this Pod as no longer part of the ReplicaSet?
Because the ReplicaSet controls Pods through matchLabels:
selector:
  matchLabels:
    system: ReplicaOne

# 6) Can I say that the relabeled Pod was unlinked from the ReplicaSet?
Yes. After the change, the Pod no longer matches the selector.

```
[Menu](#-menu)

# 🚀 Create Object - ReplicaSet Rollout

```bash

# What are my ReplicaSets?
k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    0         0         0       38m
nginx-paulo-7bd98bdb44   1         1         1       24m

# Rollout history
k rollout history deployment/nginx-paulo
deployment.apps/nginx-paulo
REVISION  CHANGE-CAUSE
1         <none>
2         <none>

# If you want to follow a rollout in real time
watch k rollout status deployment/nginx-paulo

# Roll back to the previous version
k rollout undo deployment/nginx-paulo --to-revision=1
deployment.apps/nginx-paulo rolled back

# Check Rollout History again
k rollout history deployment/nginx-paulo
deployment.apps/nginx-paulo
REVISION  CHANGE-CAUSE
2         <none>
3         <none>

# What are my ReplicaSets?
k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    1         1         1       42m
nginx-paulo-7bd98bdb44   0         0         0       28m

# Check that it went back to the nginx image.
k get pods nginx-paulo-78455bbb4-pssgv -o yaml | grep image:

# How do I see the contents of a revision?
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

# How do I know which revision is running?

k get rs
NAME                     DESIRED   CURRENT   READY   AGE
nginx-paulo-78455bbb4    0         0         0       38m
nginx-paulo-7bd98bdb44   1         1         1       24m

k get rs nginx-paulo-78455bbb4 -o yaml | grep deployment.kubernetes.io/revision
  deployment.kubernetes.io/revision: "3"
  deployment.kubernetes.io/revision-history: "1"

# Restart all nginx-paulo Deployment Pods
k rollout restart deployment/nginx-paulo


# You can pause a deployment’s rollout to make multiple changes
kubectl rollout pause deployment/ghost

# Make changes (e.g., edit the image or resources), then resume the rollout
kubectl rollout resume deployment/ghost

# Add a label to a worker node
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

# 🚀 Create Object - Rollout maxSurge / maxUnavailable

```bash
# By default, a rollout adds 25% more Pods (new release) and, as these Pods become healthy,
# it terminates the same proportion (25%) of the old ReplicaSet's Pods.

# Summary:
# Start 25% new Pods
# Terminate 25% of the old Pods

# Imagine we have 100 Pods running. In this scenario, 25% more would be started, so we would have 125 Pods running.
# Only when these new Pods become healthy are 25 old Pods terminated.
# Suppose you want to customize how the rollout behaves when a new release goes live:

# What you need to keep in mind:

# maxSurge => maximum number of Pods that can be created above the desired count during a rollout. For example, if the desired count is 100
# and maxSurge is 100%, this option would bring up 100 new Pods.
# Resulting in:
# 100 Pods ( old replicaset ) + 100 Pods ( new replicaset ) = 200 Pods

# maxUnavailable => number of Pods that can be unavailable during a rollout.
# If set to 0, no Pod is taken down until the new ones are healthy.

# Field that defines the deployment strategy (documentation)
k explain deployment.spec.strategy
k explain deployment.spec.strategy.rollingUpdate


# A good strategy
# Don't take any Pod down until the new ReplicaSet's Pods are healthy
# Replace them gradually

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

# Change the strategy
kubectl edit deploy webserver

...
strategy:
  rollingUpdate:
    maxSurge: 25%
    maxUnavailable: 25%
  type: RollingUpdate
...

# to

....
strategy:
  rollingUpdate:              # <-- remove this line
    maxSurge: 25%             # <-- remove this line
    maxUnavailable: 25%       # <-- remove this line
  type: Recreate              # <-- Edit this line
....

kubectl patch deploy webserver --type merge -p '{"spec":{"strategy":{"type":"Recreate","rollingUpdate":null}}}'


# 1. StatefulSets (spec.updateStrategy.type)
👉 RollingUpdate (Default):
Updates Pods one by one, in reverse order (from highest index to lowest).
This is the default behavior.

👉 OnDelete:
The controller does not update Pods automatically. When you change the manifest, nothing happens until you manually delete a Pod.
When the old Pod is deleted, Kubernetes creates the new one with the updated version.

# 2. DaemonSets (spec.updateStrategy.type)
👉 RollingUpdate (Default):
Updates the Pods on the cluster nodes gradually, respecting the maxSurge and maxUnavailable limits.

👉 OnDelete:
As with StatefulSets, the new template is only applied to a node when the old Pod of that specific node is manually deleted.

Example:
k get ds ds-one -o yaml | grep -A 4 updateStrategy:
k patch ds ds-one --type merge -p '{"spec":{"updateStrategy":{"type":"OnDelete"}}}'

# 3. Deployments (spec.strategy.type)
👉 RollingUpdate:
Gradual update (default).

👉 Recreate:
Kills all old Pods at once before creating new ones (there is no OnDelete for Deployments).

```
[Menu](#-menu)

# 🚀 Create Object - Liveness / Readiness Probes

```bash
#==================================================
# ReadinessProbe => Ready to receive traffic.
#==================================================
#
# The readiness probe checks that a GET request to a route such as "/health" succeeds (e.g. status code 200) before the Pod starts receiving traffic; only then does the Pod switch to 1/1. It is checked from Pod startup onward.

#==================================================
# LivenessProbe => Ensures that the application is still alive.
#==================================================
#
# The liveness probe monitors this "/health" route for the lifetime of the Pod to make sure the application is still alive.
# If the app crashes for some reason, the probe fails
# and the container is restarted so it can return to 1/1.


k explain deployment.spec.template.spec.containers

k explain deployment.spec.template.spec.containers.readinessProbe

k explain deployment.spec.template.spec.containers.readinessProbe.httpGet

k explain deployment.spec.template.spec.containers.livenessProbe

# Simulating the scenario - Readiness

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

# Even though it is Running, the Pod will not be available until it is 1/1
# Why does it stay at 0/1?
# The /health route does not exist in nginx, so this Pod will never be 1/1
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


# The fix is to change the path to "/"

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

# To simulate a liveness probe failure, we will remove nginx's index.html to generate an error.
k exec -it nginx-paulo-699b6ff548-sprc2 -- bash -c "rm -f /usr/share/nginx/html/index.html"

# Errors will show up in the logs; the liveness probe tries 3 times and then restarts the container.
k get pods -w
nginx-paulo-699b6ff548-sprc2   0/1     Running   1 (2s ago)   2m3s

# Good practices

k explain deployment.spec.template.spec.containers
k explain deployment.spec.template.spec.containers.env

https://12factor.net/


# Another example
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

    # Liveness Probe: Only starts running AFTER the Startup Probe succeeds.
    livenessProbe:
      httpGet:
        path: /
        port: 8080
      periodSeconds: 10
      timeoutSeconds: 3

```
[Menu](#-menu)

# 🚀 Create Object - DaemonSet

```bash
#=====================================================================
# Features:
# DaemonSet => 1 Pod on each node (usually log collectors)
# A DaemonSet does not define a number of replicas in its manifest.
# The number of Pods equals the number of (eligible) nodes in the cluster.
# Since Kubernetes 1.12, DaemonSet Pods are placed by the default kube-scheduler
# (the DaemonSet controller adds a node affinity for each target node).
#
# Use cases:
# Log collector => needs to run at host level.
# CNI => runs at host level.
# Patching => apply a specific patch to every node.
#=====================================================================

# For logs, the host's /var/log folder is usually mounted into the DaemonSet Pod

# A DaemonSet is a Kubernetes controller designed to ensure that a specific Pod runs on every eligible node in a cluster.
# DaemonSets are ideal for system-level tasks, such as running logging agents (e.g., Fluentd), metrics collectors (e.g., Prometheus Node Exporter), or security tools.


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

# The label is shown like this ( kubernetes.io/hostname=worker01 ),
# but in the YAML declaration we write it like this ( kubernetes.io/hostname: "worker01" )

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


# Run on a specific node.
k patch daemonset nginx-paulo -p '
spec:
  template:
    spec:
      nodeSelector:
        node-role.kubernetes.io/worker: ""
'
daemonset.apps/nginx-paulo patched


# Even after the patch, Kubernetes kept both entries in "Node Selector".
# This happens because the patch does not replace the map, it merges it. nodeSelector entries are combined with AND, not OR.
#
k get daemonset
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR                                                     AGE
nginx-paulo   1         1         1       1            1           kubernetes.io/hostname=worker01,node-role.kubernetes.io/worker=   2m22s


# Keep only 1 nodeSelector entry
k edit daemonsets nginx-paulo

# NOTE:
# DaemonSet troubleshooting is the same as for a Pod.
# There is no ( kubectl create daemonset ) subcommand.
# A DaemonSet has no higher-level controller managing it (the way a Deployment manages ReplicaSets).
# You can generate it from a Deployment, but you must remove replicas and change the kind to DaemonSet.
#
# This will deploy to all nodes
k neat <<< $(k create deployment --image=nginx nginx-paulo --dry-run=client -o yaml) | sed 's/Deployment/DaemonSet/;/replicas:/d' | k apply -f -

# Since no node was specified, the Pod was scheduled on both nodes.
k get ds
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR   AGE
nginx-paulo   2         2         2       2            2           <none>          3s


# Run on a specific node (Patch).
k patch daemonset nginx-paulo -p '
spec:
  template:
    spec:
      nodeSelector:
        node-role.kubernetes.io/worker: ""
'
daemonset.apps/nginx-paulo patched

# After applying the patch
k get ds
NAME          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR                     AGE
nginx-paulo   1         1         1       1            1           node-role.kubernetes.io/worker=   88s

k explain daemonset --recursive | less
k explain daemonset.spec
```
[Menu](#-menu)

# 🚀 Create Object - StatefulSet

```bash
# Stateful => depends entirely on state
# Example: an application authenticates users, and a logged-in user has a session tied to one Pod;
# when redirected to another Pod, that authenticated session may not work.
#
# Storing user sessions in Redis would solve this problem.
#
# The application is completely state dependent.
# The more the app uses/depends on the file system, the more stateful it is.
#
# The tendency is to adapt the application so that it does not depend on this state and can scale freely.
#
# NOTE:
# StatefulSet => scaling must be more careful: each Pod has its own volume and scales in order. E.g.: databases
# StatefulSet => its Pods are scheduled by the kube-scheduler
# StatefulSet => a controlled rollout: Pods are always brought up and taken down in order, one at a time.
# E.g.: Jenkins, Vault
#
# How can you spot a StatefulSet with ( k get pods )?
# The Pod name usually ends with an ordinal suffix, e.g. jenkins-0
# The names are always predictable: if my StatefulSet is called nginx, the Pods will be named (nginx-0, nginx-1)
# StatefulSet => each Pod has its own PVC
#
# Even if the Pod (nginx-2) dies, when it comes back up, only it will access this data.
# nginx-1 => nginx-1 pvc
# nginx-2 => nginx-2 pvc
# nginx-3 => nginx-3 pvc
#
#============================================================
# Notes:
# An important detail: exposing a StatefulSet
# works differently from exposing a Deployment.
# A StatefulSet uses a Headless Service (a Service of type ClusterIP, but WITHOUT an IP).
# This Service is a name resolver that knows all replicas (nginx-1, nginx-2, nginx-3); it has no IP of its own.
# Its DNS returns the IPs of all StatefulSet Pods ( nginx-1, nginx-2, nginx-3 ) and the client
# chooses which one to connect to.
#============================================================
#
# Each Pod receives a DNS name that does not change, even if the Pod is rescheduled.
# For example, app-0 must reach a Running and Ready state before Kubernetes starts app-1, and so on.
# This ordered rollout ensures that applications with strict initialization requirements, such as clustered databases, start up in a controlled manner.
# This ordered deployment prevents parallel launches, ensuring stability for stateful applications.


# Install Local-Path
# https://github.com/rancher/local-path-provisioner/tree/master/deploy/chart/local-path-provisioner

git clone https://github.com/rancher/local-path-provisioner.git
cd local-path-provisioner
helm install local-path-storage --create-namespace --namespace local-path-storage ./deploy/chart/local-path-provisioner/
helm list -A

# List StorageClass
k get sc -A

# Check StorageClass
k describe sc -n local-path-storage local-path

k edit sc -n local-path-storage local-path
storageclass.kubernetes.io/is-default-class: true

# Doc
# https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/

# Explain the YAML structure of the PVC template
k explain statefulsets.spec
k explain statefulsets.spec.volumeClaimTemplates
k explain statefulsets.spec.volumeClaimTemplates.spec
k explain statefulsets.spec.volumeClaimTemplates.metadata

# Access modes (link)
k explain statefulsets.spec.volumeClaimTemplates.spec.accessModes

# Compute resources (link)
k explain statefulsets.spec.volumeClaimTemplates.spec.resources

#====================================================
# NOTE:
# StatefulSet itself automatically creates PVCs from volumeClaimTemplates
#====================================================

# Example:
volumeClaimTemplates:
- metadata:
    name: nginx-html
  spec:
    accessModes: [ "ReadWriteOnce" ]
    resources:
      requests:
        storage: 1G


# Now, in the spec, define how the volume is mounted inside the container

k explain statefulsets.spec.template.spec.containers
k explain statefulsets.spec.template.spec.containers.volumeMounts

spec:
  containers:
  - image: nginx
    name: nginx
    volumeMounts:
    - name: nginx-html
      mountPath: "/usr/share/nginx/html"

# NOTE:
# StatefulSet troubleshooting is the same as for a Pod.
# You can generate it from a Deployment, but you must change the kind to StatefulSet.
# Unlike a Deployment, a StatefulSet creates and removes Pods in order.
#
# See the guide on ( Affinity )
k taint nodes master01 node-role.kubernetes.io/control-plane=:NoSchedule
k describe node master01 | grep Taint
#
# Generating the manifests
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

# Note that the Service has no IP.
# It only creates individual DNS records for each Pod
nginx-0.nginx.default.svc.cluster.local
nginx-1.nginx.default.svc.cluster.local

k get svc nginx
NAME    TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
nginx   ClusterIP   None         <none>        80/TCP    4d4h

# Write data to the nginx-0 mount point
kubectl exec -it nginx-0 -- bash -c "echo 'abacate' > /usr/share/nginx/html/index.html"

# k port-forward pod/<pod-name> <my-port>:<app-port>
k port-forward pod/nginx-0 8181:80

# In another terminal, curl will always return "abacate" (avocado), because the port-forward targets a single Pod.

# Write data to the nginx-1 mount point
kubectl exec -it nginx-1 -- bash -c "echo 'morango' > /usr/share/nginx/html/index.html"

k port-forward svc/nginx 8181:80

# In another terminal, curl will always return "morango" (strawberry): port-forward to a Service still picks a single Pod.

# Check the container hostnames
for i in 0 1; do kubectl exec "nginx-$i" -- sh -c 'hostname'; done

# Test DNS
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

# Test the Nginx HTML content
kubectl run -it --image nginx dns-test --rm -- bash

root@dns-test:/# curl nginx-0.nginx
bacate
root@dns-test:/# curl nginx-1.nginx
morango

# Note: the Service name resolves to the 2 StatefulSet Pods in turn (round-robin DNS)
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
# What happens if the PVCs are not created before the taint is applied?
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

# Possible causes...
# The PVC uses accessModes: [ "ReadWriteOnce" ] and the manifest has no explicit node affinity,
# so the PVCs could not easily mount 2 different volumes on the same worker.

k get pvc
k describe pvc nginx-html-nginx-1
k get pv
k describe pv pvc-003a61ee-f231-474a-9902-9300cf230553

# Broken PVC...
# The problem: the PV has a node affinity rule (master01), but a taint blocks scheduling on the control plane.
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

# 🚀 Create Object - PDB / PodDisruptionBudget

```bash
# It is a cluster object that limits how many Pods can be unavailable at the same time (during voluntary disruptions)
# Mostly used with StatefulSets

k api-resources | grep disrup
poddisruptionbudgets                pdb          policy/v1                         true         PodDisruptionBudget

# With this feature, I can tell Kubernetes that I want 90% of my Pods always available,
# or how many unavailable replicas I can tolerate, e.g. if I have 3 replicas, I can tolerate losing at most 2.
#
# It protects the workload when a node is drained
#
# Doc:
https://kubernetes.io/docs/tasks/run-application/configure-pdb/

k explain poddisruptionbudget
k explain poddisruptionbudget.spec

# maxUnavailable => maximum number of Pods I accept as unavailable
# minAvailable   => minimum number of Pods that must stay available

# Check whether any PDB exists
k get pdb

# Check my pod labels
k get pod --show-labels
NAME      READY   STATUS    RESTARTS      AGE   LABELS
nginx-0   1/1     Running   1 (27m ago)   47h   app=nginx,apps.kubernetes.io/pod-index=0,controller-revision-hash=nginx-6cb5bc47cd,statefulset.kubernetes.io/pod-name=nginx-0
nginx-1   1/1     Running   1 (27m ago)   47h   app=nginx,apps.kubernetes.io/pod-index=1,controller-revision-hash=nginx-6cb5bc47cd,statefulset.kubernetes.io/pod-name=nginx-1

# Same list, easier to read
kubectl get pod --show-labels | tr ',' '\n'


#========================================================================
# WITH THIS SETTING, NO POD IS ALLOWED TO BE UNAVAILABLE.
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

# drain first cordons the node (marks it so it does not accept new Pods)
# and then starts evicting (takes all Pods running on this worker and moves them to another node).
# The StatefulSet Pods could not be evicted because of the PDB rule.
#
k drain worker01 --ignore-daemonsets --delete-emptydir-data
node/worker01 cordoned
Warning: ignoring DaemonSet-managed Pods: kube-flannel/kube-flannel-ds-zzgvm, kube-system/kube-proxy-fg27m, metallb-system/metallb-speaker-rhs68
evicting pod local-path-storage/local-path-storage-local-path-provisioner-f555d4fc6-l4n2q
evicting pod default/nginx-1
evicting pod default/nginx-0

# The node was marked as unschedulable
k get nodes
NAME       STATUS                     ROLES           AGE   VERSION
master01   Ready                      control-plane   12d   v1.34.4
worker01   Ready,SchedulingDisabled   worker          12d   v1.34.4

# Pods still running
k get pods
NAME      READY   STATUS    RESTARTS      AGE
nginx-0   1/1     Running   1 (38m ago)   2d
nginx-1   1/1     Running   1 (38m ago)   2d

# To fix this, delete the PDB
k delete pdb nginx-pdb

# Now the drain works
k drain worker01 --ignore-daemonsets --delete-emptydir-data
node/worker01 already cordoned
Warning: ignoring DaemonSet-managed Pods: kube-system/kindnet-6vxfh, kube-system/kube-proxy-jrxg8, metallb-system/metallb-speaker-9vkng
evicting pod default/nginx-1
pod/nginx-1 evicted
node/worker01 drained

# When you are done, make the node schedulable again
k uncordon worker01
node/worker01 uncordoned

k get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   12d   v1.34.4
worker01   Ready    worker          12d   v1.34.4
```

[Menu](#-menu)

# 🚀 Create Object - Jobs

```bash

# Jobs are designed to run a specific number of Pods to completion.

• parallelism
# Specifies the number of pods that can run concurrently.

• completions
# Defines the number of successful pod executions required for the Job to complete.

# CronJobs include a .spec.concurrencyPolicy field that defines how overlapping Jobs are handled:

• Allow (default) – multiple Jobs can run concurrently

• Forbid – skips a new Job if the previous one is still running

• Replace – cancels the currently running Job and starts the new one

# Batch Jobs (run once)
# Job => runs a Pod => while running, its status is Running => once finished, it becomes Completed => done
#
k get job -A

# By default, CronJobs keep the last 3 successful Jobs (visible with k get pods)

# Doc
https://kubernetes.io/docs/concepts/workloads/controllers/job/

k api-resources | grep jobs
k explain
k explain jobs.spec
k explain jobs.spec.ttlSecondsAfterFinished
k explain jobs.spec.template
k explain jobs.spec.template.spec.restartPolicy

# Manifest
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
# A Job is immutable: once created, you cannot re-apply the manifest to change its template.
# You have to delete the old Job first.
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

# Another way to view the logs
# Get the name of the Pod created by the Job
k logs $(k get pods -l job-name=my-job2 -o name)

#=====================================
# Example 01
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

# Fields to look at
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
# Example 02
#
# Change completions to 5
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
# Example 03
# Change completions to 5 and parallelism to 2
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
# Example 04
# Set completions to 5, parallelism to 2 and activeDeadlineSeconds to 15
#
#
# Add a parameter that stops the Job after a certain number of seconds: set activeDeadlineSeconds to 15.
# The Job and all its Pods will end once it has run for 15 seconds. We also increase the sleep argument to 5, to make sure the Job does not finish on its own first.
# Make sure .spec.activeDeadlineSeconds is at the Job spec level (above the .spec.template line).
#
# It should run for 15 seconds, complete 2/5 or 3/5 of the tasks, and then stop without completing any more.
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

# 🚀 Create Object - CronJobs

```bash
# What if I need to run this every day?
# CronJob => creates the Job => creates the Pod (Running) => once finished, it becomes Completed
#
# Example

https://github.com/mateusmuller/elasticsearch-delete-indices-7-days

k get cronjob -A

k explain cronjobs.spec

k neat <<< $(k create cronjob my-cronjob --image=prgs/alpine-jobs:latest --schedule="*/1 * * * *" --dry-run=client -o yaml) | k apply -f -

k get cronjob
k get job
k get pods -

# Another way to view the logs
# Get the name of the Pod created by the Job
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

# Get the latest Job dynamically
kubectl logs $(kubectl get jobs --sort-by=.metadata.creationTimestamp -o name | tail -1)

# Example 01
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

# 🚀 Create Object - Services ClusterIP

```bash

#  kube-controller-manager => the component that runs the Service-related controllers

# Inside Kubernetes, traffic does not go directly to a Pod.
# Communication happens through Services.
# Internal communication: 2 Pods in the same namespace communicate through a ClusterIP Service.
# A Service is how you reach workloads in the cluster, whether from inside or outside.
#
# DNS Name ( Service Discovery )

# Kubernetes Services use labels and selectors to identify which Pods receive traffic.
# Labels are key-value pairs assigned to Pods, and a Service’s selector matches Pods
# with specific labels to route traffic to them.
#
# Because labels can be dynamically updated, they play a critical role in managing how Services
# connect to Pods during application updates, ensuring seamless transitions
# as Pods are created or terminated.

# For example, you might label your current Pods with app=web, version=v1.
# When deploying the next release, the new Pods could be created with app=web, version=v2.
# Because the Service is still configured to select version=v1,
# only the old Pods receive traffic until you deliberately change the selector.
# Once the new Pods are created, tested, and fully initialized,
# you can update the Service’s label selector to point to version=v2.
# At that moment, traffic cleanly shifts to the new version, avoiding client confusion and ensuring a smoother transition.

# Cluster IP
# Cluster IP is only for internal communication within the cluster.
# When you create the Service, you set the selector, and the Service then knows which Pods to send requests to.
k get svc kubernetes -o yaml

# name => name of my Service ( rails-services ); the cluster uses this name in DNS lookups to discover the Service.
# port => the port the Service listens on
# targetPort => the port the application listens on. Here, everything that arrives on 80 is forwarded to 3000
# selector => must match the Deployment's Pods; it defines where requests are sent.
# This is done through labels
# Example:
--port # (the Service port)
--target-port # (the nginx port inside the container)

k get pods --show-labels
  selector:
    app: nginx

k explain svc.spec
k explain svc.spec.selector ( map => key / value )

# Example:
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
# How does name resolution happen when I'm in another namespace?
#************************************************************************
#
# Qualify the name with the namespace (mymysql.default) or use the FQDN
# Running a Pod in the kube-system namespace
k run --namespace kube-system --image alpine --rm -it teste-curl sh

# This works
ping -c 2 mymysql.default.svc.cluster.local

# This does not resolve
ping -c 2 mymysql

#************************************************************************
# How do I create a Service from the command line?
#************************************************************************
#
# Create a Deployment
k create deployment --image=nginx nginx-paulo
k expose deployment nginx-paulo --port=80 --type='ClusterIP' --target-port=80

#************************************************************************
# How does a Service know how to reach a Pod?
#************************************************************************
#
# Through endpoints
# The Endpoints API is deprecated as of v1.33; use EndpointSlices instead
k get endpoints nginx

k get endpointslices.discovery.k8s.io
NAME                ADDRESSTYPE   PORTS     ENDPOINTS                 AGE
demo-bx494          IPv4          <unset>   <unset>                   13d
kubernetes          IPv4          6443      10.100.100.11             14d
mymysql-wvtvv       IPv4          <unset>   <unset>                   12d
nginx-mjb56         IPv4          80        10.244.1.66,10.244.1.67   3d
nginx-paulo-hspkj   IPv4          80        10.244.1.129              5m10s


#************************************************************************
# How to do a Blue-Green Deployment
#************************************************************************
#
# ------------- Create Pod - V1 ---------------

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

# ------------- Create Pod - V2 ---------------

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

# ------------ Create Services - V1 --------------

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

# ---------------------- Check --------------------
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

# ------------ Update Selector - v2 ----------------

k patch service nginx-service -p '{"spec":{"selector":{"version":"v2"}}}'
service/nginx-service patched

k exec ubuntu -- /bin/bash -c "curl -sSL 10.96.154.207"
v2

```

[Menu](#-menu)

# 🚀 Create Object - Services NodePort

```bash
# Rarely used
# Range => 30000-32767
# If I choose port 30000, this port is opened on every node.
# To access it, use NodeIP:Port
# Purpose: tests and demos

# This will open and listen on port 30999 on all worker nodes and control-planes
# (unless there is some very specific network configuration that isolates nodes from the control plane).

# NodePort Services are built on top of ClusterIP, forwarding traffic from the node’s external IP
# and designated port to the internal ClusterIP.

# Note that both the range of ClusterIPs and the range of NodePorts are configurable in the API server’s startup options.
# Defined by the --service-node-port-range flag.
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

# 🚀 Create Object - Services LoadBalancer

```bash
#
# It is common to have one LB per application.
# If you use this Service to expose your app to the world, remember that each Service gets its own LB.
# Ideal for TCP/UDP (Layer 4)

# Note:
# If you are working at the HTTP application layer (Layer 7),
# the Gateway API (successor to Ingress) is the best alternative, because it uses
# a single LoadBalancer and creates the access routes and endpoints.

# When supported, the cloud provider provisions a load balancer and directs external traffic
# to the appropriate nodes and Pods, distributing requests automatically.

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

# 🚀 Create Object - Services ExternalName

```bash
#
# This is a type of service where a CNAME is created on the Kubernetes DNS Server.
#
# Services => (CNAME) => DNS
#
# It is a Service used for name resolution.
# Suppose AWS RDS gives you a URL (endpoint), but you don't want your apps to use that AWS DNS name directly,
# because if it changes you will have to redeploy all your apps.
#
# Instead, you can create an ExternalName Service to get a valid DNS name inside the cluster.
#
# Your Service, e.g. "db", is just a CNAME for the AWS DNS URL,
# so when your database URL changes you only update this Service, and your app stays the same.
#
# All of this is handled by the cluster DNS
k neat <<< $(kubectl create service externalname url-remota --external-name bar.com --dry-run=client -o yaml)

# Result
apiVersion: v1
kind: Service
metadata:
  labels:
    app: url-remota
  name: url-remota
spec:
  externalName: paulo-rogerio.github.io
  type: ExternalName

# Apply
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

# 🚀 Create Object - Services Headless Service

```bash
#
# We already covered this Service in (Create Object - StatefulSet), but here we look at it on its own.
#
# A Headless Service is a ClusterIP Service without an IP. It is mainly used with StatefulSets, and lookups are done through DNS.
#
# The Service is still of type ClusterIP, but with clusterIP set to None

# Generating the manifests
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

# This is not load balancing, because the name resolves directly to the Pod.
#
# The key to this working is to define the serviceName
spec:
  serviceName: "nginx"

# To reach a Pod, use ( Pod name . Service name ), e.g. nginx-0.nginx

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

# 🚀 Create Object - kubectl proxy

```bash
# kubectl proxy (not kube-proxy!) opens a local proxy to the kube-apiserver,
# handling authentication with your kubeconfig credentials.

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


# Explore the Kubernetes API ( Service object )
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


# Adding ":80/proxy/" to the URL proxies the request through this Service.
curl -sSL http://localhost:8001/api/v1/namespaces/default/services/nginx-service:80/proxy/
v2
```

[Menu](#-menu)

# 🚀 Create Object - Ingress Controller

```bash
#
# An Ingress controller runs as a Pod and listens for incoming traffic based on hostnames or URLs.
# It then routes those requests to the correct Services within the cluster.
# Ingress is not a built-in Service type, but it is often used in combination with Services to provide centralized,
# advanced routing for external traffic. We will explore Ingress in more detail in a later chapter.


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

# An Ingress Controller or proxy can be layered on top to provide more advanced traffic management,
# such as HTTP routing, TLS termination, or load balancing.

# The Ingress Controller is an application that must be deployed in the cluster.
# The LoadBalancer Service delivers requests to the Ingress Controller Pod.
# DNS (app.demo.com) resolves to the LoadBalancer IP.
# When a YAML manifest creates an Ingress resource, an access rule is added to the controller.
#
# A virtual host is created (dynamically) in the Ingress Controller Pod.
# The controller then forwards requests to the application's Service (ClusterIP).
# The Ingress Controller is a reverse proxy.


# Limitations
# The Ingress specification is designed to handle basic HTTP and HTTPS routing based on hostnames and paths,
# along with TLS termination for secure connections.
#
# TCP or gRPC Traffic
# You can’t route non-HTTP protocols like TCP or gRPC directly.
#
# Header-Based Routing
# Routing based on HTTP headers isn’t supported out of the box.
#
# Canary Traffic Splitting
# Gradually shifting traffic to a new version of an application isn’t natively available.

# Ingress controller maintained by F5 / NGINX
https://docs.nginx.com/nginx-ingress-controller/

# Ingress controller maintained by the community (open source)
https://kubernetes.github.io/ingress-nginx/

# Since I'm using MetalLB to simulate an LB, I can download the YAML manifest and change the Service type
# (NodePort to LoadBalancer).

curl -sSL https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.15.1/deploy/static/provider/baremetal/deploy.yaml | sed 's/NodePort/LoadBalancer/' | k apply -f -

# Install with Helm
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo update
helm install ingress-nginx ingress-nginx/ingress-nginx --set controller.service.type=LoadBalancer

# Check the installation
k get pod -n ingress-nginx
NAME                                        READY   STATUS      RESTARTS   AGE
ingress-nginx-admission-create-p6hvd        0/1     Completed   0          53m
ingress-nginx-admission-patch-ffrmd         0/1     Completed   0          53m
ingress-nginx-controller-68697cf9d9-gntwb   1/1     Running     0          53m

k get svc -n ingress-nginx
NAME                                 TYPE           CLUSTER-IP       EXTERNAL-IP    PORT(S)                      AGE
ingress-nginx-controller             LoadBalancer   10.101.12.218    172.17.0.240   80:31168/TCP,443:30256/TCP   53m
ingress-nginx-controller-admission   ClusterIP      10.108.227.154   <none>         443/TCP                      53m

# Why did curl return 404, even though I have deployed the Ingress Controller?
# A: No Ingress resources have been created yet
#
curl -I http://172.17.0.240
HTTP/1.1 404 Not Found
Date: Fri, 17 Apr 2026 13:32:51 GMT
Content-Type: text/html
Content-Length: 146
Connection: keep-alive

# =============================== Ingress Class ====================================
#
# When creating an Ingress resource, I specify which IngressClass should handle it,
# because there can be multiple Ingress Controllers installed in the cluster.
k get ingressclasses
NAME    CONTROLLER             PARAMETERS   AGE
nginx   k8s.io/ingress-nginx   <none>       57m

# **NOTE:**
# If I do not specify an IngressClass, no controller will pick up the Ingress.
# To avoid this, I can make nginx the default IngressClass.

https://kubernetes.io/docs/concepts/services-networking/ingress/#ingress-class

# How is it defined?
# Through an annotation
k edit ingressclasses nginx
ingressclass.kubernetes.io/is-default-class: "true"

# Example:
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

# ============================= Creating the Resource ================================

k explain ingress.spec
k explain ingress.spec.rules.http

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=ClusterIP --port=80

k get endpointslices.discovery.k8s.io
NAME          ADDRESSTYPE   PORTS   ENDPOINTS                            AGE
kubernetes    IPv4          6443    172.17.0.3                           69m
nginx-9slrs   IPv4          80      10.244.1.9,10.244.1.11,10.244.1.10   32s

#1) DNS resolves (nginx.demo.com => LoadBalancer IP)
#2) Requests to this IP land on the Ingress Controller Pod
#3) The controller checks its configuration for a matching virtual host and path
#4) It forwards to the backend (nginx) Service's ClusterIP, which forwards to the Pod.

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

# Simulate a request to the virtual host
curl 172.17.0.240 -H "Host: nginx.demo.com"

<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }

# You could add an entry to ( /etc/hosts )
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

# Check
k get ingress
NAME                CLASS     HOSTS            ADDRESS        PORTS   AGE
meu-nginx-ingress   traefik   nginx.demo.com   172.17.0.241   80      11m

# Testing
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

# 🚀 Create Object - Ingress Nginx Rewrite

```bash

# To demonstrate this Ingress feature, let's create a simpler environment and adjust the paths and the rewrite.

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

# Why is no host specified?

  rules:
  - host: "nginx.demo.com"
    http:
      paths:
      - path: /
    ...
    ...
    ...

# When the "Host" field is specified in the manifest, the Ingress creates a specific rule.
# It only routes if the HTTP Host header is "nginx.demo.com".
# curl 172.17.0.241 -H "Host: nginx.demo.com" => this forces the header
#
# Example:
server {
    server_name nginx.demo.com;
}

# When the "Host" field is NOT specified, the Ingress creates a generic (catch-all) rule
# that accepts any host
#
# The _ is the default / catch-all server
# Example:
server {
    server_name _;
}


# This way, I reach nginx through the Ingress Controller.
curl 172.17.0.240 -I
HTTP/1.1 200 OK
Date: Mon, 20 Apr 2026 13:11:25 GMT
Content-Type: text/html
Content-Length: 896
Connection: keep-alive
Last-Modified: Tue, 07 Apr 2026 11:37:12 GMT
ETag: "69d4ec68-380"
Accept-Ranges: bytes


# What if I need to define a route, e.g. /nginx?
# Would the Pod also have to serve this route?
# Whenever someone accesses /nginx, I want the request routed to the Nginx container.
# I want routing based on the path, not on the host.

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

# IT BROKE...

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

# 1) Is the request arriving at the Pod?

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


# nginx tried to open a folder called nginx ( /usr/share/nginx/html/nginx ), because the request path was /nginx


#========================= What did we really want? ==============================
#
# When /nginx is accessed, the Ingress Controller should strip "/nginx" from the request and forward
# it to the backend as "/"
#
# The error happened because the image has no /nginx path to serve the request.
#
# We need to rewrite the request path

https://kubernetes.github.io/ingress-nginx/

https://kubernetes.github.io/ingress-nginx/examples/rewrite/

# Annotations inject configuration (Nginx behavior)

# Everything that starts with /nginx must go to the nginx Service, with the URL rewritten before it is sent.
# nginx.ingress.kubernetes.io/use-regex: "true" enables regex interpretation of the path.
# Without it, /nginx(/|$)(.*) would be treated as a literal string.
#
# nginx.ingress.kubernetes.io/rewrite-target: /$2
# $2 = regex group → (.*)

# Internally, Nginx generates something like this:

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


# Annotations influence the behavior of the Ingress Controller, but they are not what define the Ingress completely.
spec:
  rules:
  - host:
    http:
      paths:

# This defines:
# - who receives the request
# - where it goes (Service)
# - paths and hosts

# Annotations (controller-specific) - extra behavior
# Annotations customize Ingress behavior

```

[Menu](#-menu)

# 🚀 Create Object - Ingress Multiple Paths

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

# Another option is to expose them through virtual hosts.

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

# 🚀 Create Object - Ingress Error 503

```bash

# This assumes the httpd Service and Deployment are running.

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

# Change the app selector to force a 503 error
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

# Change the app selector back to httpd
k patch svc httpd -p '{"spec":{"selector":{"app":"httpd"}}}'

```

[Menu](#-menu)

# 🚀 Create Object - Ingress TLS

```bash
https://kubernetes.io/docs/concepts/services-networking/ingress/

# Generating a self-signed certificate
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

# Testing HTTP
curl 172.17.0.240 -H "Host: nginx.prgs.corp"

# Create the Secret
k create secret tls prgs-domain-secret --key /tmp/tls.key --cert /tmp/tls.crt

k get secrets
NAME                 TYPE                DATA   AGE
prgs-domain-secret   kubernetes.io/tls   2      6s

k describe secrets prgs-domain-secret
...
...
tls.crt:  1192 bytes
tls.key:  1708 bytes

# Retrieve the certificate
k get secrets prgs-domain-secret -o yaml

# Decode the certificate
base64 -d <<< $(k get secrets prgs-domain-secret -o=jsonpath='{.data.tls\.crt}')

# This block enables TLS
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


# An HTTP request is redirected to HTTPS
curl 172.17.0.240 -I -H "Host: nginx.prgs.corp";
HTTP/1.1 308 Permanent Redirect
Date: Mon, 20 Apr 2026 20:15:07 GMT
Content-Type: text/html
Content-Length: 164
Connection: keep-alive
Location: https://nginx.prgs.corp

# Follow the redirect to HTTPS ( -L / -k )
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

# Or, if you prefer, use --resolve to force how curl resolves the name.
# There is no redirect here, because curl already uses HTTPS.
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

# 🚀 Create Object - Gateway API

```bash

# The Gateway API is an evolution of the Kubernetes network routing model,
# designed to replace and extend the capabilities of the traditional Ingress.
# It provides a collection of API resources (such as GatewayClass, Gateway, HTTPRoute, GRPCRoute, TLSRoute, TCPRoute )
# that make Layer 4 (L4) and Layer 7 (L7) traffic routing more expressive, extensible,
# and aligned with operational roles (infrastructure, cluster, and development).
#
# Main Components

GatewayClass:
# Defines the underlying controller (such as Envoy or Istio) and manages common behavior at the cluster scope.
# GatewayClass separates the role of administrators and developers.
# Administrators define GatewayClasses to enforce consistent policies and select the appropriate controllers.
# At the same time, developers can confidently use those classes when creating Gateways and Routes
# without needing to understand the underlying implementation details.

Gateway:
# Represents the physical or logical instance of the load balancer, containing the listeners (inbound ports and protocols).
# Gateways act as the "front door" of your Kubernetes cluster, while GatewayClasses determine who builds and manages that door.
# Developers define how traffic should flow, and administrators ensure that it is handled securely and consistently.
# This resource works closely with a GatewayClass.
# While the Gateway resource declares the desired configuration (for example, "accept HTTP traffic on port 80"),
# the GatewayClass specifies which controller is responsible for implementing that configuration.

Listeners:
# Specify which ports, hosts, and protocols (HTTP, TCP, TLS) the Gateway will listen on.

#
# Route Types
#

HTTPRoute:
# Manages Layer 7 traffic for HTTP/HTTPS requests, allowing rules based on path or header.
# Defines the rules for routing HTTP traffic from a Gateway listener to backend services,
# often based on conditions like hostnames, paths, or headers.
# HTTPRoutes are associated with one or more Gateways.
# This association ensures a clear separation of responsibilities: platform administrators manage
# the Gateways and their listeners (infrastructure and entry points).
# In contrast, developers manage the HTTPRoutes that define how traffic should flow to backend Services
# (application-level logic). This separation makes the system both more secure and easier to maintain,
# especially in multi-team or multi-tenant environments.
# NOTES:
# HTTPRoutes enable you to define how HTTP traffic reaches your applications,
# while Gateways control where traffic enters the cluster.
# Together, they provide a powerful and flexible model for managing application networking.

GRPCRoute:
# Routes gRPC calls based on specific methods and services.

TLSRoute:
# Routes encapsulated TLS connections without decrypting the content.

TCPRoute / UDPRoute:
# Control Layer 4 (pure transport) traffic based on IP ports, ideal for databases or specific services
# running on a particular port.


# Installation
#
helm install ngf oci://ghcr.io/nginx/charts/nginx-gateway-fabric \
  --namespace nginx-gateway \
  --create-namespace \
  --set nginx.service.type=LoadBalancer


# Deploy the app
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

# Check
k get po,svc
NAME          READY   STATUS    RESTARTS   AGE
pod/foo-app   1/1     Running   0          12s

NAME                  TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
service/foo-service   ClusterIP   10.96.43.7   <none>        80/TCP    12s
service/kubernetes    ClusterIP   10.96.0.1    <none>        443/TCP   39m


# Cluster infrastructure administrator role
# Only allows routes created in the same namespace as this Gateway.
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

# Application route (developer role)
# parentRefs => associates this route with the Gateway created above.
# To target a specific hostname, add:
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

# If your nginx-gateway Service is of type NodePort, you can reach it like this.
#
# Worker IP
k get node -o wide

# Nginx NodePort
kubectl get service/nginx-gateway -n nginx-gateway

# Curl
curl --resolve <DNS>:<Gateway API NodePort>:<Worker IP> http://<DNS>:<NodePort>
curl --resolve shop.example.com:32108:10.104.222.41 http://shop.example.com:32108

```

| Feature | Ingress Controller | Gateway API |
| :--- | :--- | :--- |
| **Scope of Protocols** | Only HTTP and HTTPS (L7). | HTTP, HTTPS, gRPC, TCP, UDP and TLS (L4 and L7). |
| **Governance Model** | Monolithic (a single Ingress file combines infrastructure and application rules). | Role-oriented (infrastructure and application routes reside in separate files). |
| **Portability** | Low (relies on proprietary annotations for features like Canary or CORS). | High (advanced features such as traffic splitting and header rewriting are native). |
| **Route Flexibility** | Limited (basic host and path rules). | Advanced (combinations by method, headers, cookies, and traffic weights). |

[Menu](#-menu)

# 🚀 Create Object - Service Mesh

```bash
# Service Mesh
#
# A service mesh is an infrastructure layer that uses a network of proxies,
# typically deployed as sidecars alongside application Pods, to manage how services communicate with each other.
# These proxies handle both ingress and internal (mesh) traffic based on policies defined by a control plane.
# The control plane distributes configuration, enforces rules, and manages certificates to secure communication.

• Envoy
# A highly modular and extensible proxy, Envoy is widely favored for its open architecture and commitment to remaining non-commercial.
# It serves as an effective data plane component in many service meshes
# and is supported by the community at envoyproxy.io.
# Its flexibility makes it a popular choice for advanced traffic management.

• Istio
# A comprehensive toolset that leverages Envoy proxies through a multi-component control plane.
# Designed for platform independence, Istio offers a flexible and feature-rich service mesh,
# ideal for complex environments requiring robust traffic control and observability.

• Linkerd
# A lightweight, ultrafast service mesh designed for simplicity and ease of deployment.
# It prioritizes performance and a minimal operational footprint while still offering strong observability and reliability.

# Repos
# https://linkerd.io/releases/
# https://github.com/linkerd/linkerd2/releases

export LINKERD2_VERSION=$(curl -sSL https://api.github.com/repos/linkerd/linkerd2/releases/latest | jq -r .tag_name)
curl --proto '=https' --tlsv1.2 -sSfL https://run.linkerd.io/install-edge | sh
export PATH=$HOME/.linkerd2/bin:$PATH
linkerd check --pre

helm install ngf oci://ghcr.io/nginx/charts/nginx-gateway-fabric \
  --namespace nginx-gateway \
  --create-namespace \
  --set nginx.service.type=LoadBalancer

# Install the GatewayAPI CRDs
kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/latest/download/standard-install.yaml

# Validate that Linkerd can be installed
linkerd check --pre

# Install the Linkerd CRDs
linkerd install --crds | kubectl apply -f -

# Install the control plane into the 'linkerd' namespace
linkerd install | kubectl apply -f -

# Validate everything worked!
linkerd check

# Install the viz extension into the 'linkerd-viz' namespace
linkerd viz install | kubectl apply -f -

# Validate the extension works!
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

#************************* Linkerd Setup ***********************
#
# Check
#
k get deployments.apps -n linkerd-viz web -o yaml

# Apply a patch to set the dashboard host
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

# Check
#
k get deployments.apps -n linkerd-viz web -o yaml

# Create a certificate for the Gateway API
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

# Create the credentials
htpasswd -b -c auth admin admin

k create secret generic linkerd-dashboard-auth \
  -n linkerd-viz \
  --from-file=auth \
  --type=nginx.org/htpasswd

rm -f auth

# Check
k get secrets -n linkerd-viz
NAME                              TYPE                 DATA   AGE
gateway-linkerd-nginx-agent-tls   kubernetes.io/tls    3      24m
linkerd-dashboard-auth            nginx.org/htpasswd   1      3m48s
linkerd-gateway-api-tls           kubernetes.io/tls    2      27m
tap-injector-k8s-tls              kubernetes.io/tls    2      45m
tap-k8s-tls                       kubernetes.io/tls    2      45m

# Intercepts the request, causing the browser to prompt for authentication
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

# Define the Gateway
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

# On which port does the service listen?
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

# Check
k get httproutes -n linkerd-viz
NAME           HOSTNAMES                   AGE
http-linkerd   ["linkerd.prgs-corp.xyz"]   14s

# Add an entry to /etc/hosts
echo "192.168.0.241   linkerd.prgs-corp.xyz" | tee -a /etc/hosts

#************************ Managing the Mesh ********************
#
# Deploy the app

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

# Expose the Service
k expose deployment nginx --port=80 --type='ClusterIP' --target-port=80

# Diff
k get deploy nginx -o yaml > nginx.yaml
k get deploy nginx -o yaml | linkerd inject - > nginx-inject.yaml

# NOTES:
# it simply adds an annotation
#
diff nginx-inject.yaml nginx.yaml
<       annotations:
<         linkerd.io/inject: enabled

# Apply
k get deploy nginx -o yaml | linkerd inject - | kubectl apply -f -
k get svc
k scale deploy nginx --replicas=5

# Add the inject annotation to the (argocd) namespace and restart the Pods so the proxy is injected
k get ns argocd -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n argocd

# Add the inject annotation to the (default) namespace and restart the Pods so the proxy is injected
k get ns default -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n default

# Add the inject annotation to the (metallb-system) namespace and restart the Pods so the proxy is injected
k get ns metallb-system -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n metallb-system

# Add the inject annotation to the (nginx-gateway) namespace and restart the Pods so the proxy is injected
k get ns nginx-gateway -o yaml | linkerd inject - | kubectl apply -f -
k rollout restart deploy -n nginx-gateway

```

[Menu](#-menu)

# 🚀 Create Object - IPVS vs iptables

```bash
# Kubernetes components
https://kubernetes.io/docs/concepts/overview/components/

# kube-proxy command reference
https://kubernetes.io/docs/reference/command-line-tools-reference/kube-proxy/

# =================================== IPVS ========================================
#
# How do you check whether you are using iptables or IPVS?
# - If you are using IPVS, there is an interface with the ipvs prefix
#   (e.g. kube-ipvs0)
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
# Cloud providers ( e.g. AWS ) use iptables to route traffic between Pods
#
# ================================= How to Change =================================
#
# How do you change the proxy mode?
# Does the cloud provider support this?
#
# kube-proxy is configured through a ConfigMap

k get cm -n kube-system
NAME                                                   DATA   AGE
coredns                                                1      4h13m
extension-apiserver-authentication                     6      4h13m
kube-apiserver-legacy-service-account-token-tracking   1      4h13m
kube-proxy                                             2      4h13m
kube-root-ca.crt                                       1      4h13m
kubeadm-config                                         1      4h13m
kubelet-config                                         1      4h13m

# By default, kind uses iptables
#
k neat <<< $(k get cm -n kube-system kube-proxy -o yaml) | grep mode
mode: iptables

# Make sure the kernel modules are loaded
modprobe ip_vs
modprobe ip_vs_rr
modprobe ip_vs_wrr
modprobe ip_vs_sh
modprobe nf_conntrack

# The change requires restarting the kube-proxy Pods.
k edit cm -n kube-system kube-proxy -o yaml

kubectl rollout restart daemonset kube-proxy -n kube-system

# ================================= Debug Iptables ==================================

# By default this image exposes port 80
k create deployment --image nginx --replicas 3 nginx

# Create a ClusterIP Service on port 8080 that forwards to port 80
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

# =========================== How to Debug ( ClusterIP ) ==========================
#
# The debugging method is the same for every Service type; I split it by type just to keep things organized.
#
docker exec -it prgs-control-plane bash

root@prgs-control-plane:/# iptables-save > /tmp/iptables
root@prgs-control-plane:/# egrep '10.96.175.117' /tmp/iptables

-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-MARK-MASQ

# -A appends a rule to the end of a chain
iptables -A

# This is the rule that does the redirection
# iptables rules on the host (worker)
# Packets destined to 10.96.175.117/32 (the Service) on port 8080 jump to (KUBE-SVC-2CMXP7HKUVJN7L6M)
-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M

root@prgs-control-plane:/# egrep 'KUBE-SVC-2CMXP7HKUVJN7L6M' /tmp/iptables

-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-MARK-MASQ
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.20:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-BRZDTZFF2SFWJV4H
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.21:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-OI2S57TQ5WH5FOMC
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.22:80" -j KUBE-SEP-473MVOWGJMIYYUKK

# 10.244.0.0/16 is the CIDR Kubernetes uses for Pods
# Everything in this chain (KUBE-SVC-2CMXP7HKUVJN7L6M) that does not come from the Pod network is marked for masquerading (SNAT).
-A KUBE-SERVICES -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-SVC-2CMXP7HKUVJN7L6M
-A KUBE-SVC-2CMXP7HKUVJN7L6M ! -s 10.244.0.0/16 -d 10.96.175.117/32 -p tcp -m comment --comment "default/nginx cluster IP" -m tcp --dport 8080 -j KUBE-MARK-MASQ

# This is where the load balancing happens

# 33% of requests that arrive on this host are forwarded to (10.244.0.20) -m statistic (load-balancing module)
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.20:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-BRZDTZFF2SFWJV4H

# 50% of the remaining requests are forwarded to (10.244.0.21)
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.21:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-OI2S57TQ5WH5FOMC

# All remaining requests are forwarded to (10.244.0.22)
-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.0.22:80" -j KUBE-SEP-473MVOWGJMIYYUKK

# =========================== How to Debug ( NodePort ) ===========================
#
--port # (the Service port)
--target-port # (the nginx port inside the container)

k create deployment --image nginx --replicas 3 nginx
k expose deployment nginx --type=NodePort --name=nginx --port=80 --target-port=80

k get svc
NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
kubernetes   ClusterIP   10.96.0.1       <none>        443/TCP        99m
nginx        NodePort    10.106.211.96   <none>        80:32674/TCP   4s

# This port (32674) is opened on the node ( worker )
docker exec -it prgs-worker2 bash -c "curl localhost:32674"


# =========================  Local Port  ( Kind ) ===============================
k delete svc nginx

# If you are using kind, you can map the NodePort to your local machine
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

# On your local host
netstat -an | grep 30999
tcp4       0      0  *.30999                *.*                    LISTEN

k create service nodeport nginx --node-port=30999 --tcp=80:80

k get svc
NAME         TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)        AGE
kubernetes   ClusterIP   10.96.0.1        <none>        443/TCP        104m
nginx        NodePort    10.107.225.100   <none>        80:30999/TCP   3s

curl localhost:30999

# ============================== Debug ( LoadBalancer ) =========================
# The LoadBalancer is provisioned by the cloud-controller-manager (which talks to the cloud provider's API)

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

# Here it hands off to the ClusterIP chain ( KUBE-SVC-2CMXP7HKUVJN7L6M )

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

# 🚀 Create Object - Traffic Policy

```bash
# This feature is interesting when we have critical applications that require performance.
#
# Traffic Policies, in a scenario with LoadBalancer, work as follows:
#
# Requests arrive via the LoadBalancer external IP and are received by a node in the cluster.
# Once on the node, traffic is directed to the Service (ClusterIP).
# From there, the rules programmed by kube-proxy decide which Pod serves the request.
#
# To view the available Pods, we can list the EndpointSlices:
#
k get endpointslices.discovery.k8s.io
NAME         ADDRESSTYPE   PORTS   ENDPOINTS    AGE
kubernetes   IPv4          6443    172.17.0.2   27m

# These endpoints only show which Pods are available for the Service.
#
# How routing works
#
# The important point is that, by default, kube-proxy can forward the request to any Pod in the cluster,
# regardless of the Node it is running on.
#
# That is:
#
# The request can arrive at Node-A and be forwarded to a Pod on Node-B
#
# This ensures greater resilience and load distribution between Pods.
#
# How this happens internally
#
# kube-proxy, running on each node, programs iptables rules into the operating system kernel.
#
# These rules load balance using probability, for example:
#
# e.g. 33% of requests are served by this Pod.

-A KUBE-SVC-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.5:80" -m statistic --mode random --probability 0.33333333349 -j KUBE-SEP-IZW656N5ZXYN5BEC

# This means that approximately 33% of requests will be forwarded to this specific Pod.
#
# Network impact
#
# Since this communication stays within the cluster network (usually the same VPC or datacenter), it is normally not a problem.
#
# However, it can become a problem when:
#
# The cluster is distributed across multiple zones or regions
# There is significant latency between Nodes
#
# In this case, a request that arrives at Node A may end up being served by a Pod on Node B, generating:
#
# Increased latency
# Higher network consumption
# Possible impact on latency-sensitive applications
#
# That is where the Local traffic policy helps. In this mode:
#
# Traffic is only forwarded to Pods local to the node
# Traffic between nodes is avoided
# The client's source IP is preserved
#
# On the other hand:
#
# If there is no local Pod, the request may fail
# Global balancing between Pods becomes less efficient
#
# In practice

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

# Accessing the ClusterIP routes traffic across all 4 Pods
curl -I http://10.96.247.192

k get pods
NAME                     READY   STATUS    RESTARTS   AGE
apline                   1/1     Running   0          2m30s
nginx-676b6c5bbc-8kggb   1/1     Running   0          4m37s
nginx-676b6c5bbc-n4slr   1/1     Running   0          4m37s
nginx-676b6c5bbc-pbmjh   1/1     Running   0          4m37s
nginx-676b6c5bbc-xkmqp   1/1     Running   0          4m37s

# Open 4 terminals
k logs nginx-676b6c5bbc-8kggb -f
k logs nginx-676b6c5bbc-n4slr -f
k logs nginx-676b6c5bbc-pbmjh -f
k logs nginx-676b6c5bbc-xkmqp -f

# Requests will reach all Pods, even Pods on other workers
kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl
while true; do curl -I http://10.96.247.192; done

# ======================= Configuring Traffic Policy =============================

# How do I check the current traffic policy?
#
# The default is "Cluster"; change it to "Local"

k get svc nginx -o yaml

spec:
  allocateLoadBalancerNodePorts: true
  clusterIP: 10.96.247.192
  clusterIPs:
  - 10.96.247.192
  externalTrafficPolicy: Cluster
  internalTrafficPolicy: Cluster
  ipFamilies:

# Change it to Local
k neat <<< $(k get svc nginx -o yaml) > svc.yaml

  externalTrafficPolicy: Local
  internalTrafficPolicy: Local

# =========================== Debug Traffic Policy =================================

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

# Now traffic is only routed to Pods on the same worker.

egrep 'KUBE-SVL-2CMXP7HKUVJN7L6M' /tmp/iptables
-A KUBE-SVL-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.6:80" -m statistic --mode random --probability 0.50000000000 -j KUBE-SEP-C4VXQDW52UV45WW3
-A KUBE-SVL-2CMXP7HKUVJN7L6M -m comment --comment "default/nginx -> 10.244.1.7:80" -j KUBE-SEP-DST4PJJC54MIXJRG

# Requests only reach Pods on the same node
#
kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl
while true; do curl -I http://10.96.247.192; done

```

[Menu](#-menu)

# 🚀 Create Object - Deployment Strategies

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

# How does Deployment interact with replicasets?
# The Deployment orchestrates the ReplicaSets, and the ReplicaSets create the Pods. Each ReplicaSet defines how many replicas will be running.

# What is a Rolling Update?
# It is the term used when I update my workloads ( Pods ), e.g. through my manifest (Deployment).
#
# The Deployment creates 1 ReplicaSet with 3 Pods; now I need to change the image in the manifest.
#
# When the Deployment is applied, another ReplicaSet ( replicaset2 ) is created with 3 new Pods; this happens gradually.
#
# There are other deployment strategies, e.g. canary, but in this one ( rolling update ) ReplicaSet1 removes (-) a Pod as
# ReplicaSet2 adds (+) a Pod.
#
# Keeping the old ReplicaSet lets me UNDO (roll back) to it.
```

[Menu](#-menu)

# 🚀 Create Object - Deploy Canary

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

# Generating a template
k neat <<< $(k create deployment --image nginx --replicas 0 nginx-blue --dry-run=client -o yaml)

# Create 2 Deployments, blue with 1 replica and green with 9 replicas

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

# All Pods join the same pool (same selector)
selector:
  app: nginx


k get deployments.apps
NAME          READY   UP-TO-DATE   AVAILABLE   AGE
nginx-blue    1/1     1            1           38s
nginx-green   9/9     9            9           38s

kubectl run -i --tty --image alpine apline --restart=Never --rm
apk add curl

i=0; while [[ $i -le 10 ]]; do echo $i; curl nginx -I; let i=i+1; done

# Force each request to open a new TCP connection, so each request can hit a different Pod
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

# 🚀 Create Object - Deploy Blue Green

```bash
# Blue-Green Deploy ( the manual way )
#
# I bring up the entire application in a second set of Pods and switch traffic by changing the Service selector.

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

# Blue represents apache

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

# Green represents nginx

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

# 🚀 Create Object - ConfigMap vs Secrets

```bash

# ConfigMaps and Secrets => Kubernetes objects
#
# ConfigMap => made of key=value pairs
# Secret    => values stored in base64 format
#
# Both inject data into a Pod.
#
# How do you inject them into the Pod?
# - As environment variables
# - Mounted as files in the filesystem
# - A secret usually becomes a text file (e.g. Vault)
#
# Note: a Secret is not encrypted, it is just encoded (base64)
```
[Menu](#-menu)

# 🚀 Create Object - ConfigMap

```bash

# A ConfigMap is a Kubernetes API resource that stores non-sensitive configuration data as key-value pairs or files.
# ConfigMaps decouple configuration from container images, allowing you to modify application settings without rebuilding images.
# They can be populated from literal values, individual files, or entire directories and consumed in Pods as environment variables,
# command arguments, or volume files.

# ConfigMaps store non-sensitive configuration data, such as environment variables or configuration files.

# A ConfigMap can be consumed by Pods and other Kubernetes components in several ways:

• As environment variables
• In commands or arguments
• As mounted volumes
• To customize file names and permissions when mounted.
• By system components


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

# Corefile => the key
# Everything after the "|" is the value (multi-line)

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

# Delete configmap
k delete cm my-config

https://kubernetes.io/docs/concepts/configuration/configmap/

# Generate a template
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

# What if something is wrong?
NAME                    READY   STATUS                       RESTARTS   AGE
nginx-96b46d48d-h6ft2   0/1     CreateContainerConfigError   0          8s

# Get events
k describe pod nginx-96b46d48d-h6ft2

# The error occurred because the ConfigMap does not exist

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


# Notes
# To avoid the error above, use optional: true

# By default, a ConfigMap must exist before a Pod can reference it. To make a ConfigMap optional, add:
optional: true

# Example:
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


# Get the Pod name
k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}'

# Extract variables
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- env | egrep 'VHOSTS_PAULO|API_URL'
VHOSTS_PAULO=prgs.corp
API_URL=https://api.prgs.corp

# Delete everything
k delete deployments.apps nginx && k delete cm virtualhost

#============================= ConfigMap without SubPaths ==============================

# Generate a template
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

# Create the Service
k expose deployment nginx --type=ClusterIP --port=80 --target-port=80

# This way, all HTML in this directory ( /usr/share/nginx/html ) is replaced

kubectl run -i --tty --image alpine test --restart=Never --rm
apk add curl
curl nginx
<html>
  <h1>
    Index.html Prgs Corp
  </h1>
</html>

# Here the whole volume is mounted on the directory, so the original contents of the folder are hidden (replaced).
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- ls /usr/share/nginx/html
index.html


#==================== ConfigMap with subPath - Avoid Replacing =====================

# To avoid replacing the whole directory and replace only index.html, we need to adjust the Deployment.
# With this approach, the folder is not overwritten.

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


# Get the Pod name
k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}'

# Extract variables
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- env | egrep 'VHOSTS_PAULO|API_URL'
VHOSTS_PAULO=prgs.corp
API_URL=https://api.prgs.corp

# Because subPath was used, the original 50x.html file is still there
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- ls /usr/share/nginx/html
50x.html  index.html

# index.html is replaced by the content managed by the ConfigMap.
k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- cat /usr/share/nginx/html/index.html
<html>
  <h1>
    Index.html Prgs Corp
  </h1>
</html>

# More examples...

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

# Check the environment variables...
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

# For the Pod, /etc/cars is a mount point.
# It appears as a separate mount inside the container's mount namespace,
# but this does not mean there is a dedicated physical partition for /etc/cars.

kubectl exec shell-demo -- /bin/bash -c 'df -ha |grep car'
/dev/vda1        96G  4.1G   92G   5% /etc/cars

# Print the file contents
kubectl exec shell-demo -- /bin/bash -c 'cat /etc/cars/car.trim && xargs'
Shelby

```
[Menu](#-menu)

# 🚀 Create Object - ConfigMap Vhost Ingress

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

# Request directly to the Pod - without a virtual host
/ # curl 10.244.1.9
<html>
  <h1>
    Index.html prgs.corp (from the ConfigMap)
  </h1>
</html>

# Request directly to the Pod - with a virtual host
/ # curl 10.244.1.9 -H "Host: app.prgs.corp"
<html>
  <h1>
    I am the App1 index
  </h1>
</html


# Request through the Ingress - without a virtual host
curl 172.17.0.240
<html>
  <h1>
    Index.html prgs.corp (from the ConfigMap)
  </h1>
</html>

# Request through the Ingress - with a virtual host
curl 172.17.0.240 -H "Host: app.prgs.corp"
<html>
  <h1>
    I am the App1 index
  </h1>
</html>

#================================ Projected-Volumes =================================
#
# Lets you combine several sources in one volume and expose the same source under 2 or more paths.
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

# We have 2 different files that reference the same source ( ConfigMap )
k exec nginx-66d8fc6cdb-s9x7q -- bash -c "ls /usr/share/nginx/html"
index.html
index2.html
```

[Menu](#-menu)

# 🚀 Create Object - Secrets

```bash

# Secrets can be mounted as volumes or exposed as environment variables in Pods, providing secure access to containers.
# Secrets store sensitive data, such as passwords or SSH keys, in base64-encoded format.

#**************** Encrypting Secrets at Rest *******************
#
# To enable encryption, you must:

👉 Create an EncryptionConfiguration with one or more encryption keys.

👉 Start the API server with the --encryption-provider-config flag, pointing to the configuration file.

👉 Choose an encryption provider, such as aescbc or kms.

# Once enabled, Secrets are encrypted when written to etcd.
# To fully enable encryption for existing Secrets, you must recreate them, since encryption only occurs on write.

👉 During decryption, all keys for a provider are tried.

👉 For encryption, the first key of the first provider is always used.

👉 To rotate keys, create a new key, restart the kube-apiserver, and then recreate all Secrets to encrypt them with the new key.

# Secrets can be exposed to Pods in two main ways: ( volume file or environment variables )

k create secret --help

# Available Commands:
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

#================================ Secrets From File =================================
#
echo "password" > key.txt

# Set the key name
k create secret generic sec-file-01 --from-file=password=./key.txt
k get secrets
k describe secrets sec-file-01
base64 -d <<< $(k get secrets sec-file-01 -o=jsonpath='{.data.password}')

# Since the key was not provided, the filename becomes the key.
k create secret generic sec-file-02 --from-file=./key.txt
k get secrets
k describe secrets sec-file-02
base64 -d <<< $(k get secrets sec-file-02 -o=jsonpath='{.data.key\.txt}')

# Mixing a literal key with a file
k create secret generic sec-file-03 --from-literal=key=value --from-file=./key.txt
k get secrets
k describe secrets sec-file-03
base64 -d <<< $(k get secrets sec-file-03 -o=jsonpath='{.data.key\.txt}')
base64 -d <<< $(k get secrets sec-file-03 -o=jsonpath='{.data.key}')

#=============================== Encoding Secrets ===================================
#
# Generate a Secret manifest with encoded data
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

# The Secret is mounted as a directory ( /secret ), with one file per key, e.g. ( username ).

k exec -it $(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}') -- cat /secret/username && echo
admin

#*************** Limitations *******************
#
# Secrets are stored on the node in tmpfs (in-memory storage), ensuring they are not written to disk.
# They are only delivered to nodes running the requesting Pod.


# More examples:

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

# 🚀 Create Object - Storage PV

```bash

# A PersistentVolume is a cluster-wide storage resource, either pre-provisioned by an administrator or
# dynamically provisioned by a storage class.
# PVs can be backed by various storage systems, such as NFS, cloud storage (e.g., AWS EBS), or Ceph.
#
# Let's split the storage topic into 3 themes:
# - Dynamic provisioning
# - Static provisioning
# - Access modes
#
#========================== Static Provisioning  ===============================
#
# In this model we consider:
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
# Persistent Volume (PV) => we need a PersistentVolume object; there are several types of persistent volumes,
# and once one is created it can be offered to Pods.
#
# In the PV, you (the admin) define the type, characteristics and size.
# This gives the cluster an object to persist data.
#
# A common scenario is to have an external disk connected to one of the Nodes (Worker).
#
# On that specific node that has the disk attached, you can write the data to that volume.
# This type of provisioning is called "local", e.g. create a 100GB PV
#
# PV => Storage that I am making available
#
# App:
#
# Persistent Volume Claim (PVC) => the app then claims (requests) this volume;
# this object (PVC) requests a piece of it (e.g. 5GB) to serve the Pod.
#
# Note:
# The Pod does not talk directly to the PV
#
# A PVC is a request for part of this storage. Each app has its own PVC.
#

https://kubernetes.io/docs/concepts/storage/volumes/

https://kubernetes.io/docs/concepts/storage/volumes/#local

# To illustrate, we will start with PV (PersistentVolume)
#
# A PV is cluster-scoped, which means it does not belong to ANY namespace.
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


# In my environment, I only have 1 control plane node and 1 worker node
#
docker exec prgs-worker bash -c "mkdir -p /data"
docker exec prgs-worker bash -c "ls -la /"

###################
# Create PV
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

# RECLAIM POLICY => Retain (data will not be deleted)
# STATUS         => Available (not bound to any PVC)

k get pv
NAME             CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM   STORAGECLASS   VOLUMEATTRIBUTESCLASS   REASON   AGE
prgs-worker-pv   1Gi        RWO            Retain           Available                          <unset>
```

[Menu](#-menu)

# 🚀 Create Object - Storage Local Ephemeral Volumes

```bash

# The kubelet creates a directory in the node's local filesystem.
# This directory represents the emptyDir volume.
# The kubelet bind-mounts this directory into the container at:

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

#**************** Local & Ephemeral Volumes ************************

# emptyDir creates a temporary directory on the host node’s filesystem, initialized when
# the Pod is created and deleted when the Pod terminates. Useful for scratch space or temporary caching.
#
# Temporary storage for scratch space, caching, or data sharing between containers in a Pod.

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


# emptyDir uses the local storage of the Node where the Pod is running.

#************************* HostPath ********************************

# * hostPath mounts a file, directory, or device (e.g., file socket, block device) from the host node’s filesystem directly into the Pod.

# Used to access node-specific resources, such as logs or configuration files.

✅ Pros: Direct access to host resources; for flexibility, DirectoryOrCreate and FileOrCreate options allow Kubernetes to create resources on the host if they don’t already exist.

❌ Cons: Tightly coupled to the node; not portable across clusters; potential security risks.


#************************* Network-Based Volumes *********************

• nfs (Network File System): Provides shared file storage that multiple Pods can mount simultaneously.

• iscsi (Internet Small Computer Systems Interface): Offers block-level storage that can be attached over a network.


#************************* Other Volume Types *************************

• downwardAPI: Exposes Pod metadata (e.g., labels, annotations) as files.

• secret: Mounts sensitive data from a Kubernetes Secret (e.g., API keys).

• configMap: Mounts configuration data from a ConfigMap (e.g., settings files).

• projected: Combines multiple sources (e.g., Secrets, ConfigMaps, downwardAPI) into a single volume.

• local: Mounts a local disk or partition, useful for high-performance workloads.

• fc (Fibre Channel), flocker, portworxVolume, quobyte, scaleIO, storageos: Specialized storage for specific platforms or providers.

• persistentVolumeClaim: References a PersistentVolumeClaim for persistent storage.

• csi: Uses a Container Storage Interface driver for flexible, vendor-specific storage.
```

[Menu](#-menu)

# 🚀 Create Object - Storage PVC

```bash

# A PersistentVolumeClaim is a request by a Pod to use a PV that meets specific criteria (e.g., size, access mode).
# Once bound, the PV is reserved for the Pod and persists after the Pod terminates, allowing other Pods to claim and reuse the data.

###################
# Create PVC
###################

https://kubernetes.io/docs/concepts/storage/persistent-volumes/

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims

# In my kind environment, a StorageClass already exists, but it WILL NOT be used for this PVC.
# If I omit storageClassName, the cluster's default StorageClass is used (dynamic provisioning).
#
# Notes:
# So I NEED to set storageClassName to an empty string, and set volumeName to the PV created in the previous step.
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

# Kubernetes binds the PVC to the PV as soon as it finds a valid match.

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


# Let's think...
#
# I created a 1GB PV...
#
# I also created a 10MB PVC, yet I generated 20MB of files.
#
# How is that possible?

✅  A PVC does not limit space by itself.
✅  A local PV has no quota (you need LVM with a size-limited volume, or a StorageClass such as Ceph (RBD) / Longhorn).
✅  Here, the whole filesystem where the PV lives is available. The actual limit depends on the storage backend.
✅  This is expected behavior.

# But shouldn't the excerpt below enforce that?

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

# 🚀 Create Object - Storage PVC ResourceQuota

```bash

# Setup

kubectl create namespace small

# Consider that /opt/sfw is an NFS mount point, or even a partition on your operating system.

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

# Display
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


# I have a PVC bound to a PV located in /opt/sfw
#
# A ResourceQuota of 500Mi was created, as shown above.
#
# My Pod uses this PVC, and the quota already shows 200Mi of the 500Mi in use
#
# Create a 300MB file on the machine that hosts the /opt/sfw folder backing the PV

sudo dd if=/dev/zero of=/opt/sfw/bigfile bs=1M count=300

# The dd command was run outside the Pod, on the machine that serves the PV folder.
# After writing 300MB of data, the ResourceQuota still shows the same values.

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

# Why?
# The ResourceQuota only tracks the size defined in the PVC manifest.
# It does not manage the filesystem itself; ResourceQuota works at the Kubernetes API level.
# It reads the spec.resources.requests.storage field.

# Suppose the PVC was deleted and is now recreated with a value above the quota.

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

# 🚀 Create Object - Storage StorageClass

```bash

#============================= Dynamic Provisioning =============================

                             POD
                              |
                              |
                        StorageClass
                              |
                              |
    (POD Controller) =>   Storage Class => ( NFS / Local Path)

# App
# Nothing changes compared to static provisioning: I still need a PVC to request part of the storage.
#
# Each app has its own PVC.
#
# The difference is that the PVC has a field to set the StorageClass, and the StorageClass defines the storage type.
#
# A StorageClass is like a shelf with several types of storage to choose from, e.g. (EFS, which is AWS's NFS; EBS; NFS; Longhorn)
#
# A controller (provisioner) Pod handles this dynamic behavior; it is the one that creates the PV.
#
# Every dynamic provisioning setup has a controller doing the magic...
#
# StorageClasses => NOT namespaced
#
# The advantage of dynamic volumes: I just pick from the shelf the class that suits my PVC, and Kubernetes
# takes care of the rest, i.e. creating and mounting the PV.


k get storageclasses
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  47m

https://artifacthub.io/packages/helm/kvaps/nfs-server-provisioner

https://medium.com/@dikkumburage/how-to-deploy-nfs-client-provionser-31407a3746c8

# With dynamic volumes, I don't need to set volumeName (PV)
#
# I need to set the storageClassName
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


# Physically, the data is stored on the node
docker exec prgs-control-plane bash -c "ls -la /var/local-path-provisioner"
drwxr-xr-x  3 root root 4096 Apr 23 13:06 .
drwxr-xr-x 12 root root 4096 Apr 23 13:06 ..
drwxrwxrwx  2 root root 4096 Apr 23 13:06 pvc-1f64a261-b8b2-4e36-a8a7-33969078cc41_default_prgs-control-plane-pvc


# Each Pod writes 10 .txt files to the same volume.
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c 'for i in {1..10}; do touch "/data/${HOSTNAME}-$i.txt"; done'
done <<< "$pods"


# Read them back
while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

# All Pods write to the volume.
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

#******************** Dynamic Provisioning ************************

# Allows the cluster to automatically request and provision storage from an external source when a PVC is created.
# This eliminates the need for cluster administrators to manually pre-create Persistent Volumes. Instead,
# when a user submits a PVC, the Kubernetes API server automatically provisions a PV using a predefined StorageClass.

#*************** Using Rook for Storage Orchestration *************

# With Rook, administrators and developers can unify the management of both compute and storage within Kubernetes,
# reducing complexity and embracing the Kubernetes-native pattern of declarative configuration and automation.

# Another example using NFS
#
# Control plane node

sudo apt update && sudo apt install -y nfs-kernel-server
sudo mkdir /opt/sfw
sudo chmod 1777 /opt/sfw/
sudo bash -c 'echo software > /opt/sfw/hello.txt'
sudo cp /etc/exports{,.ori}
echo "/opt/sfw/ *(rw,sync,no_root_squash,subtree_check)" | sudo tee -a /etc/exports
sudo exportfs -ra

# Worker nodes
# Note: my control plane node is called cp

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

# Describe Pod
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

# 🚀 Create Object - Storage Access Modes

| Access Mode | Description | Valid Usage Example | Invalid Usage Example |
| :--- | :--- | :--- | :--- |
| **ReadWriteOnce (RWO)** | The volume can be mounted read-write by a single node. | Two Pods on the same node can write to the volume. | A Pod on a different node tries to mount the same volume → Error `FailedAttachVolume`. |
| **ReadOnlyMany (ROX)** | The volume can be mounted read-only by multiple nodes. | Multiple Pods on different nodes mount the same volume in read-only mode. | The Pod attempts to mount the volume in read-write mode → Access Denied. |
| **ReadWriteMany (RWX)** | The volume can be mounted read-write by multiple nodes. | Pods on multiple nodes can simultaneously read and write to the shared volume. | Storage backend does not support RWX (e.g. some cloud disks) → provisioning fails. |
| **ReadWriteOncePod (RWOP)** | The volume can be mounted read-write by a single Pod on a single node. | A Pod mounts the volume exclusively, ensuring that no other Pods in the cluster access it. | A second Pod attempts to mount the volume (on the same or another node) → Mount rejected due to uniqueness. |

```bash

# With this access mode (ReadWriteOnce), all Pods scheduled on this node can write.
#
# That's why this directory was not mounted on the other worker ( prgs-worker )
#
✅ Meaning: the volume can be mounted read-write by ONE NODE at a time
✅ The filesystem is shared within the same node, not cluster-wide.

#================================== Access Modes ====================================

# AccessModes => a PV defined as ReadWriteOnce has its disk attached to only one node.
#
# More than one Pod can use the same disk, as long as these Pods run on the same worker.
#
# persistentVolumeReclaimPolicy => what happens to the volume when its claim is released?
# With Delete, the volume and all its data are deleted once the PVC is removed.
#
# Each type of storage will support different access modes.

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#access-modes

# ReadWriteOnce ( RWO ) => more than one Pod can use the same disk/volume,
# as long as these Pods run on the same worker, or the storage is shared (NFS).
#
# ReadWriteMany (RWX) => a free-for-all (everyone can read and write)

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

# When the manifest is applied, the kube-scheduler tries to spread the Pods across the cluster nodes.
# What will happen in this scenario above?

k describe pvc prgs-worker-claim

Events:
  Type     Reason                Age                From                                                                                                Message
  ----     ------                ----               ----                                                                                                -------
  Normal   WaitForFirstConsumer  30s                persistentvolume-controller                                                                         waiting for first consumer to be created before binding
  Normal   Provisioning          15s (x2 over 30s)  rancher.io/local-path_local-path-provisioner-57c5987fd4-m2f5m_840e8c44-e7d9-427b-93e5-a2b88ac268c5  External provisioner is provisioning volume for claim "default/prgs-worker-claim"
  Warning  ProvisioningFailed    15s (x2 over 30s)  rancher.io/local-path_local-path-provisioner-57c5987fd4-m2f5m_840e8c44-e7d9-427b-93e5-a2b88ac268c5  failed to provision volume with StorageClass "standard": Only support ReadWriteOnce access mode
  Normal   ExternalProvisioning  10s (x3 over 30s)  persistentvolume-controller                                                                         Waiting for a volume to be created either by the external provisioner 'rancher.io/local-path' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.

# The error is caused by an incompatibility between the volume type and the requested access mode.

accessModes:
  - ReadWriteMany

# But the provisioner being used is local-path-provisioner, and it only supports: ReadWriteOnce (RWO)
# The message "Only support ReadWriteOnce access mode" makes this clear.
#
# How do we fix it?

accessModes:
  - ReadWriteOnce

# With RWO, the Pods either use separate volumes
# or the scheduler places them on the same node.
#
# Or use storage that supports RWX (recommended in this case)
# e.g.:
# NFS
# CephFS
# Longhorn (with RWX enabled)
# GlusterFS
```

[Menu](#-menu)

# 🚀 Create Object - Storage CSIDriver

```bash
#
# A CSIDriver object describes a Container Storage Interface (CSI) driver installed in the cluster (generally available).
#
# CSI is a standard mechanism that lets storage providers offer persistent storage for Kubernetes.
#
# How should this CSI driver behave in the cluster?
#
# It does NOT:

🚫 create records
🚫 create volumes
🚫 provision storage

✅ It only configures how Kubernetes interacts with the CSI driver.

👉
👉 For this lab we are going to use VMs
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

# List StorageClasses
kubectl get sc

# Check that Longhorn storage is enabled on the nodes
kubectl -n longhorn-system get nodes.longhorn.io

kubectl -n longhorn-system get settings.longhorn.io default-replica-count -o yaml

kubectl -n longhorn-system get pods -o wide

kubectl -n longhorn-system get events --sort-by=.lastTimestamp


# What is being installed?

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

# YAML Structure

apiVersion: storage.k8s.io/v1
kind: CSIDriver
metadata:
  name: longhorn.io
spec:
  attachRequired: true
  podInfoOnMount: true
  storageCapacity: true

# How this connects to CSI in practice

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


# List PVC
k get pvc
NAME         STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
nginx-data   Bound    pvc-cf95ce02-4219-4c0b-b0ed-771a91c80e91   1Gi        RWO            longhorn       <unset>                 14m

# Which CSI driver provisioned the PVC
k get pv pvc-cf95ce02-4219-4c0b-b0ed-771a91c80e91 -o yaml

csi:
  driver: driver.longhorn.io
  fsType: ext4

# Check volume attachments
k get volumeattachments

# Get details
k describe volumeattachment csi-0ce87283acb0da652c480808f0295cf5d6f68052add6fb188d532164e41824b0

# Web-UI
k port-forward -n longhorn-system svc/longhorn-frontend 8000:80

export POD=$(k get pod -n nginx-paulo -o custom-columns=":metadata.name" | tail -n 1)
watch -n 1 "k get pod ${POD} -n nginx-paulo"
k exec -it -n nginx-paulo ${POD} -- bash -c "for i in {0..100}; do touch /data/\$i.txt; done"
k exec -it -n nginx-paulo ${POD} -- bash -c "ls /data"

# PVC Pending

# Causes:

Wrong StorageClass
CSI driver not installed
CSIDriver not registered
provisioner not responding

# Pod ContainerCreating

# Causes:

attach failing (attachRequired)
volume not mounted
node plugin crashing

# Volume does not mount
# To troubleshoot:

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

# 🚀 Create Object - Storage / Policy Delete Vs Policy Retain

```bash
https://kubernetes.io/docs/concepts/storage/persistent-volumes/#reclaim-policy

# Delete => default for dynamically provisioned volumes (as soon as the PVC is deleted, the data is deleted)
# Retain => the PVC is deleted, but the data is kept
#
# The policy is set in the StorageClass (reclaimPolicy) or in the PV (persistentVolumeReclaimPolicy)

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

# This means that Deployments using this PVC (volume-persistente) will not have their data deleted
#
Deployment
    │
    └── Pod
          │
          └── PVC ──> PV ──> Longhorn Volume

# When you run...
k delete deployment minha-app

Deployment  ❌
Pod         ❌
PVC         ✅
PV          ✅
Volume      ✅

# The PVC persists because the Deployment does not own the PVC.
#
# Where does (reclaimPolicy: Delete) come into play?
#
# The (Delete) policy is applied when the PVC is deleted.
#
# e.g.:
k delete pvc minha-pvc

PVC             ❌
PV              ❌
Longhorn Volume ❌


# Deleting the Deployment does not automatically delete the PVC,
# even if the PVC uses Longhorn and the StorageClass has ( reclaimPolicy: Delete).

# Using the Retain policy
#
# If I delete the Deployment + PVC, my data is still intact,
# because the Retain reclaim policy guarantees it.

# The PV will still be there, but with status ( Released )
# Notes:
# ******************************************************************
# Once in this state (Released), it can be bound again (after removing its claimRef).
# ******************************************************************

# This is shown in the next topics.
# Notes:

k get pv

# To reuse this PV, adjust the PVC manifest to "specify the PV" (volumeName) and leave storageClassName empty.
#
# e.g.: pv-55be07b6-f39c-41e5-90bc-59885eecdc2d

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

# 🚀 Create Object - Storage / Policy Retain using PV and PVC Manually

```bash

#================================== PVC Policy Retain ===============================
#
# Nothing prevents having multiple StorageClasses in your cluster. In the example below, a PV and PVC are created
# manually, and the PVC references an arbitrary storageClassName

# Create the directory
docker exec prgs-control-plane bash -c "mkdir -p /data"
docker exec prgs-control-plane bash -c "ls /data"

# For this lab, first create the PV
# Because this PV has a node affinity rule,
# Pods using this volume can only run on this node ( prgs-control-plane )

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

# Create PVC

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

# Check

k get pvc
NAME                     STATUS   VOLUME                  CAPACITY   ACCESS MODES   STORAGECLASS            VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Bound    prgs-control-plane-pv   10Mi       RWX            prgs-control-plane-sc   <unset>                 4s

# Although the PVC references a StorageClass called "prgs-control-plane-sc", this StorageClass does not exist in the cluster.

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


# Read them back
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

# Read on the node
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

# What if I delete everything?
#
k delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace

# Delete PVC
k delete pvc prgs-control-plane-pvc
persistentvolumeclaim "prgs-control-plane-pvc" deleted from default namespace

# Delete the PV
k delete pv prgs-control-plane-pv
persistentvolume "prgs-control-plane-pv" deleted

# Read on the node
# The data is there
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

# What happens if I apply everything again (PV/PVC/Deployment)?
k get pods
NAME                     READY   STATUS    RESTARTS   AGE
nginx-6767449f59-h58tb   1/1     Running   0          63s
nginx-6767449f59-pg2sl   1/1     Running   0          63s
nginx-6767449f59-vdxbp   1/1     Running   0          63s

# Read through the Pods
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

# The Pods can mount and read the data normally.
# This is because the data is still on the node and the PV was created with ( persistentVolumeReclaimPolicy: Retain )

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

# 🚀 Create Object - Storage / Policy Retain using StorageClass

```bash

#=========================== StorageClass Policy Retain =============================
#
# The idea here is to apply the same Retain policy used in the PV, but at the StorageClass level
#
# The PV is created inheriting what was defined in the StorageClass
#
# Here, the policy is set in the StorageClass definition
#
# Let's create a custom StorageClass.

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

# List StorageClass
k get sc
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  4h25m
volume-persistente   rancher.io/local-path   Retain          WaitForFirstConsumer   false                  3s

# Create the PVC
#
# Note: here the access mode is...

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

# Check
# NOTE: it stays Pending until a Pod uses this PVC (volumeBindingMode: WaitForFirstConsumer)

k get pvc
NAME                     STATUS    VOLUME   CAPACITY   ACCESS MODES   STORAGECLASS         VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Pending                                      volume-persistente   <unset>                 2s

# Create the Deployment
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

# What does the mount point look like on the node?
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

# Write some data
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c 'for i in {1..10}; do touch "/data/${HOSTNAME}-$i.txt"; done'
done <<< "$pods"

# List directly on the node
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

# 🚀 Create Object - Storage / Recover PVC / Attach PVC to an Existing PV

```bash

# What if I delete everything?
#
k delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace
#
k delete pvc prgs-control-plane-pvc
persistentvolumeclaim "prgs-control-plane-pvc" deleted from default namespace

# List directly on the node
# The data is still there, because of the Retain policy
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

# I no longer have a PVC, but the data is physically stored on this node
# under this NAME ( pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd_default_prgs-control-plane-pvc ).
# How do I mount it again?
#
# NOTE:
# NOTE: THIS IS ONLY POSSIBLE BECAUSE THE PV IS KEPT WHEN THE PVC IS DELETED
# NOTE:

k get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                            STORAGECLASS         VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   10Mi       RWO            Retain           Released   default/prgs-control-plane-pvc   volume-persistente   <unset>                          9m45s

# Recreate the PVC pointing to the existing PV
#
# Note:
# The PV name is set in the PVC (volumeName)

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

# List PVC
k get pvc
NAME                     STATUS    VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS         VOLUMEATTRIBUTESCLASS   AGE
prgs-control-plane-pvc   Pending   pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   0                         volume-persistente   <unset>                 9s

# Notes:
# If the PV lives on a specific node, it is better to add a node affinity rule to the Deployment.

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

# Notes:
# Listing the Pods...
# Nothing started!!!
#
NAME                     READY   STATUS    RESTARTS   AGE
nginx-6767449f59-2jhlp   0/1     Pending   0          2s
nginx-6767449f59-8blp8   0/1     Pending   0          2s
nginx-6767449f59-hrxn8   0/1     Pending   0          2s

# This happens because the PV is still bound to the old, deleted PVC
# The (Released) status shows exactly that.
#
k get pv
NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                            STORAGECLASS         VOLUMEATTRIBUTESCLASS   REASON   AGE
pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd   10Mi       RWO            Retain           Released   default/prgs-control-plane-pvc   volume-persistente   <unset>                          25m

# ---------------------- Hard Core -------------------------
# One solution would be to use static provisioning:
# set storageClassName to ""
# and point to the PV with the volumeName field
#
# Another alternative is to edit the PV and remove the old claim reference
# e.g.: remove the entry ( claimRef => uid: 0e436051-7441-42d5-83d9-3a8362ee0d34 )
# ---------------------------------------------------------

# Apply the patch...
kubectl patch pv pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd -p '{"spec":{"claimRef": null}}'

k delete deployments.apps nginx
k delete pvc prgs-control-plane-pvc

# Apply the PVC again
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


# The Pods can mount and read the data normally, because the volume's reclaim policy is Retain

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

# 🚀 Create Object - Storage / Re-Create PV and Attach PVC to Existing Data

```bash

#================================= PV Policy Retain =================================
#
# I created a StorageClass with the Retain policy, but deleted the PV
# What now?
#
k delete deployments.apps nginx
deployment.apps "nginx" deleted from default namespace

k delete pvc prgs-control-plane-pvc
persistentvolumeclaim "prgs-control-plane-pvc" deleted from default namespace

k delete pv pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd
persistentvolume "pvc-25c56de4-a766-4d72-9ecf-566c0074cbfd" deleted

# My volume is orphaned
#
# However, the data still exists on the node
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

# Recovering an orphaned volume is a manual process.
#
# Create the PV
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

# Create the PVC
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

# List the PVC
k get pvc
NAME             STATUS    VOLUME          CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
pvc-recuperado   Pending   pv-recuperado   0                                        <unset>                 3s

# Create the app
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

# List the contents
#
pods=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')

while IFS= read -r pod;
do
  k exec $pod -- bash -c "ls /data"
  echo "-------------------"
done <<< "$pods"

# The Pods can mount and read the data normally, because the volume's reclaim policy is Retain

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

# 🚀 Create Object - HPA / VPA

```bash
#
# Generally, HPA targets 80% CPU utilization, but you can configure custom metrics, such as memory usage or application-specific metrics, via the Kubernetes Metrics Server.
#
# HPA relies on the Kubernetes Metrics Server, which aggregates metrics (e.g., CPU, memory) collected by the kubelet every 15 seconds and exposes them approximately every minute.
#
# HPA queries metrics every 15 seconds to determine if scaling is needed. It scales up immediately when additional pods are required but delays scaling down by 300 seconds (5 minutes) to avoid premature reductions during workload fluctuations.
#
# While CPU is the default metric, HPA can also scale workloads based on other metrics, such as memory usage or custom application metrics, queried through REST APIs.

# Cluster Autoscaler (CA)
The Cluster Autoscaler (CA) adjusts the number of nodes in a Kubernetes cluster based on pod scheduling demands and resource utilization, complementing HPA and VPA.

• Scaling up
# If a Pod cannot be scheduled due to insufficient resources, CA requests additional nodes from the cloud provider. Scale-up decisions are evaluated every 10 seconds.

• Scaling down
# Nodes that remain underutilized for 10 minutes or longer are removed to reduce costs. Scale-down checks occur every 10 minutes, with rechecks if failures occur.

• Node Provisioning
# The time to provision new nodes depends on the cloud provider (e.g., AWS, GCP, Azure).

#
# HPA scales pod replicas, while CA ensures sufficient nodes are available to accommodate them. This combination is effective for dynamic, cloud native environments.
# Combining HPA and VPA on the same workload can lead to conflicts, as their scaling actions may interfere.
# VPA and CA do not directly conflict, as CA operates at the node level. However, monitor VPA’s resource adjustments to avoid triggering excessive node scaling by CA.
#
#
# Vertical scaling vs horizontal scaling (components that monitor resources)
#
#================================ Horizontal (HPA) =================================
#
# Deployment => ReplicaSet => Pod
#
# We attach a new object called HPA to the Deployment. It watches some metrics (CPU / RAM),
# but external metrics can also be used. Once the metric crosses the defined threshold, the HPA scales the Pods.
#

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/

https://kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/

# The kube-controller-manager has startup flags (see the link above) that define HPA behavior
# e.g.: --horizontal-pod-autoscaler-xxxx
#
# In managed environments, you will rarely tune these, since you have no control over the control plane.
#
# How does HPA collect metrics?

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#support-for-resource-metrics

✅ Resource metrics (CPU / memory)
✅ Custom metrics API (e.g. metrics collected from Prometheus)
✅ External metrics (e.g. requests, SQS queue, etc.)

# NOTE:
# metrics-server must be deployed in the cluster
#
# Resource metrics (CPU / memory) - metrics-server
metrics.k8s.io API

# Custom / external metrics
custom.metrics.k8s.io API.
external.metrics.k8s.io API.

# Resources consumed by the Node
k top nodes
NAME                 CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
prgs-control-plane   532m         4%       1570Mi          10%

# Resources consumed by Pods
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
# Note:
#
# Requests are always used when a Pod is placed on a node.
# They are taken into account when choosing the node for the Pod.
# The kube-scheduler decides which worker the Pod runs on by evaluating these resources.
# ==========================================================================
# Note:
#
# The key is to declare resources in the Deployment
# HPA utilization is calculated against the ( requests ).
# Limits define the maximum CPU / RAM a Pod can use (hard limit)
# The HPA does not look at limits to make scaling decisions.
# The scheduler also places new Pods based on requests.

k explain horizontalpodautoscalers.spec
k explain horizontalpodautoscalers.spec.metrics.resource.target
k explain horizontalpodautoscalers.spec | grep required
maxReplicas	<integer> -required-
scaleTargetRef	<CrossVersionObjectReference> -required-

# A namespaced resource
k api-resources | grep hpa
horizontalpodautoscalers            hpa                               autoscaling/v2                    true         HorizontalPodAutoscaler

k neat <<< $(k autoscale deployment nginx --cpu=50 --min=1 --max=5 --dry-run=client -o yaml)

# HPA (based on CPU millicores)
# When workloads vary greatly
# When you need absolute CPU values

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

# HPA output when using millicore-based rules
k get hpa
NAME    REFERENCE          TARGETS      MINPODS   MAXPODS   REPLICAS   AGE
nginx   Deployment/nginx   cpu: 0/10m   1         5         1          51m


# HPA (based on % CPU utilization)
#
# When requests.cpu is well defined
# For the vast majority of workloads (APIs, web, microservices)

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

# Validate the process
# Watch the HPA
k get hpa -w
nginx   Deployment/nginx   cpu: 0%/50%     1         5         1          114s

nginx   Deployment/nginx   cpu: 20%/50%    1         5         1          5m1s
nginx   Deployment/nginx   cpu: 200%/50%   1         5         1          5m31s
nginx   Deployment/nginx   cpu: 200%/50%   1         5         4          5m46s
nginx   Deployment/nginx   cpu: 110%/50%   1         5         4          6m1s

# Generate stress load on nginx
k run --image alpine --rm -it teste-curl sh
apk add curl
while true; do curl -I nginx; done

# Watch the Pods being created.
k get pods
nginx-7577f95fd6-2zqjb   0/1     ContainerCreating   0          5s
nginx-7577f95fd6-hdmbf   0/1     ContainerCreating   0          5s
nginx-7577f95fd6-sl8fh   1/1     Running             0          30m
nginx-7577f95fd6-vhn74   0/1     ContainerCreating   0          5s

# After the stress load ends, the replicas go back to the minimum.
# Even with low CPU, the HPA “holds” the Pods for a few minutes before removing them

k get pods
NAME                     READY   STATUS        RESTARTS   AGE
nginx-7577f95fd6-2zqjb   1/1     Terminating   0          6m32s
nginx-7577f95fd6-8kx5t   1/1     Terminating   0          5m47s
nginx-7577f95fd6-hdmbf   1/1     Terminating   0          6m32s
nginx-7577f95fd6-sl8fh   1/1     Running       0          36m
nginx-7577f95fd6-vhn74   1/1     Terminating   0          6m32s
teste-curl               1/1     Running       0          7m50s

# How to make scale-down faster:
# add the block below to the manifest...

  behavior:
    scaleDown:
      stabilizationWindowSeconds: 30
      policies:
      - type: Percent
        value: 100
        periodSeconds: 15

# Ex:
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

# Another lab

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

# Run the load test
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


#***************************** How HPA calculates replicas *****************************
#

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#algorithm-details

# ceil => rounds up (Go function)

# Formula used to determine how many replicas are needed to handle the load.
# It calculates the desired number of replicas
#
# currentReplicas => current number of replicas in the Deployment
# desiredMetricValue => the HPA target (e.g. averageUtilization)
# currentMetricValue => current usage, calculated relative to the requests ( requests => cpu: 10m )
k get hpa
NAME        REFERENCE          TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
nginx    Deployment/nginx    cpu: 0%/50%       1         5         1        105m

# Ex:
# Suppose my app requests 10m (millicores / millicpu), but right now it is idle and the Pod is using 3m of CPU.
# 10m was defined for this Pod; for the HPA, this value represents 100%.
# This 10m is the request, because that is the field the HPA works with.
#
k top pods
NAME                     CPU(cores)   MEMORY(bytes)
nginx-7577f95fd6-sl8fh   0m           10Mi

# Imagine you defined this in your HPA
# Suddenly your Pod starts using 12m CPU: 12m is greater than 10m, so it is above 100%
# The 10m represents the total CPU tolerated by the HPA (100%)

- resource:
    name: cpu
    target:
      averageValue: 10m
      type: AverageValue
  type: Resource

# Pods running without load
k get hpa
NAME    REFERENCE          TARGETS      MINPODS   MAXPODS   REPLICAS   AGE
nginx   Deployment/nginx   cpu: 0/10m   1         5         1          73m

# Pods running under load
k get hpa
nginx   Deployment/nginx   cpu: 10m/10m   1         5         4          69m

# Rule of three
10m -- 100%
32m -- x
10x = 3200
x = 320%

# So the request defined in the manifest (10m) is equivalent to 100%
# This value is the basis for the HPA calculation.
# So Pods using 32m are using 320% of the requested CPU (with a 60% target, as below):

desiredReplicas = ceil[currentReplicas * ( currentMetricValue / desiredMetricValue )]

desiredReplicas = ceil[1 * ( X / 60 )]

desiredReplicas = ceil[1 * ( 320 / 60 )]

desiredReplicas = ceil[1  * ( 5.3 )]

desiredReplicas = 6

# In practice
watch kubectl top pod nginx-599d9c6bc5-twzk8
NAME                     CPU(cores)   MEMORY(bytes)
nginx-599d9c6bc5-twzk8   58m           3Mi

# Suppose that
# 58m => by the rule of three, that is about 580%

desiredReplicas = ceil[1 * ( 580 / 60 )]

desiredReplicas = ceil[1 * ( 9.666 )]

desiredReplicas = 10

# Therefore, 10 replicas would be needed to meet this demand.
# While the average usage stays above the target, the HPA keeps adding Pods (not nodes).

k get hpa -w
NAME        REFERENCE          TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
nginx-hpa   Deployment/nginx   cpu: 0%/60%     1         50        1          92s
nginx-hpa   Deployment/nginx   cpu: 580%/60%   1         50        1          5m16s
nginx-hpa   Deployment/nginx   cpu: 23%/60%    1         50        10          11m
nginx-hpa   Deployment/nginx   cpu: 1%/60%     1         50        10          11m
nginx-hpa   Deployment/nginx   cpu: 0%/60%     1         50        10          12m

https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#default-behavior

# The stabilization window defines how Kubernetes scales Pods down (this is the tricky part)
# It is used for scale-down.
#
# Default (300s / 5 minutes)

k explain hpa.spec
k explain hpa.spec.behavior
k explain hpa.spec.behavior.scaleDown
k explain hpa.spec.behavior.scaleDown.stabilizationWindowSeconds


#================================= Vertical (VPA) ===================================
#
# Deployment => ReplicaSet => Pod
# NOTE: by default, the VPA updater only evicts Pods of workloads with at least 2 replicas
# How does it behave?
#
# It evicts one of the Pods; when the new Pod is created, the VPA intercepts it and adjusts its requests/limits to
# the value recommended by the VPA, and then the Pod starts.
#
# Monolithic applications are a good use case for VPA
# Just like HPA, VPA works with requests.
#
#
# VPA is not automatically deployed

https://github.com/kubernetes/autoscaler

# NOTE: check out the latest stable tag
#
# VPA acts on events
#
# cluster-autoscaler is used with cloud providers to scale nodes
#
# Manual deploy
git clone https://github.com/kubernetes/autoscaler.git
git checkout vertical-pod-autoscaler-1.32.7
cd vertical-pod-autoscaler/
./hack/vpa-up.sh

# Deploy with Helm
helm repo add fairwinds-stable https://charts.fairwinds.com/stable
helm repo update
helm install vertical-pod-autoscaler fairwinds-stable/vpa \
  --namespace vertical-pod-autoscaler \
  --create-namespace \
  --wait

# Check
k describe pods -n vertical-pod-autoscaler vertical-pod-autoscaler-vpa-admission-controller-7f4667b6fszspr

# How does VPA work?
# It intercepts Pod creation and dynamically adjusts requests/limits; note that it acts at the Pod level.
# It uses a mutating webhook to do this.

k get mutatingwebhookconfigurations
NAME                                         WEBHOOKS   AGE
vertical-pod-autoscaler-vpa-webhook-config   1          3m18s

# YAML
k get mutatingwebhookconfigurations vertical-pod-autoscaler-vpa-webhook-config -o yaml

# Requests that trigger this mutating webhook:
# - Any create call on the Pods resource. Whenever a Pod is created, it goes through this webhook
# - Whenever a VPA is created or updated
#
# What does it do?
#
# It sends the request to its Service (the VPA webhook)

  service:
      name: vertical-pod-autoscaler-vpa-webhook
      namespace: vertical-pod-autoscaler
      port: 443

k get svc -n vertical-pod-autoscaler

# What is behind this service?
k get endpointslices.discovery.k8s.io -n vertical-pod-autoscaler
NAME                                        ADDRESSTYPE   PORTS   ENDPOINTS     AGE
vertical-pod-autoscaler-vpa-webhook-r59kl   IPv4          8000    10.244.0.23   8m42s

# Which Pod is this ( 10.244.0.23 )?
k get pods -A -o wide | grep 10.244.0.23
vertical-pod-autoscaler   vertical-pod-autoscaler-vpa-admission-controller-7f4667b6fszspr   1/1     Running   0          9m56s   10.244.0.23

# Note:
#
✔️ Vertical Pod Autoscaler calculates new requests
✔️ It can recreate the Pod to apply these values
✔️ It uses the Target value, not the YAML manifest

# Who defines the final value?
#
👉 The VPA recommender
👉 It calculates:

Target:
  cpu: 350m
  memory: ~335Mi

# EvictedPod ... to apply resource recommendation
👉 This means:

✔️ VPA calculated
✔️ VPA decided
✔️ VPA evicted the Pod
✔️ VPA applied new requests

💥 VPA DOES NOT react directly to OOM

❌ it doesn’t say “it went OOM → raise to 1GB”
✅ it says “average usage indicates you need ~335Mi”

#********************************* VPA in Practice ***********************************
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

# Check the resources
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

# Watch events live
# For this lab, nothing new shows up yet.
# Note that after the Pods above are created, there are no new create events.
k get events --sort-by=.lastTimestamp -w
...
...
...

# Check the Pod usage
watch kubectl top pod -l app=stress
NAME                     CPU(cores)   MEMORY(bytes)
stress-59788cbb7-6f9xs   1m           0Mi
stress-59788cbb7-8lht5   0m           0Mi
stress-59788cbb7-jxc7v   0m           0Mi

# Apply the VPA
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

# After the VPA was applied, the Pods were evicted and recreated.
# Since I have 3 Pods, it did this for each one.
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


# Why did it evict and recreate the Pods?
# The Recommendation field sets the rules of the VPA game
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


# Generate stress load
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

# Note that the VPA has already changed the resources to the value it recommended.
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
# Generate load.
#
# Watch
watch -n 2 "kubectl get pod -l app=nginx -o wide"

k get events --sort-by=.lastTimestamp -w

# Run the stress test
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

# Run the stress test - another way
k run --image alpine --rm -it teste-curl sh
apk add curl
while true; do curl -I nginx-service; done
```

[Menu](#-menu)

# 🚀 Create Object - CNI

```bash
# The CNI differs between clusters (AWS / Azure)
# CNI is a specification of how the network should behave in a Kubernetes cluster.
# This leads to a wide variety of implementations, since each cloud provider has its own needs.

# So it is not implemented by the Kubernetes core, but by whoever provides the network plugin (e.g. the vendor offering Kubernetes as a service).

# A Pod can communicate with any other Pod, regardless of which node it runs on, without NAT.
# The CNI agent must be able to configure networking for every Pod on the node.
# The CNI plugin usually runs as a DaemonSet on each node in the cluster

k get pods -n kube-system -o wide | grep kindnet

kindnet-7npgk   1/1     Running   0          4h50m   172.17.0.2   prgs-control-plane  <none>           <none>

# Create a Deployment and a Service
k create deployment --image=nginx nginx
k create service clusterip nginx --tcp=80:80

k get pods -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP            NODE                 NOMINATED NODE   READINESS GATES
nginx-66686b6766-xgt78   1/1     Running   0          71s   10.244.0.32   prgs-control-plane   <none>           <none>

# List the interfaces on the host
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

# Why are so many network interfaces created on the host? Don't they conflict?
👉 Because each Pod needs its own "virtual network card".
👉 In Kubernetes, a Pod does not use the node's interface directly.
👉 Each Pod gets its own network namespace in the host kernel (which isolates the network).
👉 Then a veth pair is created:

[pod netns] eth0 <------> vethXXXX [node]

👉 It is literally a “virtual Ethernet cable”.
👉 one end is in the Pod's namespace, the other end is on the node.
👉 traffic enters one side and leaves the other
👉 each end is an interface: one on the node, one in the container

# Don't these identical IPs conflict?
👉 The IP represents ONLY this endpoint.
👉 It is a /32 (no subnet)

# Why does Linux allow the SAME IP on different interfaces?
👉 the routes are point-to-point
👉 policy routing is used
👉 namespaces are used
👉 or the address is used as an internal CNI next hop

# Ex:
inet 10.244.0.1/32 scope global vethXXXX

# In practice
pod A <-> veth A uses 10.244.0.1
pod B <-> veth B uses 10.244.0.1

pod1 ===== private network ===== node
pod2 ===== private network ===== node
pod3 ===== private network ===== node

👉 each pod needs its own TCP/IP stack
👉 network isolation
👉 independent firewall
👉 independent routing
👉 independent policy
👉 independent observability

1 pod = 1 netns = 1 eth0 = 1 veth pair


#************************************ Debug CNI ************************************
#
# With this long list of network interfaces, which one serves my Pod ( nginx-66686b6766-xgt78 )?
k get pods -o wide
NAME                     READY   STATUS    RESTARTS   AGE   IP            NODE                 NOMINATED NODE   READINESS GATES
nginx-66686b6766-xgt78   1/1     Running   0          24h   10.244.0.32   prgs-control-plane   <none>           <none>



# Note:
# The 10.244.0.1/32 you saw is NOT the pod's IP.
# It is usually the gateway/next-hop IP used by the CNI.
#
# Find the other end of the veth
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

# In ( veth82067b25@if2 ), the @if2 means that:
👉  the other end of the veth pair is interface index 2 inside the Pod's namespace.
👉  You need to check each CNI network namespace to find which one belongs to the Pod.

# Inspect the namespace ( cni-aa5c9c4e-2a72-db95-c2b8-ef261bf21dc2 )
# e.g.:
docker exec prgs-control-plane bash -c "nsenter --net=/var/run/netns/cni-aa5c9c4e-2a72-db95-c2b8-ef261bf21dc2 ip link"

1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN mode DEFAULT group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
2: eth0@if3: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 3a:ba:dd:52:a3:38 brd ff:ff:ff:ff:ff:ff link-netnsid 0

# What does this mean?
👉 the host sees if2 (the peer's index inside the Pod)
👉 the Pod sees if3 (the peer's index on the host)

# Notes:
#****** How to identify which CNI network namespace belongs to my Pod? ******
# Notes:

# Export the variable
export cnis=$(docker exec prgs-control-plane bash -c "ip link | egrep -o 'cni-[a-z0-9-]+'")

# Print
docker exec prgs-control-plane bash -c "printf '%s\n' \"${cnis}\""

# nsenter default output
2: eth0@if33: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netnsid 0
    inet 10.244.0.32/24 brd 10.244.0.255 scope global eth0
       valid_lft forever preferred_lft forever

# Regex
# (?<=inet\s)\d+(\.\d+){3}
# (?<=...) → positive lookbehind ( looks back )
# inet     → literal text matching the inet keyword
# \s       → a whitespace character
# Captures the IPv4 address after this match
# e.g.:
# 10.244.0.32 => the Pod's IP ( nginx )

while read -r cni;
do
  match=$(docker exec prgs-control-plane bash -c "nsenter --net=/var/run/netns/${cni} ip -4 addr show eth0 | grep -oP '(?<=inet\s)\d+(\.\d+){3}'")
  [[ ${match} == "10.244.0.32" ]] && echo "${cni} - ${match}"
done <<< ${cnis}

# So the network namespace serving the nginx Pod is...
cni-bab69db5-ed3d-ef0e-4aae-2c8fc10d3c25 - 10.244.0.32
```

[Menu](#-menu)

# 🚀 Create Object - DNS

```bash
# kube-dns name resolution
k get svc -n kube-system
NAME             TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)                  AGE
kube-dns         ClusterIP   10.96.0.10      <none>        53/UDP,53/TCP,9153/TCP   78m
metrics-server   ClusterIP   10.108.129.79   <none>        443/TCP                  73m

# Create a Deployment and a Service
k create deployment --image=nginx nginx
k create service clusterip nginx --tcp=80:80

pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}')
k exec -it $pod -- bash -c "cat /etc/resolv.conf"

search default.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5

# Who generates this resolv.conf?
# The kubelet itself

👉 Search => Defines the automatic search domains.
nginx.default.svc.cluster.local
nginx.svc.cluster.local
nginx.cluster.local

👉 Nameserver => DNS server IP.
👉 options    => ndots:5

# It controls when a name is considered “absolute” (FQDN) or “relative”.
# If the hostname has FEWER than 5 dots (.), the resolver tries the search domains first.
# e.g.:
# curl google.com
# It will try to resolve...
# google.com.default.svc.cluster.local
# google.com.svc.cluster.local
# google.com.cluster.local
# before finally trying...
# google.com

# These are the Pods that answer these queries
k get endpoints -n kube-system kube-dns
NAME       ENDPOINTS                                               AGE
kube-dns   10.244.0.2:53,10.244.0.4:53,10.244.0.2:53 + 3 more...   14m

k get pods -n kube-system -o wide | grep coredns
coredns-66bc5c9577-9wjg7                     1/1     Running   0          15m   10.244.0.2   prgs-control-plane   <none>           <none>
coredns-66bc5c9577-t4k6n                     1/1     Running   0          15m   10.244.0.4   prgs-control-plane   <none>           <none>

# Monitor the logs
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

# Note that the CoreDNS logs do not show the name resolution queries
# How do we enable logging and debugging?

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

# After modifying the ConfigMap, restart the Pods
k rollout restart -n kube-system deployment coredns
deployment.apps/coredns restarted

# Run monitoring again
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


# If you have an internal DNS server for another domain, how do you make that domain resolvable in the cluster?
# Configure a forward to that external DNS server in CoreDNS.

k get cm -n kube-system coredns
k get cm -n kube-system coredns -o yaml
k edit cm -n kube-system coredns -o yaml

# Add a new server block; in my case, the block is for "interno.prgs.corp"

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

# Restart the Pods
k rollout restart -n kube-system deployment coredns

# In this scenario, the external DNS server is 192.168.56.56 ( vault.interno.prgs.corp points to it )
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

#****************************** Rewrite Domain ***************************

# What is the use case for this?
# Let's assume there is a Pod with a sidecar:
# 1 - container listening on port 3000 (Rails)
# 1 - container listening on port 80 (Nginx)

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


# The Nginx container does a (proxy_pass) to the Rails port when a request needs to be processed by Rails.
# When the request is for a static file, Nginx serves it directly.
# This assumes Nginx is configured to accept requests for this virtual host only under the name ( monolito.financas.example.com ),
# because the application requires certificates for that name inside the Pod.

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


# Set up the rewrite

k -n kube-system get svc kube-dns -o yaml
k get pod -l k8s-app=kube-dns -n kube-system --show-labels
NAMESPACE     NAME                       READY   STATUS    RESTARTS   AGE   LABELS
kube-system   coredns-66bc5c9577-v27mk   1/1     Running   0          71m   k8s-app=kube-dns,pod-template-hash=66bc5c9577
kube-system   coredns-66bc5c9577-vzmg4   1/1     Running   0          71m   k8s-app=kube-dns,pod-template-hash=66bc5c9577

k -n kube-system get configmaps
k -n kube-system get configmaps coredns -o yaml
k -n kube-system get configmaps coredns -o yaml > /tmp/coredns-backup.yaml
k -n kube-system edit configmaps coredns

# What does this configuration do?
#
# CoreDNS rewrites the queried name before resolving it.
#
# With this setup, you are telling CoreDNS:
#
# "If you receive a query for <something>.example.com, transform that query into <something>.default.svc.cluster.local."
#
# This does not mean that CoreDNS has become an authoritative DNS server for the entire example.com domain.
#
# It turns this:
# monolito.financas.example.com
#
# Into this:
# nginx.default.svc.cluster.local
#
# CoreDNS rewrites the name in the response before delivering it to the client.
#
# The `stop` directive tells the rewrite plugin:
#
# If a rule in this block matches, stop processing other rewrite rules.
#
# Why is this particularly interesting?
#
# Because now example.com works as a transparent alias for Kubernetes Services.
#
# This is important for clients that validate the name (e.g. TLS).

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



# Restart the Pods
k rollout restart deployment coredns -n kube-system
k get pod -l k8s-app=kube-dns -n kube-system --show-labels

# ndots defines how many dots (.) a name needs to be considered "absolute" for resolution.

| Queried name                  | Dots | With `ndots:2`       |
| ----------------------------- | ---- | -------------------- |
| `nginx`                       | 0    | tries `search` first |
| `nginx.financas`              | 1    | tries `search` first |
| `nginx.financas.example.com`  | 2    | treated as absolute  |
| `nginx.financas.example.com.` | 3+   | absolute             |

# Why does Kubernetes use ndots:5?
#
# It is optimized to make resolving internal Kubernetes names easier.
curl http://nginx
curl http://nginx.default

search default.svc.cluster.local
       svc.cluster.local
       cluster.local

nginx.financas.default.svc.cluster.local
ping nginx.default.svc.cluster.local

# NOTES:

# Marketing
k create ns marketing

k neat <<< "$(
  k create deployment --image=nginx nginx -n marketing --dry-run=client -o yaml |
  yq '.spec.template.spec.dnsConfig.options += [{"name":"ndots","value":"2"}]'
)" | k apply -f -

k expose deployment nginx --type=ClusterIP --port=80 -n marketing

# Financas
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

# Test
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

# 🚀 Kubernetes Secure - Authentication Methods

```bash
#
# In its simplest form, Kubernetes supports authentication through certificates, tokens, or basic authentication (username and password).
# More advanced options include webhooks to verify bearer tokens and integration with external identity providers using OpenID Connect (OIDC).

# User management
# The Kubernetes API does not create or store user accounts.
# Instead, user identities should be managed externally, such as through your organization’s identity provider or authentication system.

# Service accounts
# Processes and Pods often use service accounts to authenticate when accessing the API.
# These accounts are created and managed within Kubernetes itself and are the recommended
# way for workloads to communicate with the control plane.
# In other words, the Pod starts out already authenticated.

• --basic-auth-file
# Enables authentication with a username and password file (removed in Kubernetes 1.19).

• --token-auth-file
# Uses static tokens for authentication.

• --oidc-issuer-url
# Connects to an external OpenID provider.

• --authorization-webhook-config-file
# Uses a webhook service for authorization decisions.


# Kubernetes does not maintain a registry of human users within etcd.
# The kube-apiserver authenticates a request through one or more configured mechanisms and transforms
# the presented credentials into an identity (username/groups), which is then subject to authorization, normally RBAC.
#
#
# Authentication does not necessarily mean a certificate. The result of authentication is an identity.
#
# After authentication comes authorization (RBAC).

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

# Historically, Kubernetes supported HTTP Basic Authentication. In this model, the client sends an HTTP request like this:

GET /api/v1/namespaces/default/pods HTTP/1.1
Host: kubernetes.example.com
Authorization: Basic YWRtaW46c2VjcmV0

# This Basic value decodes to...
YWRtaW46c2VjcmV0 => admin:secret

# How would the kube-apiserver know who admin is?

# You configure the API server to use a user/password file.

Historically, it would look something like this:
/etc/kubernetes/basic-auth.csv
admin,super-secret-password,1000
paulo,another-password,1001

# The API server can authenticate with these mechanisms:
#
#======================= Certificate =======================
#
X.509 certificate
        │
        │ CN=paulo
        ▼
kube-apiserver
        │
        ▼
username = paulo

#======================= Basic Auth ========================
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

# In other words, the authentication mechanism may change, but the result for RBAC is conceptually similar:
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

# The important point is to separate identity from authorization.
#
# The CN=estagiario (intern) becomes the identity presented to Kubernetes during TLS authentication.
#
# The kube-apiserver does not need to query etcd to find out who the intern is.
#
# It can determine the identity from the certificate.
#
# So where does the user exist?
#
# Outside of Kubernetes.
#
# In this model, the user "exists" because the system that issued the certificate says so.
CA
│
├── estagiario's certificate
├── joao's certificate
├── maria's certificate
└── pedro's certificate

```


[Menu](#-menu)

# 🚀 Kubernetes Secure - Authorization

```bash
#
# After a request has been authenticated, Kubernetes must determine whether the authenticated identity has permission
# to perform the requested action. This process is called authorization.
# Without authorization, even a valid, authenticated request cannot proceed.

# Uses Role-Based Access Control (RBAC), the default and most common mode.
# RBAC defines permissions through roles and bindings based on users, groups, and service accounts,
# specifying which actions (verbs) can be performed on which resources.
• --authorization-mode=RBAC

# Delegates authorization decisions to an external service through a webhook API,
# allowing integration with custom or enterprise security systems.
• --authorization-mode=Webhook

# Rejects all requests (useful for testing or locking down a cluster during troubleshooting).
• --authorization-mode=AlwaysDeny


# Allows all requests without checking permissions (not recommended for production, but sometimes used for testing).
• --authorization-mode=AlwaysAllow

sudo cat /etc/kubernetes/manifests/kube-apiserver.yaml

```


[Menu](#-menu)

# 🚀 Kubernetes Secure - RBAC

```bash
#
# RBAC defines permissions through roles and bindings based on users, groups, and service accounts,
# specifying which actions (verbs) can be performed on which resources.
#

# Define which verbs can be performed on which resources within an API group.
# A collection of rules applied within a single namespace.
• Roles

# Similar to Roles, but with cluster-wide scope.
• ClusterRoles

# The entities (users, groups, or service accounts) that can be bound to Roles or ClusterRoles.
• Subjects

# Define how subjects are connected to specific Roles or ClusterRoles.
• RoleBindings / ClusterRoleBindings

# This is where Kubernetes starts to "know" this identity.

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

# It's just a rule saying:
# if an authenticated request arrives whose identity is estagiario (the intern), apply these permissions.
#
# Kubernetes does not necessarily have a user registry.
# It trusts the authority that issued the certificate and maintains only the access rules.

Certificate
    ↓
Authentication
    ↓
User/Groups
    ↓
Authorization (RBAC)
    ↓
Allow / Deny

# Example:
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

# Production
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

# 🚀 Kubernetes Secure - Admission Controllers

```bash
#
# Admission controllers are the final gatekeepers in the Kubernetes API request process.
# Admission controllers are software components within the API server that can validate or modify requests.

• NamespaceLifecycle
# Prevents object creation in non-existent namespaces and ensures cleanup when namespaces are deleted.

• LimitRanger
# Enforces resource limits (e.g., CPU, memory) on pods to prevent overuse.

• ResourceQuota
# Ensures objects adhere to namespace resource quotas, preventing excessive resource consumption.

• PodSecurity
# Enforces Pod Security Standards (e.g., preventing privileged containers).

# Admission controllers can also mutate requests dynamically.
# Mutating admission controllers intercept API requests before they are persisted
# and can modify the content of objects, such as adding default values,
# injecting sidecar containers, or updating resource specifications.


# What is the role of an admission controller in Kubernetes?
A: To validate or modify requests after authentication and authorization, but before they are persisted.
```


[Menu](#-menu)

# 🚀 Kubernetes Secure - Security Contexts

```bash
#
# Kubernetes allows you to apply security contexts to Pods and containers,
# which define specific constraints on the processes inside a container,
# limiting what processes can do to enhance cluster security.
# These constraints help enforce the principle of least privilege and protect
# the cluster from potentially unsafe workloads.

• User and group IDs (UID/GID)
# Specify which Linux user the process should run as.

• Filesystem group (fsGroup)
# Control access to mounted volumes.


# Fine-tune kernel-level privileges available to processes.
# Note: Linux capabilities can only be set at the container level, not at the Pod level.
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


# In the example below, runAsNonRoot: true ensures the container runs as a non-root user
# (removing full root privileges), and capabilities.add adds specific Linux capabilities
# (e.g., NET_ADMIN, SYS_TIME) to grant granular root privileges to the container.
#
# Modern Linux splits root privileges into capabilities:

NET_ADMIN
SYS_TIME
NET_RAW
CHOWN
DAC_OVERRIDE
SETUID
SETGID
...

# NET_ADMIN, for example, allows network administration operations.
# The process is not root, but it gets certain privileges normally reserved for root.
#
# e.g.:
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

# 🚀 Kubernetes Secure - Network Policies

```bash
#
# By default, Kubernetes uses a very permissive networking model:
# all Pods can communicate with each other, and all ingress (incoming) and egress (outgoing) traffic is allowed.
# While this simplifies application connectivity, it does not provide any isolation between workloads.

• Namespace scope
# Policies apply only within the namespace where they are created, allowing you to isolate traffic at the namespace level.
# Cross-namespace traffic can be controlled using a namespaceSelector.

• Pod selectors
# Use labels to target specific Pods within a namespace.
# Once a NetworkPolicy selects a Pod, that Pod becomes restricted by default, creating a "default-deny"
# behavior where only explicitly allowed traffic is permitted.

• Ingress/Egress rules
# Define what traffic is allowed into (ingress) or out of (egress) Pods, based on selectors, IP blocks, ports, and protocols.


# The following example demonstrates how a NetworkPolicy can be used to restrict traffic for Pods in the default namespace.
# This policy applies only to Pods with the label role: db.
# It defines both Ingress (incoming traffic) and Egress (outgoing traffic) rules.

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


• Ingress Rules
# Allow traffic from the 172.17.0.0/16 IP range, except for the smaller subnet 172.17.1.0/24.
# In the example above, ipBlock, namespaceSelector and podSelector are separate items in the from list, so they are ORed:
# traffic is allowed from that IP range, OR from any Pod in a namespace labeled project: myproject, OR from Pods labeled role: frontend in the same namespace.
# (If namespaceSelector and podSelector were in the same item, they would be ANDed.)
# In all of these cases, the traffic must be TCP traffic on port 6379.

• Egress Rules
# Allow outbound TCP traffic on port 5978 to IP addresses in the 10.0.0.0/24 range.


• Allow-Based Logic
# Network policies are allow-based, not deny-based. You specify what is permitted; everything else is rejected.
# Default Deny Behavior: Once a Pod is selected by a NetworkPolicy, it becomes "isolated."
# Any traffic not explicitly allowed by a rule is denied by default.

•  Best Practice
# Create a dedicated "default deny" policy for your namespace first, then add separate "allow" policies for required traffic.
# This approach improves clarity and aligns with production-grade security practices.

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

# Using matchExpressions, you can define conditions with operators like In, NotIn, Exists, or DoesNotExist
# to select Pods based on label keys and values.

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

# This policy ensures only specific Pods (e.g., frontends) can communicate with production or staging Pods,
# leveraging the flexibility of matchExpressions.
#
# As the NetworkPolicy API continues to evolve, support for more complex selectors and traffic rules may expand.
#
#
# Note:
# A default deny policy blocks all ingress (incoming) traffic to Pods not targeted by other Network Policies,
# leaving egress (outgoing) traffic unaffected.
# This is achieved using an empty podSelector ({}) to match all Pods in a namespace.

apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: default
spec:
  podSelector: {}
  policyTypes:
  - Ingress

• The empty podSelector: {} means the policy applies to all Pods in the namespace.

• The Ingress policy type blocks all inbound connections by default.

• Outbound (egress) traffic is not affected by this policy, unless you also add Egress rules.

What happens when you create a NetworkPolicy with an empty podSelector: {} and policyTypes: [Ingress]?

A: All Pods in the namespace are denied ingress traffic by default

#===================================================================

# To reproduce this lab, you need a CNI that supports NetworkPolicies. In the scenarios below, kind was set up with Cilium.
#
# Start kind with Cilium support

k apply -f apps
deployment.apps/backend created
deployment.apps/database created
deployment.apps/frontend created

k get pods -o wide
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
backend-76f4f86497-p76q2    1/1     Running   0          17m   10.244.2.148   prgs-worker    <none>           <none>
database-57f5bfb9c5-tfb6b   1/1     Running   0          17m   10.244.2.181   prgs-worker    <none>           <none>
frontend-64f4b788f9-hw8hb   1/1     Running   0          17m   10.244.1.49    prgs-worker2   <none>           <none>

# Frontend:
# - Receives traffic from outside, but can only talk to the Backend.
# - Cannot talk to the Database.

# Backend:
# - Receives requests from the Frontend
# - Can make requests to the Database.

# Database:
# - Only receives requests from the Backend.


#******************* Frontend cannot reach Database **********************
#
# 1) Connect to the Database and listen on port (5432)

k exec -it database-57f5bfb9c5-tfb6b  -- sh
nc -lvp 5432
listening on [::]:5432 ...
connect to [::ffff:10.244.2.181]:5432 from [::ffff:10.244.1.49]:42587 ([::ffff:10.244.1.49]:42587)

# 2) Connect to the Frontend and try to reach port (5432)
k exec -it frontend-64f4b788f9-hw8hb  -- sh
nc -v 10.244.2.181 5432
10.244.2.181 (10.244.2.181:5432) open

# This policy allows external connections, but not connections inside the cluster.
# It blocks too much: since DNS (CoreDNS) is in the Pod range (10.244.0.0/16), names cannot be resolved.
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

# 🚀 Kubernetes Secure - High Availability

```bash
#
# My setup
# Role	 | Private IP Address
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

# On the VMs, add an entry to `/etc/hosts` so that they can reach HAProxy.
# HAProxy IP
#
# k8s-hosts
10.10.72.153 k8scp

# Check
http://10.10.72.153:9999/stats


# **********************************************************
# Run on the control plane ( cp )
# **********************************************************
sudo kubeadm token create --print-join-command
sudo kubeadm join k8scp:6443 --token ayjfky.tcc4fquyqvyu820y --discovery-token-ca-cert-hash sha256:145ec0a13df32f013089b455a14bd1f2355d4871cebacc497bfbf9505e2f351f

# Upload the control plane certificates and get a certificate key, to join as a control plane node instead of a worker node.
# Ignore the remote version mismatch message.
sudo kubeadm init phase upload-certs --upload-certs
I1013 12:55:14.497959    3673 version.go:260] remote version is much newer: v1.37.1; falling back to: stable-1.35
[upload-certs] Storing the certificates in Secret "kubeadm-certs" in the "kube-system" Namespace
[upload-certs] Using certificate key:
f56bd57296bc5d31d01dff70b9ce02db2a0ab969021046ec43d68cbafdfcc178

# **********************************************************
# Run on secondcp
# **********************************************************
#
# Note: add an entry to `/etc/hosts` so that the node can reach HAProxy.
# HAProxy IP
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
# Run on thirdcp
# **********************************************************
#
# Note: add an entry to `/etc/hosts` so that the node can reach HAProxy.
# HAProxy IP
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

# 🚀 Create Object - RBAC / CRB / RB

```bash

# RBAC ( Role Based Access Control )
#
# Role => a set of permissions that gives you access to something.

           AUTH            |        Authorization
-------------------------------------------------------------
                            ------ ( CRB ) ClusterRoleBinding => View
( kubeconfig user )---------|
                            ------ (  RB ) RoleBinding        => Monitoring ( ro )

# Auth (the process that verifies who you are)
#
# Example: a user interacts with the cluster via kubectl, but the same commands and calls
# can be made by a running Pod, and if that Pod has privileges (through a service account),
# it can make changes to the cluster.

# All calls made by a user (kubectl), inside or outside the cluster, go through the API server.
#
# Since every call goes through the API server and is authenticated, we can
# map which permissions are granted.

# (CRB) ClusterRoleBinding
# Gives access to resources cluster-wide, not per namespace.
# Example:
# If I give a user permission to read the services, the user will be able to read all services from all namespaces.

# (RB) RoleBinding
# Provides access to resources at the namespace level
# The binding is what links the role to a subject.
# The role is what defines the permissions.

# e.g.: the cluster already has a built-in ClusterRole (view) that provides read access.
# If I need to monitor the cluster, I can create an (RB) called (monitoring-ro) that gives access to all resources in the monitoring namespace.

```

[Menu](#-menu)

# 🚀 Create Object - RBAC / Create User

```bash

https://kubernetes.io/docs/reference/access-authn-authz/authentication/

https://kubernetes.io/docs/reference/access-authn-authz/certificate-signing-requests/#kubernetes-signers

# Kubernetes trusts client certificates signed by its own CA, in the common X.509 format.
# We can create a (CSR - Certificate Signing Request), and the Kubernetes CA signs it.
# You don't create a user object in Kubernetes (there is no kind: User object).
# Kubernetes reads the username from the certificate (CN).


#********************** Creating a Certificate for the User ***********************
#

openssl req -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout estagiario.key \
  -out estagiario.csr \
  -subj '/CN=estagiario/O=prgs/O=corp' \
  -addext 'subjectAltName = DNS:estagiario.prgs.corp'

# The CSR ( BEGIN CERTIFICATE REQUEST )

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


# To authenticate, I need the key and the certificate signed by Kubernetes. The CSR file is the request to sign the certificate.
#
# Create a certificate to authenticate with kubeconfig
#
# How do we sign it?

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

# How to check all open CSRs?
# It stays Pending until an admin approves it

k get csr
NAME             AGE   SIGNERNAME                                    REQUESTOR                        REQUESTEDDURATION   CONDITION
csr-p76zx        94m   kubernetes.io/kube-apiserver-client-kubelet   system:node:prgs-control-plane   <none>              Approved,Issued
estagiario-csr   8s    kubernetes.io/kube-apiserver-client           kubernetes-admin                 <none>              Pending

# This is where the certificate gets signed.
# Sign the certificate
k certificate approve estagiario-csr
certificatesigningrequest.certificates.k8s.io/estagiario-csr approved

k get csr
NAME             AGE   SIGNERNAME                                    REQUESTOR                        REQUESTEDDURATION   CONDITION
csr-p76zx        94m   kubernetes.io/kube-apiserver-client-kubelet   system:node:prgs-control-plane   <none>              Approved,Issued
estagiario-csr   49s   kubernetes.io/kube-apiserver-client           kubernetes-admin                 <none>              Approved,Issued


# Extract the certificate
k get csr estagiario-csr -o yaml

# How to check that the certificate was signed by Kubernetes?
# Issuer CN = kubernetes
# Subject CN = estagiario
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

# Extract the certificate signed by Kubernetes.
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

# 🚀 Create Object - RBAC / Create Context

```bash

#************ Configuring the New Credential (estagiario) *************************
#
# Check the current Context
k config current-context
kind-prgs

# Back up the config
cp ~/.kube/config{,.bkp}

# The ~/.kube/config file stores:
#
👉 clusters
👉 users (credentials/certificates)
👉 contexts

# A context is the combination of:
#
👉 cluster
👉 user
👉 default namespace

# This is where you create a new user in kubeconfig
# This user ( estagiario ) will use its certificates to authenticate.
# Set the ( estagiario ) credentials in kubeconfig
k config set-credentials estagiario --client-certificate=$(pwd)/estagiario.crt --client-key=$(pwd)/estagiario.key
User "estagiario" set.

# What happens internally?
# An entry for the estagiario (intern) user is added to the kubeconfig file.

users:
- name: estagiario
  user:
    client-certificate: /path/estagiario.crt
    client-key: /path/estagiario.key

# Create a context called ( estagiario )
k config set-context estagiario --cluster kind-prgs --namespace default --user estagiario

# What does this generate?
contexts:
- context:
    cluster: kind-prgs
    namespace: default
    user: estagiario
  name: estagiario

# Switch to the context
k config use-context estagiario
Switched to context "estagiario".

# Can I read existing nodes?
k get nodes
Error from server (Forbidden): nodes is forbidden: User "estagiario" cannot list resource "nodes" in API group "" at the cluster scope

# This means:
✅ authentication worked
❌ authorization failed

# Check the context
kubectl config current-context
estagiario

# How to check all existing contexts and which one is in use?
kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         estagiario                    kind-prgs    estagiario         default
          kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# Who am I after Kubernetes authenticates me?
k auth whoami

# Note:
# The files in .kube/config are referenced by path ( /path/certificate )
# If you want to embed the certificate and key in base64 format in .kube/config, follow the steps below:
#
cp ~/.kube/config{,.kind}

export base64_cert=$(base64 -w 0 <<< $(cat estagiario.crt))
export base64_key=$(base64 -w 0 <<< $(cat estagiario.key))

kubectl config set-credentials estagiario --client-certificate=/tmp/estagiario.crt --client-key=/tmp/estagiario.key

sed -i "s/client-certificate: \/tmp\/estagiario.crt/client-certificate-data: ${base64_cert}/" ~/.kube/config
sed -i "s/client-key: \/tmp\/estagiario.key/client-key-data: ${base64_key}/" ~/.kube/config
```

[Menu](#-menu)

# 🚀 Create Object - RBAC / Configuring Authorization

```bash

#************* Configuring Authorization for estagiario ****************************
#
https://kubernetes.io/docs/reference/access-authn-authz/rbac/
https://kubernetes.io/docs/reference/access-authn-authz/rbac/#user-facing-roles
https://kubernetes.io/docs/reference/access-authn-authz/rbac/#clusterrole-example

# Which resources exist?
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

# Every namespaced resource listed here can be used in a Role.
k api-resources | grep true

# List all namespaced resources
k api-resources --namespaced

# Switch back to the privileged context
k config use-context kind-prgs
Switched to context "kind-prgs".

# What cluster roles exist?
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

# If I give permission at the cluster level, I give permission in all namespaces.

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

# Switch back to the estagiario context
k config use-context estagiario
Switched to context "estagiario".

# Test...
# Still getting errors?
k get pods -A
Error from server (Forbidden): pods is forbidden: User "estagiario" cannot list resource "pods" in API group "" at the cluster scope


# Why does it keep failing?
👉 We only created the ClusterRole; now we need the binding to grant the ( list ) action on Nodes (and Pods were never granted).


# Switch back to the privileged context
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

# Switch back to the estagiario (intern) context
k config use-context estagiario
Switched to context "estagiario".

k config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         estagiario                    kind-prgs    estagiario         default
          kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# List the nodes
k get nodes
NAME                 STATUS   ROLES           AGE   VERSION
prgs-control-plane   Ready    control-plane   46m   v1.34.0

# Can I list the Pods?
# I can list Nodes, but I don't have permission for Pods.
k get pods -A
Error from server (Forbidden): pods is forbidden: User "estagiario" cannot list resource "pods" in API group "" at the cluster scope

# Switch back to the privileged context
k config use-context kind-prgs
Switched to context "kind-prgs".

k config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
          estagiario                    kind-prgs    estagiario         default
*         kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# There is a built-in ClusterRole called "view", which gives read permission to most objects in the cluster
# It does not give access to Secrets (check the documentation)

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

# You cannot change the roleRef of an existing ClusterRoleBinding.
The ClusterRoleBinding "estagiario-ro" is invalid: roleRef: Invalid value: {"APIGroup":"rbac.authorization.k8s.io","Kind":"ClusterRole","Name":"view"}: cannot change roleRef

# Delete the ClusterRoleBinding
k get clusterrolebindings estagiario-ro
k delete clusterrolebindings estagiario-ro

✅ Reapply the manifest

# Switch to the estagiario context
k config use-context estagiario
Switched to context "estagiario".

kubectl config get-contexts
CURRENT   NAME                          CLUSTER      AUTHINFO           NAMESPACE
*         estagiario                    kind-prgs    estagiario         default
          kind-prgs                     kind-prgs    kind-prgs
          kubernetes-admin@kubernetes   kubernetes   kubernetes-admin

# Test again
✅ This ClusterRole ( view ) cannot see the nodes.
✅ This RBAC configuration does not allow us to list nodes

k get nodes
Error from server (Forbidden): nodes is forbidden: User "estagiario" cannot list resource "nodes" in API group "" at the cluster scope

# I can list all Pods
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


# If you try to delete...
# No permission.
k delete pod -n nginx-gateway ngf-nginx-gateway-fabric-76fc67668f-b8g7w
Error from server (Forbidden): pods "ngf-nginx-gateway-fabric-76fc67668f-b8g7w" is forbidden: User "estagiario" cannot delete resource "pods" in API group "" in the namespace "nginx-gateway
```

[Menu](#-menu)

# 🚀 Create Object - RBAC / Role ServiceAccount + RoleBindings

```bash

# RBAC is the standard mechanism for defining and enforcing permissions within a cluster, ensuring that users and processes can perform only the actions they are explicitly authorized to do.
#
# The rbac.authorization.k8s.io/v1 API group includes four stable resources:

• Role
# Defines a set of permissions (such as read or write access) that apply to resources within a specific namespace.

• ClusterRole
# Similar to a Role, but permissions apply cluster-wide, not limited to a single namespace.

• RoleBinding
# Grants the permissions defined in a Role to a user, group, or ServiceAccount within a specific namespace.

• ClusterRoleBinding
# Grants the permissions defined in a ClusterRole to a user, group, or ServiceAccount across the entire cluster.

# Implement Roles and a ServiceAccount
# A scenario where no user is used to authenticate: RBAC applies to Pods running in the cluster.
#
# Create a service account
#

# It is a namespaced resource
k api-resources | grep sa
serviceaccounts                     sa                                v1                                true         ServiceAccount

k create sa kubectl-sa --dry-run=client -o yaml
k create sa kubectl-sa

# Check
k get sa
NAME      SECRETS   AGE
default      0         8m18s
kubectl-sa   0         14s

# Create a Pod with the ServiceAccount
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

# Connect to the Pod and run kubectl commands
k exec -it kubectl -- bash

I have no name! [ / ]$ kubectl get pods
Error from server (Forbidden): pods is forbidden: User "system:serviceaccount:default:kubectl-sa" cannot list resource "pods" in API group "" in the namespace "default"

I have no name! [ / ]$ kubectl get nodes
Error from server (Forbidden): nodes is forbidden: User "system:serviceaccount:default:kubectl-sa" cannot list resource "nodes" in API group "" at the cluster scope

I have no name! [ / ]$ ls /var/run/secrets/kubernetes.io/serviceaccount/token
I have no name! [ / ]$ cat /var/run/secrets/kubernetes.io/serviceaccount/token
ZMOIdLaU3Gm0VcXZdInXJHvP9xGx4JhKWSbWerbFBwt1Um_G8OsEsNBtBeMa28lrWxx7nDo8c98IzHAgug6xeQwI.....

#********************************** Create The Role *********************************
# How does the Pod authenticate? With the ServiceAccount token mounted above.
#
# Now I need to create a Role (access to a single namespace only)
# Note: to restrict access to one namespace, the Role must be created in that namespace.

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

# If you want to grant permissions on Pods in a given namespace (e.g. kube-system), create a Role and
# a RoleBinding in that namespace.

# Check the existing Roles.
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


# Create the Role in the namespace ( kube-system )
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

#**************************** Create the RoleBinding *********************************
#
# Note:
# Each subject must include the namespace it lives in.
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

#******************************** Test the Access ************************************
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

#********************************* What about Jobs? *************************************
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

#********************************* Using the Command Line ********************************
#

k create sa headlamp-admin

k create clusterrolebinding headlamp-admin \
--serviceaccount=default:headlamp-admin --clusterrole=cluster-admin

k create token headlamp-admin

```

[Menu](#-menu)

# 🚀 Create Object - Affinity / Node-Selector Labels

```bash
#
# nodeSelector is a rule that constrains which Kubernetes worker nodes a Pod can be scheduled on.
#
# When a workload (such as Pod, Deployment, DaemonSet or StatefulSet) is created, the request is sent to the kube-apiserver, which stores the object in etcd.
#
# Next, the kube-scheduler finds a Pod without an assigned node (Pending) and evaluates which node it can run on.
#
# During this analysis, the scheduler considers several criteria defined in YAML and in the cluster, such as:

👉 nodeSelector
👉 nodeAffinity
👉 taints and tolerations
👉 resources available on the node (CPU, Memory)
👉 scheduling policies

# After choosing the most suitable node, the scheduler binds the Pod to that node.
#
# (The ReplicaSet, or another controller such as StatefulSet/DaemonSet, is what creates the Pods in the first place.)
# The kubelet on the selected node then starts the containers.
#

k get pods -n kube-system kube-scheduler-master01
NAME                      READY   STATUS    RESTARTS      AGE
kube-scheduler-master01   1/1     Running   0            3h23m

# List all labels defined on nodes.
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

# The status will be Pending, because no node has this label.
#
# Add the label
#
kubectl label node worker01 prgs/postgres=true

# List all Pods after adding the label.
k get pods
NAME                          READY   STATUS              RESTARTS      AGE
nginx-0                       1/1     Running             1 (25m ago)   3h11m
nginx-1                       1/1     Running             1 (25m ago)   3h5m
nginx-paulo-78455bbb4-82vkz   1/1     Running             1 (25m ago)   3h14m
postgres-64f4bd66b8-tgnwj     0/1     ContainerCreating   0             8m54s
```

[Menu](#-menu)

# 🚀 Create Object - Affinity / Node-Affinity

```bash

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/

# Node affinity => more flexible!!!
#
# Node affinity rules focus on the labels assigned to nodes.
# This approach gives you direct control over where Pods are scheduled,
# based on the characteristics or roles of the nodes themselves.
#
# Used when I want Pods to run (or prefer to run) on certain workers.
#
# Unlike Pod affinity, it does not require the scheduler to check other Pods in the cluster,
# which makes it more efficient and less likely to cause performance issues, even in very large clusters.
#

• In: The label’s value must be in a specified list (e.g., region is us-east).

• NotIn: The label’s value must not be in a specified list.

• Exists: The label key must exist on the node.

• DoesNotExist: The label key must not exist on the node.

# Like Pod affinity, node affinity rules can be required or preferred, depending on how strictly you want to enforce them:

• Required rules: requiredDuringSchedulingIgnoredDuringExecution

# The Pod will only be scheduled on a node that meets the rule.
# If no nodes match, the Pod remains Pending.
# Once scheduled, the Pod continues running even if the node’s labels change later (e.g., if a required label is removed).

• Required rules: requiredDuringSchedulingRequiredDuringExecution (planned, not implemented yet)
# This would enforce the rule during scheduling and evict the Pod if the node’s labels
# no longer satisfy the condition after scheduling.

• Preferred rules: preferredDuringSchedulingIgnoredDuringExecution
# The scheduler prioritizes nodes that meet the rule but will schedule the Pod on another node
# if no match is found. This is a "soft" rule, providing flexibility when ideal nodes are unavailable.

#*********** Affinity - Behavior Similar to nodeSelector **********************
#
# NOTES:
#
# The weight value (ranging from 1–100) determines how strongly the scheduler should favor matching
# nodes compared to other preferences that may be defined.
# In this example, the weight is set to 1, so the preference is relatively weak.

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

# NOTE: same behavior as nodeSelector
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

#****************** Affinity - Try Scheduling on the Correct Node ***********************
#
# It tries to schedule the Pod on a node that has the label "prgs/postgres"; if none matches, it schedules it on any other node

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
# Since this is a list, the weight defines which preference counts more when choosing a node.
#
# In nodeAffinity, the weight is used to rank the scheduler's preferences
# preferred → preference, not obligation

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

# 🚀 Create Object - Affinity / Pod-Affinity

```bash

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#an-example-of-a-pod-that-uses-pod-affinity

#
# Pod affinity is a rule used to control how close Pods run to each other.
#
# Encourages Pods to be scheduled near other Pods with specific labels (e.g., to reduce latency between services).
#
# It is widely used for:
# - load distribution
# Check the docs, because the syntax is tricky, and double-check the labels, because they are the key to making it work.
#
# Let's deploy postgres to the postgres worker; I want the frontend Pod on the same worker.

# Add the node label used by the database
#
kubectl label node worker01 prgs/postgres=true

# Create the Deployment
# Its Pod label (app=database) will be used by the frontend's podAffinity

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

# List the labels of this Pod
pod=$(k get pods -o=jsonpath='{range .items..metadata}{.name}{"\n"}{end}' | grep '^postgres-')

k get pod $pod --show-labels
NAME                        READY   STATUS    RESTARTS   AGE   LABELS
postgres-684cb45d6-hbwth   1/1     Running   0          6s    app=database,pod-template-hash=684cb45d6

# I want the application to run close to the database, on the same worker.
#
# Check which node runs the Pod labeled app=database
k get pods -l app=database -o wide

# Deployment with podAffinity:
# schedule on a node (topologyKey: kubernetes.io/hostname) that already runs a Pod labeled app=database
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

# 🚀 Create Object - Affinity / PodAntiAffinity

```bash
#****************** Affinity - Frontend Running on Another Node  ***********************
#
# Prevents Pods from being scheduled on the same node as other Pods with
# specific labels (e.g., to spread replicas for high availability).
#
# Since I don't have another worker, I will remove the taint that prevents
# Pods from being scheduled on the control plane node.

kubectl taint nodes master01 node-role.kubernetes.io/control-plane:NoSchedule-

#
# What does this mean...
# the Pod must NOT run in the same topology domain (topologyKey: prgs/postgres) as a Pod labeled app=database
# The topologyKey is NOT an arbitrary value.
# It needs to reference an existing label on the nodes, and all nodes involved need to have this label.
#
# topologyKey uses only the node label KEY.
#
# It looks for:
# Pods with app=database
#
# and then uses the topologyKey to find out which “domain/topology” that Pod is in.

# It is widely used for:
# - high availability
# - avoiding a single point of failure

# The kube-scheduler examines the labels of Pods already running on nodes and uses affinity rules
# to decide where to place new Pods. The rules use operators to match Pod labels:

• In: The label’s value must be in a specified list (e.g., app: frontend).

• NotIn: The label’s value must not be in a specified list.

• Exists: The label key must exist on the Pod.

• DoesNotExist: The label key must not exist on the Pod.

requiredDuringSchedulingIgnoredDuringExecution
# Using requiredDuringSchedulingIgnoredDuringExecution, the scheduler will only place the Pod on a node if the condition is met.
# If the condition later becomes false, the Pod continues running. This is considered a strict requirement.

preferredDuringSchedulingIgnoredDuringExecution
# Using preferredDuringSchedulingIgnoredDuringExecution, the scheduler will try to place the Pod on a node
# that matches the condition, but if no suitable nodes exist, it will still schedule the Pod elsewhere.
# This expresses a preference rather than a requirement.
# If the label is later removed from the matching Pod, the new Pod will continue to run;
# the rule only applies during scheduling.

podAffinity
# Using podAffinity, you can guide the scheduler to place Pods close together (for example, all web app Pods near their caching layer).

podAntiAffinity
# Using podAntiAffinity, you can enforce separation.
# Pod anti-affinity rules help spread Pods across nodes by avoiding placement
# where certain other Pods are already running. This is especially useful for improving fault tolerance;
# for example, ensuring that multiple replicas of the same application do not all end up on the same node,
# to reduce the risk of simultaneous failure.


# Ex:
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

# 🚀 Create Object - Affinity / Tolerations

```bash
| Type             | Behavior                                         |
| ---------------- | ------------------------------------------------ |
| NoSchedule       | New Pods are not scheduled                       |
| PreferNoSchedule | Avoided, but Pods can still be scheduled         |
| NoExecute        | Also evicts running Pods that don't tolerate it  |

# Ensure that workloads are NOT scheduled on control-plane nodes:
# no Pod will be scheduled on the control plane
# unless it has a matching toleration.

k taint nodes master01 node-role.kubernetes.io/control-plane=:NoSchedule
k describe node master01 | grep Taint

# What is a toleration?
# Declared in the manifest, it allows the Pod to be scheduled on, e.g., the control plane
# even though the node has a taint

tolerations:
- key: "node-role.kubernetes.io/control-plane"
  operator: "Exists"
  effect: "NoSchedule"


# What if my taint is "NoExecute" ?
# The NoExecute effect does two things:
# Prevents new Pods from being scheduled
# Evicts Pods that are already running and do not tolerate the taint

👉 A Pod that tolerates it (without tolerationSeconds):

# Can be scheduled
# Will not be removed
# Runs indefinitely

| Taint      | With toleration   | Without toleration      | With tolerationSeconds   |
| ---------- | ----------------- | ----------------------- | ------------------------ |
| NoSchedule | Can be scheduled  | Not scheduled           | N/A (NoExecute only)     |
| NoExecute  | Scheduled + stays | Not scheduled + evicted | Stays, evicted after N s |

# Define in the manifest where the workloads can run.
# Since workers have a worker label, the Pods will only be scheduled on workers.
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


# Restore the default taint, so Pods cannot be scheduled on the control plane
kubectl taint nodes master01 node-role.kubernetes.io/control-plane:NoSchedule

# In practice, to ensure the frontend does not run alongside the database Pods, I can enforce anti-affinity.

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

# List all Pods
k get pod -o wide
NAME                       READY   STATUS    RESTARTS   AGE   IP             NODE       NOMINATED NODE   READINESS GATES
backend-58fd97f655-bqfgd   1/1     Running   0          19m   10.244.1.163   worker01   <none>           <none>
frontend-d646846c6-9jczm   1/1     Running   0          8s    10.244.0.51    master01   <none>           <none>
postgres-684cb45d6-hbwth   1/1     Running   0          20m   10.244.1.162   worker01   <none>           <none>

# Tolerations are defined in the tolerations field of a Pod’s spec, for example:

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

# The Pod can tolerate the taint server=ap-east:NoExecute.

# Because tolerationSeconds is set to 3600, the Pod will remain running for one hour after the node is tainted.
# Once that time expires, the Pod will be evicted if the taint is still present.

# If the node has other taints, the Pod needs additional tolerations to match those taints to be scheduled.

# Example:

k get nodes
NAME                 STATUS   ROLES           AGE   VERSION
prgs-control-plane   Ready    control-plane   10m   v1.34.0
prgs-worker          Ready    worker-apps     10m   v1.34.0

# Remove the taint
k taint nodes prgs-control-plane node-role.kubernetes.io/control-plane:NoSchedule-
k describe node prgs-control-plane | grep Taint

# Add the taint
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

# Check
k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP            NODE
taint-deployment-5f47cf5b7c-2m6h9   1/1     Running   0          41s   10.244.1.9    prgs-worker
taint-deployment-5f47cf5b7c-46bqc   1/1     Running   0          41s   10.244.1.11   prgs-worker
taint-deployment-5f47cf5b7c-55vwk   1/1     Running   0          41s   10.244.1.12   prgs-worker
taint-deployment-5f47cf5b7c-p4878   1/1     Running   0          41s   10.244.1.10   prgs-worker

k delete deployment taint-deployment

# Apply a taint on the worker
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

# Check
k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP            NODE
taint-deployment-5f47cf5b7c-mwpwg   1/1     Running   0          7s    10.244.1.20   prgs-worker
taint-deployment-5f47cf5b7c-sq26h   1/1     Running   0          7s    10.244.1.19   prgs-worker
taint-deployment-5f47cf5b7c-sxkv2   1/1     Running   0          7s    10.244.1.17   prgs-worker
taint-deployment-5f47cf5b7c-t7wvk   1/1     Running   0          7s    10.244.1.18   prgs-worker

k taint nodes prgs-worker bubba=value:PreferNoSchedule-
k delete deployment taint-deployment

#********************************** NoSchedule *******************************

# Remove the control plane taint
k taint nodes prgs-control-plane node-role.kubernetes.io/control-plane:NoSchedule-

# Apply a taint on the worker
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


# The Pods are scheduled on the control plane (no taint there now; the worker has NoSchedule).
#
# Check
k get po -o wide
NAME                                READY   STATUS    RESTARTS   AGE   IP       NODE
taint-deployment-5f47cf5b7c-hhzbg   1/1     Running   0          55s   10.244.0.7   prgs-control-plane
taint-deployment-5f47cf5b7c-rw7gd   1/1     Running   0          55s   10.244.0.5   prgs-control-plane
taint-deployment-5f47cf5b7c-s5678   1/1     Running   0          55s   10.244.0.6   prgs-control-plane
taint-deployment-5f47cf5b7c-smn7n   1/1     Running   0          55s   10.244.0.8   prgs-control-plane

k taint nodes prgs-worker bubba=value:NoSchedule-
k delete deployment taint-deployment

#************************* NoExecute with toleration *************************

# Taint the control plane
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

# The control plane does not accept new Pods (NoSchedule).
#
# The worker only accepts Pods that have a matching toleration in the manifest.
#
# Check
k get po
NAME                                READY   STATUS    RESTARTS   AGE
taint-deployment-5f47cf5b7c-gkls8   0/1     Pending   0          30s
taint-deployment-5f47cf5b7c-m4sgj   0/1     Pending   0          30s
taint-deployment-5f47cf5b7c-mpd96   0/1     Pending   0          30s
taint-deployment-5f47cf5b7c-vm42h   0/1     Pending   0          30s

# Re-apply the Deployment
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


# Questions


# Which of the following best describes the filtering stage in the scheduling process?
A: Eliminating nodes that cannot meet the Pod’s requirements


# Which effect of a taint ensures that existing Pods are evicted from a node if they do not tolerate the taint?
A: NoExecute


# A Pod specification includes the following field:
# nodeSelector:
#   disktype: ssd
#
# What does this configuration do?
A: Schedules the Pod only on nodes labeled disktype=ssd

# Which operator in affinity rules matches Pods or nodes with a key regardless of value?
A: Exists

# You are running a database with multiple replicas. To improve reliability,
# you want Kubernetes to place these replicas on different nodes whenever possible. Which scheduling feature should you use?
A: Pod Anti-Affinity

# You want to prioritize placing a web application Pod on nodes with fast network interfaces,
# but allow it to run on other nodes if none are available. Which configuration should you use?
A: Node affinity with preferredDuringSchedulingIgnoredDuringExecution

# You deploy a Pod with the following toleration:
#
# tolerations:
#   - key: "maintenance"
#     operator: "Equal"
#     value: "true"
#     effect: "NoExecute"
#     tolerationSeconds: 600
#
# What happens if the node is tainted with maintenance=true:NoExecute?
A: The Pod will remain for 600 seconds, then be evicted

```

[Menu](#-menu)

# 🚀 Create Object - Affinity / Pod Topology Spread Constraints

```bash

# Defines rules for how the scheduler spreads workloads across different nodes (or zones).

https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/

https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/#example-multiple-topologyspreadconstraints

# Suppose we have a Deployment with 3 replicas and I want them spread across 3 nodes
#
# The same idea applies to availability zones, to guarantee replicas running in multiple AZs.
#
us-east-1a
us-east-1b
us-east-1c

spec:
  topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: zone
    whenUnsatisfiable: DoNotSchedule

# maxSkew => the maximum allowed difference in the number of matching Pods between topology domains.
# Suppose we have 2 workers and my Deployment schedules 5 REPLICAS.
# In my lab, this resulted in 1 Pod running per worker, so 3 Pods were NOT scheduled
# (the tainted control plane still counts as a domain with 0 Pods).
#
# Another scenario =>
# With "maxSkew" set to 2, I get 2 Pods per worker and 1 Pod stays Pending.
#
# The higher this number, the less strict the spreading is
#
# topologyKey: kubernetes.io/hostname ( this label is unique per node )
# In the cloud, it is useful to spread by availability zone

# Imagine a Deployment with 10 replicas: on a rollout, Kubernetes creates a new ReplicaSet
# and gradually terminates old Pods and creates new ones.
#
# The problem is that Pods from both the old and new ReplicaSets have the same label (app=nginx).
# During a rolling update, the scheduler can consider pods of different revisions
# as belonging to the same group when calculating the skew of topologySpreadConstraints,
# since they both share the same labels.
#
# Without this configuration, old and new Pods can influence each other's
# distribution, causing unexpected balancing during the rollout.

matchLabelKeys:
  - pod-template-hash

# When using matchLabelKeys with pod-template-hash, the scheduler starts to consider
# only pods that have the same pod-template-hash value (i.e. from the same Deployment revision)
# when calculating skew.
# Thus, the Pods of the new version do not interfere with the balancing
# of the old version's Pods, and vice versa.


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

# I only have 2 worker nodes
kgn
NAME                 STATUS   ROLES             AGE    VERSION
prgs-control-plane   Ready    control-plane     139m   v1.32.0
prgs-worker          Ready    worker-apps       139m   v1.32.0
prgs-worker2         Ready    worker-postgres   139m   v1.32.0


# Only 2 Pods were scheduled
k get pod
NAME                        READY   STATUS    RESTARTS   AGE
frontend-77876bddc7-hcz94   0/1     Pending   0          4m41s
frontend-77876bddc7-jsmr9   0/1     Pending   0          4m41s
frontend-77876bddc7-qct74   0/1     Pending   0          4m41s
frontend-77876bddc7-s7x78   1/1     Running   0          4m41s
frontend-77876bddc7-x6f4c   1/1     Running   0          4m41s

# Another example
# 3 Pods per node, so 6 Pods are scheduled and 4 stay Pending because there are not enough workers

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

# With describe, you can see that it considered the control plane, but because of its taint (and no matching toleration)
# no Pods can be scheduled on the control plane.
#
k describe pod frontend-c86867df9-fnjdr
  Warning  FailedScheduling  3m31s  default-scheduler  0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 node(s) didn't match pod topology spread constraints. preemption: 0/3 nodes are available: 1 Preemption is not helpful for scheduling, 2 No preemption victims found for incoming pod.


kubectl rollout restart deploy

k rollout restart deployment/frontend
k rollout restart -n default deployment frontend
```

[Menu](#-menu)

# 🚀 Create Object - CRD

```bash
# How Kubernetes works, simplified

API Server
   ↓
Resources (Pod, Deployment, Service)

🧾 A “contract” that tells Kubernetes: “there is a new type of object here”
🧩 An extension of the Kubernetes API / without an Operator, a CRD does little on its own

# Cluster with CRDs
API Server
   ↓
Built-in resources + your custom resources


| Concept              | Function                    |
| -------------------- | --------------------------- |
| CRD                  | Defines a new resource type |
| Custom Resource (CR) | Instance of that type       |
| Operator             | Automates behavior          |


# Create my CRD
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

# List CRDs
k get crd

# Describe a CRD
k describe crd <crd-name>

# Delete a CRD instance
k delete <resource-name> <name>

# Custom Resources in Kubernetes can be enhanced with optional hooks, such as Finalizers,
# to manage their lifecycle, and validation schemas to enforce configuration rules.
#
# A Finalizer is an asynchronous hook that allows you to perform cleanup tasks before a Custom Resource is deleted.
# When a deletion request is issued for an object (e.g., kubectl delete backup a-backup-object),
# Kubernetes does not immediately remove it.
# Instead, it sets a timestamp in the object’s metadata (metadata.deletionTimestamp).
# The controller then looks for any configured finalizers and executes their cleanup logic.
# The resource is only deleted after all Finalizers complete their tasks and are removed.
#
# Finalizers and validation together provide guardrails:
# finalizers ensure objects are properly cleaned up, and validation ensures objects are created with valid configurations.
# Both features help maintain consistency, reliability, and safety in your Kubernetes cluster.

kubectl get crd   # CRDs are cluster-scoped

```

[Menu](#-menu)

# 🚀 Create Object - Aggregated API

```bash
#
# In this model, you actually implement a Kubernetes API server.
#
# Conceptually:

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

# 🚀 Create Object - Operator

```bash
# What is an Operator?

🔁 A controller (Deployment/Pod) running within the cluster

# Watches custom resources
# Makes decisions
# Creates/updates real resources (Pods, PVCs, Services)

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

# 🚀 Cluster Upgrade - Tools and Best Practices

```bash
# For this lab we will use VMs provisioned with KVM
# The cluster currently runs version 1.34
# Control plane => master01
# Worker => worker01

# NOTE:
# Always upgrade one minor version at a time
#
# Beware of deprecated APIs

https://kubernetes.io/docs/reference/using-api/deprecation-guide/


k get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   87d   v1.34.4
worker01   Ready    worker          87d   v1.34.4

# kubent
# Helps find deprecated APIs
https://github.com/doitintl/kube-no-trouble

sh -c "$(curl -sSL https://git.io/install-kubent)"
kubent --help

# It shows a list of things that could cause problems.
# It scans the cluster and shows what needs to change
# Change the API versions before upgrading

# I want to update to 1.35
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

# Note that nothing was reported, so deprecated APIs will not break the cluster during the upgrade.

#************************ How to Simulate Kubent With Changes **************************
#
# Get the supported flowcontrol API version
kubectl api-resources | grep flow
flowschemas                                      flowcontrol.apiserver.k8s.io/v1   false        FlowSchema
prioritylevelconfigurations                      flowcontrol.apiserver.k8s.io/v1   false        PriorityLevelConfiguration

# flowcontrol.apiserver.k8s.io is the Kubernetes API Priority and Fairness (APF) mechanism.
#
# It controls:
👉 who can consume the API
👉 how much each client can consume
👉 how the request queue is organized
👉 kube-apiserver overload protection

# In summary:
👉 APF prevents a single client from “flooding” the Kubernetes API.

# Suppose you are running the cluster on 1.31 and want to upgrade to 1.32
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


#******************************* Dump Manifests *************************************
#
https://github.com/msfidelis/kubedump

```

[Menu](#-menu)

# 🚀 Cluster Upgrade - Control Plane / Masters

```bash

# What is deployed at the time of the upgrade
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

# For this lab, the cluster was created with kubeadm, since this scenario is covered in the exam.
#
# All commands below must be run on the master (control plane)
#
# Show the available versions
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

# My repository points to 1.34, so only patch upgrades within 1.34 are available.

# Update the repository list.
# I am running these commands as root

curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.35/deb/Release.key | gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.35/deb/ /" | tee /etc/apt/sources.list.d/kubernetes.list
apt-get update -y

# List the available versions again
apt list -a kubeadm
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubeadm/unknown 1.35.4-1.1 amd64
kubeadm/unknown 1.35.3-1.1 amd64
kubeadm/unknown 1.35.2-1.1 amd64
kubeadm/unknown 1.35.1-1.1 amd64
kubeadm/unknown 1.35.0-1.1 amd64
kubeadm/now 1.34.4-1.1 amd64 [installed,upgradable to: 1.35.5-1.1]

# When you log in to the machine, Ubuntu itself shows that updates are available.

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

# If you simply run the upgrade, these packages are skipped ( kubeadm kubectl kubelet )
# because they are marked as (hold), so they are not updated.
# At this stage, only the other packages are upgraded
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

# The Kubernetes packages have not been updated
kubectl version
Client Version: v1.34.4
Kustomize Version: v5.7.1
Server Version: v1.34.4

# NOTE: if a window suggesting services to restart appears during the upgrade, deselect the options related to:
👉 - kubelet.service
👉 - containerd.service

# List the packages that can be updated
apt list --upgradable
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubectl/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubelet/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]

# How to check which packages are on hold
# In the output below, packages starting with ( hi ) are on hold and will not be updated.
#
dpkg -l | grep kube
hi  kubeadm                          1.34.4-1.1                              amd64        Command-line utility for administering a Kubernetes cluster
hi  kubectl                          1.34.4-1.1                              amd64        Command-line utility for interacting with a Kubernetes cluster
hi  kubelet                          1.34.4-1.1                              amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.7.1-1.1                               amd64        Binaries required to provision kubernetes container networking

# Should I unhold all of them?
# NO!!!
# Note: at first, only kubeadm

apt-mark unhold kubeadm
Canceled hold on kubeadm.

# Once unheld, its status changes to (ii)
#
dpkg -l | grep kube
ii  kubeadm                          1.34.4-1.1                              amd64        Command-line utility for administering a Kubernetes cluster
hi  kubectl                          1.34.4-1.1                              amd64        Command-line utility for interacting with a Kubernetes cluster
hi  kubelet                          1.34.4-1.1                              amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.7.1-1.1                               amd64        Binaries required to provision kubernetes container networking

# Update kubeadm
apt install kubeadm

# NOTE: if a window suggesting services to restart appears during the upgrade, deselect the options related to:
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

# Upgrade now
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


# Even after the upgrade, it still shows the old version (this column is the kubelet version, not upgraded yet)
kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   89d   v1.34.4
worker01   Ready    worker          89d   v1.34.4

# Drain the node
# --delete-emptydir-data is needed because some Pods use emptyDir (ephemeral local storage).
kubectl drain master01 --ignore-daemonsets --delete-emptydir-data

Warning: ignoring DaemonSet-managed Pods: kube-flannel/kube-flannel-ds-qxqqp, kube-system/kube-proxy-qm6qq, metallb-system/metallb-speaker-lsp9j
evicting pod metallb-system/metallb-controller-765c495b75-c757j
evicting pod kube-system/metrics-server-755bdffd6c-trrcm
pod/metallb-controller-765c495b75-c757j evicted
pod/metrics-server-755bdffd6c-trrcm evicted
node/master01 drained

# Update the other packages
apt-mark unhold kubectl kubelet
Canceled hold on kubectl.
Canceled hold on kubelet.

# NOTE: if a window suggesting services to restart appears during the upgrade, deselect the options related to:
👉 kubelet.service
👉 containerd.service

apt install kubectl kubelet
apt-mark hold kubectl kubelet kubeadm


kubectl version
Client Version: v1.35.5
Kustomize Version: v5.7.1
Server Version: v1.35.5

# Now restart the service
systemctl restart kubelet

kubectl get nodes
NAME       STATUS                     ROLES           AGE   VERSION
master01   Ready,SchedulingDisabled   control-plane   89d   v1.35.5
worker01   Ready                      worker          89d   v1.34.4

# The drain marked the node as unschedulable (cordoned); uncordon it.
kubectl uncordon master01
node/master01 uncordoned

# Check
kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   89d   v1.35.5
worker01   Ready    worker          89d   v1.34.4

```

[Menu](#-menu)

# 🚀 Cluster Upgrade - Data Plane / Workers

```bash

# Similar to the control plane upgrade, the steps are:
# - check the held packages
# - update the OS
# - unhold only kubeadm at first
# - upgrade the node configuration ( kubeadm upgrade node )
# - drain
# - update the other components (kubectl and kubelet)
# - restart the kubelet
# - uncordon

curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.35/deb/Release.key | gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.35/deb/ /" | tee /etc/apt/sources.list.d/kubernetes.list
apt-get update -y


# List the available versions
apt list -a kubeadm
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubeadm/unknown 1.35.4-1.1 amd64
kubeadm/unknown 1.35.3-1.1 amd64
kubeadm/unknown 1.35.2-1.1 amd64
kubeadm/unknown 1.35.1-1.1 amd64
kubeadm/unknown 1.35.0-1.1 amd64
kubeadm/now 1.34.4-1.1 amd64 [installed,upgradable to: 1.35.5-1.1]

# How to check which packages are on hold
# In the output below, packages starting with ( hi ) are on hold and will not be updated.
dpkg -l | grep kube
hi  kubeadm                          1.34.4-1.1                              amd64        Command-line utility for administering a Kubernetes cluster
hi  kubectl                          1.34.4-1.1                              amd64        Command-line utility for interacting with a Kubernetes cluster
hi  kubelet                          1.34.4-1.1                              amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.7.1-1.1                               amd64        Binaries required to provision kubernetes container networking

# Upgrade the OS
apt upgrade

# List the packages that can be updated
# It should only show the held packages
#
apt list --upgradable
Listing... Done
kubeadm/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubectl/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]
kubelet/unknown 1.35.5-1.1 amd64 [upgradable from: 1.34.4-1.1]

# Note: if a window suggesting services to restart appears during the upgrade, deselect the options related to:
# - kubelet.service
# - containerd.service

# Should I unhold all of them?
# NO!!!
# Note: at first, only kubeadm
apt-mark unhold kubeadm
Canceled hold on kubeadm.

# Update kubeadm
apt install kubeadm

# NOTE: if a window suggesting services to restart appears during the upgrade, deselect the options related to:
👉 kubelet.service
👉 containerd.service

kubeadm version
kubeadm version: &version.Info{Major:"1", Minor:"35", EmulationMajor:"", EmulationMinor:"", MinCompatibilityMajor:"", MinCompatibilityMinor:"", GitVersion:"v1.35.5", GitCommit:"6636cbce3bbef91ff61d36658757179426f9e1b2", GitTreeState:"clean", BuildDate:"2026-05-12T09:53:04Z", GoVersion:"go1.25.9", Compiler:"gc", Platform:"linux/amd64"}

# Unlike the control plane (upgrade plan/apply), on workers you run upgrade node directly.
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

# Update the other components.
apt-mark unhold kubectl kubelet

# Note:
# Connect to the control plane and drain worker01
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

# I have Pods protected by a PDB.
kubectl get pdb -A
NAMESPACE   NAME        MIN AVAILABLE   MAX UNAVAILABLE   ALLOWED DISRUPTIONS   AGE
default     nginx-pdb   N/A             0                 0                     76d

# Delete the PDB
kubectl delete pdb nginx-pdb -n default

kubectl drain worker01 --ignore-daemonsets --delete-emptydir-data
node/worker01 already cordoned
Warning: ignoring DaemonSet-managed Pods: kube-flannel/kube-flannel-ds-zzgvm, kube-system/kube-proxy-gp4kn, metallb-system/metallb-speaker-rhs68
evicting pod default/nginx-1
evicting pod default/nginx-0
pod/nginx-0 evicted
pod/nginx-1 evicted
node/worker01 drained

# Upgrade the packages on worker01
apt install kubectl kubelet

# NOTE: if a window suggesting services to restart appears during the upgrade, deselect the options related to:
👉 kubelet.service
👉 containerd.service

dpkg -l | grep kube
ii  kubeadm                          1.35.5-1.1                                       amd64        Command-line utility for administering a Kubernetes cluster
ii  kubectl                          1.35.5-1.1                                       amd64        Command-line utility for interacting with a Kubernetes cluster
ii  kubelet                          1.35.5-1.1                                       amd64        Node agent for Kubernetes clusters
ii  kubernetes-cni                   1.8.0-1.1                                        amd64        Binaries required to provision kubernetes container networking

# Put the packages on hold again
apt-mark hold kubectl kubelet kubeadm
kubectl set on hold.
kubelet set on hold.
kubeadm set on hold.

# Now restart the service
systemctl restart kubelet

# Note:
# The commands below must be run on the control plane
kubectl get nodes
NAME       STATUS                     ROLES           AGE   VERSION
master01   Ready,SchedulingDisabled   control-plane   89d   v1.35.5
worker01   Ready                      worker          89d   v1.34.4

# The drain marked the node as unschedulable (cordoned); uncordon it.
kubectl uncordon worker01
node/worker01 uncordoned

# Check
kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
master01   Ready    control-plane   89d   v1.35.5
worker01   Ready    worker          89d   v1.35.5
```

[Menu](#-menu)

# 🚀 Cluster Upgrade - Maintenance on Cluster Members

```bash
# DaemonSet Pods cannot be moved (1 Pod on each node)
# Move all Pods running on the worker (prgs-worker2) to other nodes.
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

# Maintenance on worker2
# Nothing can be scheduled on worker2
k get node
NAME                 STATUS                     ROLES             AGE    VERSION
prgs-control-plane   Ready                      control-plane     172m   v1.31.2
prgs-worker          Ready                      worker-apps       172m   v1.31.2
prgs-worker2         Ready,SchedulingDisabled   worker-postgres   172m   v1.31.2

# It stays Pending because this StatefulSet Pod cannot be moved to another node
# (e.g. it is tied to that node's volume).
k get pod -o wide
NAME      READY   STATUS    RESTARTS   AGE     IP            NODE          NOMINATED NODE   READINESS GATES
nginx-0   1/1     Running   0          8m3s    10.244.1.26   prgs-worker   <none>           <none>
nginx-1   0/1     Pending   0          3m32s   <none>        <none>        <none>           <none>

# After maintenance, bring the node back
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

# 🚀 Tips - CrashLoopBackOff

```bash
https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/

https://kubernetes.io/docs/concepts/containers/images/#imagepullbackoff

# Usually caused by an application (container) problem:
# the process started by the command exits with a code other than 0,
# and the error can usually be seen in the Pod logs.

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


# Describe the Pod
k describe pod chashloop-5c5b77669f-qqsp5

# describe shows the container status and the command it runs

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


# You can also check the logs

k logs chashloop-5c5b77669f-qqsp5
ls: abacate: No such file or directory
```

[Menu](#-menu)

# 🚀 Tips - ImagePullBackOff

```bash
# Unable to pull the image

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

# NOTE: since the container never started, there are no logs, so use describe to find out what happened.

k describe pod imagepullerror-7bfdbb568d-dbk5b

iled to resolve reference "docker.io/library/alpine:paulera": docker.io/library/alpine:paulera: not found
  Warning  Failed     22s (x4 over 2m3s)  kubelet            Error: ErrImagePull
  Normal   BackOff    10s (x6 over 2m3s)  kubelet            Back-off pulling image "alpine:paulera"
  Warning  Failed     10s (x6 over 2m3s)  kubelet            Error: ImagePullBackOff

# Common errors
👉  HTTPS certificate of a private registry
👉  If the registry uses a self-signed certificate, it must be imported into the node.
👉  Authentication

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

# 🚀 Tips - Node NotReady

```bash
```

[Menu](#-menu)

# 🚀 Exploring the Documentation - Kubectl

```bash
k explain deployment

k explain deployment.metadata

k explain deployment.spec

k explain deployment.spec.template

k explain deployment.spec.template.spec.containers
```

[Menu](#-menu)


# 🚀 Plugins

```bash
# Krew
# A plugin manager that helps install kubectl plugins.
https://krew.sigs.k8s.io/


k krew search | grep neat
k krew install neat
k krew list

# Neat
# This plugin removes unnecessary information and metadata, such as timestamps and status.

k neat <<< $(k get pods -n kube-system metrics-server-755bdffd6c-trrcm -o yaml)
k neat <<< $(k get pods -n kube-system metrics-server-755bdffd6c-trrcm -o yaml) > /tmp/metric-server.yaml

# Tail

# To install a plugin, use the install command followed by the plugin name (e.g. k krew install tail).
# The tail plugin lets you view logs from multiple Pods:

kubectl tail --ns frontend

# ksniff

# To capture traffic from the webcont container in a Pod named nginx-123456-abcd, run:
k krew install sniff
k sniff nginx-123456-abcd -c webcont

```
