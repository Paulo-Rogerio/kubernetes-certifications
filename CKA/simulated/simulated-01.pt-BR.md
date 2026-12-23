https://kubernetes.io/docs/reference/kubectl/quick-reference/


```text
01)
Resolva esta questão na instância: ssh ckad9999
Namespace: storage-task
Conceitos: armazenamento, persistent-volumes, pods
Crie um PVC dinâmico chamado data-pvc com as seguintes especificações:

- Classe de armazenamento: standard
- Modo de acesso: ReadWriteOnce
- Solicitação de espaço de armazenamento: 2Gi

Em seguida, crie um Pod chamado data-pod usando a imagem do nginx, que monta esse PVC como um volume com o nome data em /usr/share/nginx/html.

Certifique-se de que tanto o PVC quanto o Pod estejam no namespace storage-task.
```

```yml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: storage-task
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: standard
  resources:
    requests:
      storage: 2Gi
---
apiVersion: v1
kind: Pod
metadata:
  name: data-pod
  namespace: storage-task
spec:
  containers:
    - name: data-pod
      image: nginx
      volumeMounts:
      - mountPath: "/usr/share/nginx/html"
        name: data
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName: data-pvc
```

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims


```text
02)
Resolva esta questão na instância: ssh ckad9999
Namespace: storage-class
Conceitos: armazenamento, storage-classes
Crie uma nova StorageClass chamada fast-local com as seguintes especificações:

- Provisionador: rancher.io/local-path
- VolumeBindingMode: WaitForFirstConsumer
- Defina-a como a StorageClass padrão

Observação: Certifique-se de que qualquer StorageClass padrão existente não esteja mais marcada como padrão.
```

```bash
kubectl get sc standard -o yaml > 02-storage.yml

kubectl patch storageclass default-test -p '{"metadata": {"annotations": {"storageclass.kubernetes.io/is-default-class": "false"}}}'
kubectl patch storageclass local-path -p '{"metadata": {"annotations": {"storageclass.kubernetes.io/is-default-class": "false"}}}'
```

```yml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: standard
  annotations:
    ingressclass.kubernetes.io/is-default-class: "true"
provisioner: rancher.io/local-path
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```

https://kubernetes.io/docs/concepts/storage/storage-classes/#storageclass-objects

https://kubernetes.io/docs/tasks/administer-cluster/change-default-storage-class/


```text
03)
Doc em Volumes

Resolva esta questão na instância: ssh ckad9999
Namespace: manual-storage
Conceitos: armazenamento, persistent-volumes, node-affinity
Crie um PersistentVolume chamado manual-pv com as seguintes especificações:

- Espaço de armazenamento: 1Gi
- Modo de acesso: ReadWriteOnce
- Caminho do host: /mnt/data
- Afinidade com o Node: Deve ser executado no k3d-cluster-agent-0

Em seguida, crie um PersistentVolumeClaim chamado manual-pvc que se vincule a este PV.

Por fim, crie um Pod chamado manual-pod usando a imagem do busybox, que monta esse PVC em /data e executa o comando sleep 3600.
```

```yml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: manual-pv
spec:
  capacity:
    storage: 1Gi
  accessModes:
    - ReadWriteOnce
  hostPath:
    path: /mnt/data
  nodeAffinity:
    required:
      nodeSelectorTerms:
      - matchExpressions:
        - key: kubernetes.io/hostname
          operator: In
          values:
          - k3d-cluster-agent-0
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: manual-pvc
  namespace: manual-storage
spec:
  storageClassName: ""
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
---
apiVersion: v1
kind: Pod
metadata:
  name: manual-pod
  namespace: manual-storage
spec:
  containers:
  - name: busybox
    image: busybox
    command: ["sleep", "3600"]
    volumeMounts:
    - name: data
      mountPath: /data
  volumes:
  - name: data
    persistentVolumeClaim:
      claimName: manual-pvc
```

https://kubernetes.io/docs/concepts/storage/volumes/#local

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#reserving-a-persistentvolume

https://kubernetes.io/docs/concepts/storage/persistent-volumes/#claims-as-volumes


```
04)
Solve this question on instance: ssh ckad9999
Namespace: scaling
Concepts: autoscaling, deployments, resource-management
Create a Deployment named scaling-app with the following specifications:

- Image: nginx
- Initial replicas: 2
- Resource requests: CPU: 200m, Memory: 256Mi
- Resource limits: CPU: 500m, Memory: 512Mi

Then create a HorizontalPodAutoscaler for this deployment:
- Use apiVersion: autoscaling/v1
- Min replicas: 2
- Max replicas: 5
- Target CPU utilization: 70%
```

```bash
kubectl create deployment --image=ngnix -name xx --dry-run=client -o yaml
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: scaling-app
  namespace: scaling
spec:
  replicas: 2
  selector:
    matchLabels:
      app: scaling-app
  template:
    metadata:
      labels:
        app: scaling-app
    spec:
      containers:
      - name: nginx
        image: nginx
        resources:
          requests:
            cpu: 200m
            memory: 256Mi
          limits:
            cpu: 500m
            memory: 512Mi
```

```bash
kubectl autoscale deployment -n scaling scaling-app --cpu=70% --min=2 --max=5
```

https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#creating-a-deployment

https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#scaling-a-deployment

https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/


```text
05)
Resolva esta questão na instância: ssh ckad9999
Namespace: scheduling
Conceitos: agendamento, node-affinity, implantações
Crie uma implantação chamada app-scheduling com três réplicas, utilizando a imagem do nginx, que deve ser executada apenas no nó k3d-cluster-agent-1, usando a afinidade de nó (e não o seletor de nó).

Requisitos:
- Uso requiredDuringSchedulingIgnoredDuringExecution
- Identifique o nó pelo nome do host
- Identifique o nó de destino com disk=ssd antes de criar a implantação
```

```bash
kubectl label node k3d-cluster-agent-1 disk=ssd

kubectl get nodes --show-labels | grep k3d-cluster-agent-1
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app-scheduling
  namespace: scheduling
spec:
  replicas: 3
  selector:
    matchLabels:
      app: app-scheduling
  template:
    metadata:
      labels:
        app: app-scheduling
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: disk
                operator: In
                values:
                - ssd
      containers:
      - name: nginx
        image: nginx
```

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#built-in-node-labels

https://kubernetes.io/docs/tasks/configure-pod-container/assign-pods-nodes/#add-a-label-to-a-node

```text
06)
Resolva esta questão na instância: ssh ckad9999
Namespace: security
Conceitos: segurança, pod-security-policy
Configure a segurança do Pod para o security namespace e crie um pod nginx seguro com a imagem do nginx:

1. Crie o namespace de security com os controles de admissão de segurança de pods (PSA)
- Defina o namespace para aplicar o perfil de segurança 'restricted'
- Utilize a versão mais recente do perfil de segurança

2. Crie um pod seguro chamado secure-pod no namespace de security com as seguintes especificações:
- Use a imagem do nginx
- Defina o contexto de segurança no nível do pod como:
Executar como usuário não root com UID 1000
Ativar runAsNonRoot

- Configure o contexto de segurança no nível do contêiner para:
Evitar a escalada de privilégios
Executar como usuário não root (UID 1000)
Remover TODAS as Linux capabilities

- Adicionar uma montagem de volume:
Crie um volume emptyDir chamado 'html'
* Monte o volume em '/usr/share/nginx/html'
usar o perfil padrão do seccomp
```

```bash
kubectl label namespace security pod-security.kubernetes.io/enforce=restricted  pod-security.kubernetes.io/enforce-version=latest
```

```yml
apiVersion: v1
kind: Pod
metadata:
  name: secure-pod
  namespace: security
spec:
  securityContext:
    runAsNonRoot: true
    runAsUser: 1000
    seccompProfile:
      type: RuntimeDefault
  containers:
  - name: nginx
    image: nginx
    securityContext:
      allowPrivilegeEscalation: false
      runAsNonRoot: true
      runAsUser: 1000
      capabilities:
        drop:
          - ALL
  volumes:
  - name: html
    emptyDir: {}
```

#### Link (Níveis de segurança do Pod => Contexto de segurança)

https://kubernetes.io/docs/concepts/security/pod-security-admission/

https://kubernetes.io/docs/concepts/security/pod-security-standards/

https://kubernetes.io/docs/concepts/workloads/pods/#pod-security

https://kubernetes.io/docs/tasks/configure-pod-container/enforce-standards-namespace-labels/

https://kubernetes.io/docs/tasks/configure-pod-container/security-context/

https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod


```text
07)
Resolva esta questão na instância: ssh ckad9999
Namespace: scheduling
Conceitos: agendamento, taints, tolerations
Configure o nó k3d-cluster-agent-1 com um taint key=special-workload, value=true e effect=NoSchedule.

Em seguida, crie uma implantação chamada toleration-deploy com duas réplicas, utilizando a imagem do nginx capaz de tolerar essa taint.

Por fim, crie outra implantação chamada normal-deploy com duas réplicas que não devem ser executadas no nó tainted.
```

```bash
kubectl taint node k3d-cluster-agent-1 special-workload=true:NoSchedule
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: toleration-deploy
  namespace: scheduling
spec:
  replicas: 2
  selector:
    matchLabels:
      app: toleration-deploy
  template:
    metadata:
      labels:
        app: toleration-deploy
    spec:
      tolerations:
      - key: "special-workload"
        operator: "Equal"
        value: "true"
        effect: "NoSchedule"
      containers:
      - name: nginx
        image: nginx
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: normal-deploy
  namespace: scheduling
spec:
  replicas: 2
  selector:
    matchLabels:
      app: normal-deploy
  template:
    metadata:
      labels:
        app: normal-deploy
    spec:
      containers:
      - name: nginx
        image: nginx
```

https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/



```text
08)
Resolva esta questão na instância: ssh ckad9999
Namespace: stateful
Conceitos: statefulsets, headless-services, armazenamento
Crie um StatefulSet chamado web com 3 réplicas usando a imagem do nginx. Requisitos:

- Crie um serviço sem interface gráfica chamado web-svc para expor o StatefulSet
- Cada pod deve ter um volume montado em /usr/share/nginx/html
- Use a StorageClass cold para provisionamento dinâmico
- O modelo de solicitação de Volume deve solicitar 1Gi de armazenamento

Certifique-se de que os pods sejam criados em sequência e possam ser acessados por meio de sua identidade de rede estável.
```

```bash
kubectl create namespace stateful
```

```yml
apiVersion: v1
kind: Service
metadata:
  name: web-svc
  namespace: stateful
spec:
  clusterIP: None
  selector:
    app: web
  ports:
  - port: 80
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
  namespace: stateful
spec:
  serviceName: web-svc
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx
        volumeMounts:
        - name: www
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates:
  - metadata:
      name: www
    spec:
      accessModes: ["ReadWriteOnce"]
      storageClassName: cold
      resources:
        requests:
          storage: 1Gi
```

https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/


```text
09)
Resolva esta questão na instância: ssh ckad9999
Namespace: dns-debug
Conceitos: DNS, descoberta de serviços (service-discovery), redes
Configurar o ambiente de teste de descoberta de serviços DNS:

1. Crie uma implantação chamada web-app com três réplicas usando a imagem do nginx

2. Crie um serviço ClusterIP chamado web-svc para expor a implantação

3. Crie um Pod chamado dns-test usando a imagem do busybox, que irá:
- Execute o comando wget -qO- http://web-svc && wget -qO- http://web-svc.dns-debug.svc.cluster.local && sleep 36000
- Verifique se ele consegue resolver o DNS do serviço (web-svc.dns-debug.svc.cluster.local)
- Verifique se é possível resolver as entradas DNS do pod
4. Crie um ConfigMap chamado dns-config com domínios de pesquisa personalizados para o pod de teste
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app
  namespace: dns-debug
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web-app
  template:
    metadata:
      labels:
        app: web-app
    spec:
      containers:
      - name: nginx
        image: nginx
---
apiVersion: v1
kind: Service
metadata:
  name: web-svc
  namespace: dns-debug
spec:
  selector:
    app: web-app
  ports:
  - port: 80
---
apiVersion: v1
kind: Pod
metadata:
  name: dns-test
  namespace: dns-debug
spec:
  containers:
  - name: busybox
    image: busybox
    command:
    - sh
    - -c
    - "wget -qO- http://web-svc && wget -qO- http://web-svc.dns-debug.svc.cluster.local && sleep 36000"
  dnsConfig:
    searches:
    - dns-debug.svc.cluster.local
    - svc.cluster.local
    - cluster.local
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: dns-config
  namespace: dns-debug
data:
  search-domains: |
    search dns-debug.svc.cluster.local svc.cluster.local cluster.local
```

https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/#pod-dns-config

https://kubernetes.io/docs/concepts/configuration/configmap/


```text
10)
Resolva esta questão na instância: ssh ckad9999
Namespace: dns-config
Conceitos: DNS, descoberta de serviços (service-discovery), redes
Configure a descoberta básica de serviços DNS:

1. Crie uma implantação chamada dns-app com duas réplicas usando a imagem do nginx
2. Crie um serviço chamado dns-svc para expor a implantação
3. Crie um Pod chamado dns-tester usando a imagem infoblox/dnstools, de forma que:
- Executa o comando para testar a resolução de DNS do serviço
- Verifica o DNS do serviço (dns-svc.dns-config.svc.cluster.local)
- Armazena os resultados do teste no arquivo /tmp/dns-test.txt, dentro do pod

Observação: Os resultados do teste devem incluir tanto a resolução de DNS do serviço quanto a resolução do FQDN.
```

```yml
# Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: dns-app
  namespace: dns-config
spec:
  replicas: 2
  selector:
    matchLabels:
      app: dns-app
  template:
    metadata:
      labels:
        app: dns-app
    spec:
      containers:
      - name: nginx
        image: nginx
        ports:
        - containerPort: 80
---
# Criar o serviço
apiVersion: v1
kind: Service
metadata:
  name: dns-svc
  namespace: dns-config
spec:
  selector:
    app: dns-app
  ports:
  - port: 80
    targetPort: 80
---
# Crie o pod do testador de DNS
apiVersion: v1
kind: Pod
metadata:
  name: dns-tester
  namespace: dns-config
spec:
  containers:
  - name: dns-tester
    image: infoblox/dnstools
    command:
    - sh
    - -c
    - |
      nslookup dns-svc > /tmp/dns-test.txt
      nslookup dns-svc.dns-config.svc.cluster.local >> /tmp/dns-test.txt
      sleep 3600
```

```bash
# Verifique se o serviço pode ser resolvido
kubectl exec -n dns-config dns-tester -- cat /tmp/dns-test.txt
```

```bash
# Verifique se a implantação está em execução
kubectl get deployment -n dns-config dns-app
```

```bash
# Verificar pontos de extremidade do serviço
kubectl get endpoints -n dns-config dns-svc
```

https://kubernetes.io/docs/concepts/workloads/controllers/deployment/

https://kubernetes.io/docs/concepts/services-networking/service/#multi-port-services


```text
11)
Resolva esta questão na instância: ssh ckad9999
Namespace: helm-test
Conceitos: helm, package-management
Usando o Helm:

1. Adicione o repositório bitnami https://charts.bitnami.com/bitnami
2. Instale o chart do nginx da Bitnami com o nome de versão web-release no namespace helm-test
3. Configure o tipo de serviço como NodePort e defina o número de réplicas como 2
4. Verifique se a implantação foi bem-sucedida e se os pods estão em execução

```

```bash
# Adicionar repositório Bitnami
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update
```

```bash
# Instalar o chart do nginx
helm install web-release bitnami/nginx \
  --namespace helm-test \
  --set service.type=NodePort \
  --set replicaCount=2
```

```text
12)

Resolva esta questão na instância: ssh ckad9999
Namespace: kustomize
Conceitos: kustomize,configuration-management
Usando o Kustomize: no diretório /tmp/exam/kustomize/

1. Crie uma implantação básica para o nginx com 2 réplicas
2. Crie uma sobreposição que:
- Adiciona um rótulo environment=production
- Aumenta o número de réplicas para 3
- Adiciona um ConfigMap chamado nginx-config com a chave index.html e o valor Welcome to Production, e monta o ConfigMap como um volume chamado nginx-index
3. Aplique a sobreposição para criar recursos no kustomize namespace

```

```bash
# Primeiro, crie a estrutura de diretórios:

mkdir -p /tmp/exam/kustomize/base
mkdir -p /tmp/exam/kustomize/overlays/production
```

```yml
# /tmp/exam/kustomize/base/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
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
      - name: nginx
        image: nginx
        volumeMounts:
        - name: nginx-index
          mountPath: /usr/share/nginx/html/
      volumes:
      - name: nginx-index
        configMap:
          name: nginx-config
```

```yml
# /tmp/exam/kustomize/base/kustomization.yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
- deployment.yaml
```

```yml
# /tmp/exam/kustomize/overlays/production/kustomization.yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: kustomize
bases:
- ../../base
patches:
- patch: |
    - op: replace
      path: /spec/replicas
      value: 3
  target:
    kind: Deployment
    name: nginx
commonLabels:
  environment: production
configMapGenerator:
- name: nginx-config
  literals:
  - index.html=Welcome to Production
```

```bash
# Aplique a configuração:

kubectl create namespace kustomize
kubectl apply -k /tmp/exam/kustomize/overlays/production/
```

```bash
Verify the deployment:

kubectl get deployments -n kustomize
kubectl get configmaps -n kustomize
kubectl get pods -n kustomize
```

```text
13)
Resolva esta questão na instância: ssh ckad9999
Namespace: gateway
Conceitos: gateway-api, redes
Configurar recursos da API do Gateway:

1. Crie um Gateway chamado main-gateway, que escute na porta 80
2. Crie uma rota HTTP (HTTPRoute) para direcionar o tráfego para um serviço de back-end:
- O caminho: /app1 deve ser redirecionado para a porta 8080 do serviço app1-svc
- O caminho: /app2 deve ser direcionado para a porta 8080 do serviço app2-svc
3. Crie duas implantações (app1 e app2) com os serviços correspondentes para testar o roteamento
```

```yml
apiVersion: gateway.networking.k8s.io/v1beta1
kind: Gateway
metadata:
  name: main-gateway
  namespace: gateway
spec:
  gatewayClassName: standard
  listeners:
  - name: http
    port: 80
    protocol: HTTP
---
apiVersion: gateway.networking.k8s.io/v1beta1
kind: HTTPRoute
metadata:
  name: app-routes
  namespace: gateway
spec:
  parentRefs:
  - name: main-gateway
  rules:
  - matches:
    - path:
        value: /app1
    backendRefs:
    - name: app1-svc
      port: 8080
  - matches:
    - path:
        value: /app2
    backendRefs:
    - name: app2-svc
      port: 8080
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app1
  namespace: gateway
spec:
  replicas: 1
  selector:
    matchLabels:
      app: app1
  template:
    metadata:
      labels:
        app: app1
    spec:
      containers:
      - name: nginx
        image: nginx
---
apiVersion: v1
kind: Service
metadata:
  name: app1-svc
  namespace: gateway
spec:
  selector:
    app: app1
  ports:
  - port: 8080
    targetPort: 80
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app2
  namespace: gateway
spec:
  replicas: 1
  selector:
    matchLabels:
      app: app2
  template:
    metadata:
      labels:
        app: app2
    spec:
      containers:
      - name: nginx
        image: nginx
---
apiVersion: v1
kind: Service
metadata:
  name: app2-svc
  namespace: gateway
spec:
  selector:
    app: app2
  ports:
  - port: 8080
    targetPort: 80
```

```text
14)
Resolva esta questão na instância: ssh ckad9999
Namespace: limits
Conceitos: resource-management, limitrange, resourcequota
Configurar o gerenciamento de recursos:

1. Crie um LimitRange no namespace limits com:
- Solicitação padrão: CPU: 100m, Memória: 128Mi
- Limite padrão: CPU: 200m, Memória: 256Mi
- Limite máximo: CPU: 500m, Memória: 512Mi

2. Crie uma ResourceQuota para o namespace:
- CPU total máxima: 2
- Memória total máxima: 2Gi
- Número máximo de pods: 5

3. Crie uma implantação chamada test-limits com duas réplicas para verificar se os limites estão sendo aplicados
```

```yml
apiVersion: v1
kind: LimitRange
metadata:
  name: resource-limits
  namespace: limits
spec:
  limits:
  - type: Container
    default:
      cpu: 200m
      memory: 256Mi
    defaultRequest:
      cpu: 100m
      memory: 128Mi
    max:
      cpu: 500m
      memory: 512Mi
---
apiVersion: v1
kind: ResourceQuota
metadata:
  name: compute-quota
  namespace: limits
spec:
  hard:
    cpu: "2"
    memory: 2Gi
    pods: "5"
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: test-limits
  namespace: limits
spec:
  replicas: 2
  selector:
    matchLabels:
      app: test-limits
  template:
    metadata:
      labels:
        app: test-limits
    spec:
      containers:
      - name: nginx
        image: nginx
```

```text
15)
Resolva esta questão na instância: ssh ckad9999
Namespace: monitoring
Conceitos: monitoramento, resource-management, autoscaling
Crie uma implantação chamada resource-consumer com 3 réplicas que:

1. Utiliza a imagem gcr.io/kubernetes-e2e-test-images/resource-consumer:1.5
2. Define solicitações de recursos:
- CPU: 100m
- Memória: 128Mi
3. Define limites de recursos:
- CPU: 200m
- Memória: 256Mi
4. Crie um HorizontalPodAutoscaler para esta implantação:
- Número mínimo de réplicas: 3
- Número máximo de réplicas: 6
- Utilização da CPU alvo: 50%

Observação: o metrics-server já está instalado no cluster.
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: resource-consumer
  namespace: monitoring
spec:
  replicas: 3
  selector:
    matchLabels:
      app: resource-consumer
  template:
    metadata:
      labels:
        app: resource-consumer
    spec:
      containers:
      - name: resource-consumer
        image: gcr.io/kubernetes-e2e-test-images/resource-consumer:1.5
        resources:
          requests:
            cpu: 100m
            memory: 128Mi
          limits:
            cpu: 200m
            memory: 256Mi
---
apiVersion: autoscaling/v1
kind: HorizontalPodAutoscaler
metadata:
  name: resource-consumer
  namespace: monitoring
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: resource-consumer
  minReplicas: 3
  maxReplicas: 6
  targetCPUUtilizationPercentage: 50
```

```text
16)
Resolva esta questão na instância: ssh ckad9999
Namespace: cluster-admin
Conceitos: RBAC, contas de serviço (service-accounts), segurança
Execute as seguintes tarefas de administração do cluster:

1. Crie uma conta de serviço (ServiceAccount) chamada app-admin no namespace cluster-admin
2. Crie uma Role que permita:
- Operações de listagem, obtenção e monitoramento em pods e implantações
- Operações de criação e exclusão em configmaps
- Operações de atualização em implantações
3. Associar a Role à ServiceAccount
4. Crie um Pod de teste chamado admin-pod que utilize essa ServiceAccount com:
- Imagem: bitnami/kubectl:latest
- Comando: sleep 3600
- Montar o token da conta de serviço (ServiceAccount) como um volume

Verifique se o pod pode realizar as operações permitidas, mas não pode realizar outras operações (como criar pods).
```

```yml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: app-admin
  namespace: cluster-admin
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: app-admin
  namespace: cluster-admin
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["list", "get", "watch"]
- apiGroups: ["apps"]
  resources: ["deployments"]
  verbs: ["list", "get", "watch", "update"]
- apiGroups: [""]
  resources: ["configmaps"]
  verbs: ["create", "delete"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: app-admin
  namespace: cluster-admin
subjects:
- kind: ServiceAccount
  name: app-admin
  namespace: cluster-admin
roleRef:
  kind: Role
  name: app-admin
  apiGroup: rbac.authorization.k8s.io
---
apiVersion: v1
kind: Pod
metadata:
  name: admin-pod
  namespace: cluster-admin
spec:
  serviceAccountName: app-admin
  containers:
  - name: kubectl
    image: bitnami/kubectl:latest
    command: ["sleep", "3600"]
    volumeMounts:
    - name: token
      mountPath: /var/run/secrets/kubernetes.io/serviceaccount
  volumes:
  - name: token
    projected:
      sources:
      - serviceAccountToken:
          expirationSeconds: 3600
          audience: kubernetes.default.svc
```

```text
17)
Resolva esta questão na instância: ssh ckad9999
Namespace: network
Conceitos: redes, network-policies, segurança
Configurar políticas de rede:

1. Crie uma implantação chamada web usando a imagem do nginx com o rótulo app=web
2. Crie uma implantação chamada api usando a imagem do nginx com o rótulo app=api
3. Crie uma implantação chamada db usando a imagem postgres com o rótulo app=db e a variável de ambiente POSTGRES_HOST_AUTH_METHOD=trust
4. Crie políticas de rede (NetworkPolicies) para:
- Permitir que a web se comunique apenas com a api
- Permitir que a api se comunique apenas com o db
- Negar todo o restante do tráfego entre pods
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: network
spec:
  replicas: 1
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api
  namespace: network
spec:
  replicas: 1
  selector:
    matchLabels:
      app: api
  template:
    metadata:
      labels:
        app: api
    spec:
      containers:
      - name: nginx
        image: nginx
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: db
  namespace: network
spec:
  replicas: 1
  selector:
    matchLabels:
      app: db
  template:
    metadata:
      labels:
        app: db
    spec:
      containers:
      - name: postgres
        image: postgres
        env:
        - name: POSTGRES_HOST_AUTH_METHOD
          value: trust
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: web-policy
  namespace: network
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes:
  - Egress
  egress:
  - to:
    - podSelector:
        matchLabels:
          app: api
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-policy
  namespace: network
spec:
  podSelector:
    matchLabels:
      app: api
  policyTypes:
  - Egress
  - Ingress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: web
  egress:
  - to:
    - podSelector:
        matchLabels:
          app: db
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: db-policy
  namespace: network
spec:
  podSelector:
    matchLabels:
      app: db
  policyTypes:
  - Ingress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: api
```

```text
18)
Resolva esta questão na instância: ssh ckad9999
Namespace: upgrade
Conceitos: implantações, atualizações progressivas (rolling-updates), reversão (rollback)
Execute uma atualização gradual:

1. Crie uma implantação chamada app-v1 com 4 réplicas usando o nginx:1.19
2. Execute uma atualização gradual para o nginx:1.20 com:
- Máximo de indisponibilidades: 1
- Pico máximo: 1
3. Registre a atualização
4. Salve a saída do comando kubectl rollout history deployment app-v1 -n upgrade no arquivo /tmp/exam/rollout-history.txt
5. Reverter para a versão anterior
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app-v1
  namespace: upgrade
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 1
      maxSurge: 1
  selector:
    matchLabels:
      app: app-v1
  template:
    metadata:
      labels:
        app: app-v1
    spec:
      containers:
      - name: nginx
        image: nginx:1.19
```

```bash
# Executar atualização
kubectl set image deployment/app-v1 nginx=nginx:1.20 -n upgrade --record
```

```bash
# Salvar histórico de rollout
kubectl rollout history deployment app-v1 -n upgrade > /tmp/exam/rollout-history.txt
```

```bash
# Reverter
kubectl rollout undo deployment/app-v1 -n upgrade
```

```text
19)
Resolva esta questão na instância: ssh ckad9999
Namespace: scheduling
Conceitos: agendamento, prioridade, anti-affinity
Configurar agendamento avançado:

1. Crie um pod chamado high-priority com prioridade 1000 na PriorityClass
2. Crie um pod chamado low-priority com prioridade 100 na PriorityClass
3. Configure a anti-affinity dos pods para garantir que esses pods não sejam executados no mesmo nó
4. Crie pressão de recursos suficiente para acionar a remoção do pod e observe o comportamento de prioridade

Observação para testar a carga sobre os recursos:
- Use uma imagem que consuma muitos recursos, como polinux/stress, para gerar carga
- Exemplo: Crie um pod com o comando: stress -c 4 -m 2 --vm-bytes 1G para consumir CPU e memória
- Implemente várias instâncias de pods que consomem muitos recursos para simular o esgotamento dos recursos do nó
```

```yml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority
value: 1000
---
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: low-priority
value: 100
---
apiVersion: v1
kind: Pod
metadata:
  name: high-priority
  namespace: scheduling
  labels:
    priority: high  # ✅ Add this
spec:
  priorityClassName: high-priority
  containers:
  - name: nginx
    image: nginx
  affinity:
    podAntiAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchExpressions:
          - key: priority
            operator: In
            values:
            - high
            - low
        topologyKey: kubernetes.io/hostname
---
apiVersion: v1
kind: Pod
metadata:
  name: low-priority
  namespace: scheduling
  labels:
    priority: low  # ✅ Add this
spec:
  priorityClassName: low-priority
  containers:
  - name: nginx
    image: nginx
  affinity:
    podAntiAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchExpressions:
          - key: priority
            operator: In
            values:
            - high
            - low
        topologyKey: kubernetes.io/hostname
```


```text
20)
Resolva esta questão na instância: ssh ckad9999
Namespace: troubleshoot
Conceitos: solução de problemas, depuração, deployment-configuration
Foi criada uma implantação chamada failing-app no namespace troubleshoot, mas os pods não estão em execução. A implantação utiliza a imagem nginx:1.25 e deveria ter 3 réplicas.

Corrija os seguintes problemas:

1. A implantação está usando uma porta de contêiner incorreta (porta 8080 em vez de 80)
2. Os pods estão falhando devido à memória insuficiente (o limite atual é de 64Mi, deveria ser de 256Mi)
3. Há um teste de integridade mal configurado que verifica a porta 8080 em vez da 80

Verifique se todos os pods estão funcionando corretamente após a aplicação das correções.
```

```yml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: failing-app
  namespace: troubleshoot
spec:
  replicas: 3
  selector:
    matchLabels:
      app: failing-app
  template:
    metadata:
      labels:
        app: failing-app
    spec:
      containers:
      - name: nginx
        image: nginx:1.25
        ports:
        - containerPort: 80  # Fixed from 8080
        resources:
          limits:
            memory: 256Mi    # Fixed from 64Mi
        livenessProbe:
          httpGet:
            path: /
            port: 80        # Fixed from 8080
          initialDelaySeconds: 15
          periodSeconds: 10
```
