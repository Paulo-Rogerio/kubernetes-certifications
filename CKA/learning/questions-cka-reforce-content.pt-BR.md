```text
1) Você precisa conceder a um desenvolvedor acesso somente de leitura aos Pods, exclusivamente no namespace dev. Quais dois recursos RBAC você criaria?
R: Role e RoleBinding

2) Qual das afirmações descreve melhor a diferença entre rótulos e anotações?
R: As etiquetas podem ser usadas para selecionar objetos, enquanto as anotações fornecem informações descritivas, mas não podem ser usadas para seleção

3) Qual ferramenta é usada para analisar o uso detalhado dos recursos de um nó, como CPU e memória?
R: kubectl describe node <node-name>

4) Uma equipe está testando um recurso identificado como v1beta1. Qual das afirmações a seguir está correta?
R: está ativado por padrão e oferece compatibilidade com versões anteriores, mas ainda pode apresentar erros

5) Você tem uma configuração básica do Kubernetes para sua aplicação. Para o ambiente de desenvolvimento, você deseja usar uma tag de imagem diferente e aumentar o número de réplicas, mas não quer duplicar os arquivos YAML. Qual ferramenta é a mais adequada?
R: Kustomize

6) Você configura um Pod com .spec.schedulerName=custom-scheduler, mas o scheduler personalizado não está em execução no cluster. O que acontecerá?
R: O Pod permanecerá no estado Pending por tempo indeterminado

7) Você aplica a seguinte NetworkPolicy no namespace padrão. Quais Pods serão afetados?

spec:
  podSelector:
    matchLabels:
      role: db

R: Apenas os Pods com a etiqueta 'role: db' no namespace padrão

8) Você deseja garantir que determinados Pods sejam executados apenas em nós com armazenamento SSD. Qual configuração você deve usar?
R: Adicione um rótulo como "disktype=ssd" aos nós e, em seguida, use 'nodeSelector' na especificação do Pod

9) Qual namespace é acessível a todos, inclusive a usuários não autenticados?
R: kube-public


10) Um administrador de cluster deseja que todos os volumes provisionados dinamicamente utilizem armazenamento SSD no Google Cloud por padrão. Qual objeto do Kubernetes ele deve configurar?
R: StorageClass

11) Um Pod no seu cluster está preso no estado Pending. Você verificou os logs e a rede, mas o Pod ainda não é agendado. Qual é a próxima etapa a ser investigada?
R: Disponibilidade de recursos do Node e eventos do scheduler


12) Qual das opções a seguir é uma prática recomendada para garantir uma distribuição confiável do tráfego entre vários nós do control plane?
R: Configurar um balanceador de carga do tipo pass-through para TCP

13) Seu cluster está apresentando alta latência nas respostas dos serviços. Você suspeita que o problema abranja vários microsserviços. Qual ferramenta de observabilidade seria a mais adequada para rastrear as solicitações entre esses serviços?
R: Jaeger, fiquei em dúvida em relação ao Metric Server

14) Qual é a finalidade de um Service "headless" no Kubernetes?
R: Um Service sem interface (headless) no Kubernetes é usado para descobrir diretamente os endereços IP individuais de cada Pod, sem passar por um balanceador de carga ou por um único endereço IP (ClusterIP). Isso permite omitir o ClusterIP e o balanceamento de carga, possibilitando o acesso direto aos endereços IP dos Pods.


15) O que o Kubernetes espera das aplicações para garantir melhor escalabilidade e resiliência?
R: As aplicações devem ser projetadas como microsserviços transitórios e desacoplados

16) Qual é um motivo válido para implantar o Kubernetes no local, em vez de na nuvem?
Selecione todas as respostas que se aplicam.
R:
b.Maior segurança
c.Soberania dos dados
d.Menos latência de rede

17) Sua aplicação web apresenta picos imprevisíveis de tráfego. Qual recurso do Kubernetes você configuraria para adicionar ou remover automaticamente os Pods?
R: Autoscaler de Pods horizontais

18) Um desenvolvedor deseja direcionar o tráfego para duas versões de um aplicativo (v1 e v2) para fins de teste. Ele precisa enviar 80% do tráfego para a v1 e 20% para a v2. Qual recurso ele deve usar?
R: API do Gateway com uma HTTPRoute que define a divisão ponderada do tráfego (chutei)

19) Sua equipe precisa ampliar o Kubernetes com uma nova API que ofereça suporte a uma lógica de autenticação personalizada e a operações avançadas não RESTful. Qual abordagem você deve escolher?
R: APIs agregadas

20) Qual componente do Kubernetes é executado em cada nó e gerencia as regras locais do firewall para rotear o tráfego dos Services?
R: kube-proxy

21) Você está investigando um problema de conectividade entre Pods nos nós. Você confirma que cada Pod possui um endereço IP, mas eles não conseguem se comunicar entre si. Qual é o problema mais provável?
R: O plug-in CNI ou a rede de sobreposição não está configurado corretamente

22) Sua organização exige que nenhum contêiner seja executado como usuário root. Qual das configurações a seguir garantiria o cumprimento dessa exigência?
R: runAsNonRoot: true

23) Um aplicativo em execução no Kubernetes espera que sua configuração seja fornecida em um arquivo chamado app.conf. Qual método é o mais adequado?
R: Armazene a configuração em um ConfigMap e monte-o como um arquivo de volume chamado 'app.conf'

24) Um operador de cluster habilita a opção --enable-aggregator-routing=true no kube-apiserver. Que funcionalidade isso habilita?
R: Suporte a APIs agregadas

25) Qual é o principal objetivo da rede do Kubernetes?
R: Para conectar microsserviços de forma segura entre diferentes nós
```
