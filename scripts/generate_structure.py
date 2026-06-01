#!/usr/bin/env python3
"""Generate CKA prep competency folders. Run once from repo root."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DOMAINS = [
    {
        "dir": "01-troubleshooting",
        "title": "Troubleshooting",
        "weight": "30%",
        "competencies": [
            {
                "slug": "troubleshoot-clusters-and-nodes",
                "title": "Troubleshoot clusters and nodes",
                "checklist": [
                    "Identify node NotReady / pressure conditions",
                    "Inspect kubelet status and logs on worker nodes",
                    "Verify node resources (CPU, memory, disk, PID)",
                    "Use kubectl describe node and cluster-info",
                ],
                "objects": ["Node", "kubelet", "container runtime"],
                "lab_type": "scenario",
                "lab_goal": "Diagnose a simulated node or cluster connectivity issue.",
                "lab_verify": ["kubectl get nodes", "kubectl describe node <name>", "journalctl -u kubelet (on node)"],
                "manifests": [],
            },
            {
                "slug": "troubleshoot-cluster-components",
                "title": "Troubleshoot cluster components",
                "checklist": [
                    "Check control plane static pods / manifests",
                    "Verify API server, scheduler, controller-manager health",
                    "Inspect etcd membership and health (where applicable)",
                    "Review component logs and events",
                ],
                "objects": ["kube-apiserver", "kube-scheduler", "kube-controller-manager", "etcd"],
                "lab_type": "scenario",
                "lab_goal": "Trace a failing control plane or system component.",
                "lab_verify": ["kubectl get pods -n kube-system", "kubectl get --raw /healthz?verbose"],
                "manifests": [],
            },
            {
                "slug": "monitor-cluster-and-application-resource-usage",
                "title": "Monitor cluster and application resource usage",
                "checklist": [
                    "Use kubectl top for nodes and pods (metrics-server)",
                    "Interpret resource requests and limits",
                    "Identify OOMKilled and CPU throttling",
                    "Use describe and events for resource pressure",
                ],
                "objects": ["metrics-server", "ResourceQuota", "LimitRange"],
                "lab_type": "yaml",
                "lab_goal": "Deploy a workload that exceeds limits; observe monitoring output.",
                "lab_verify": ["kubectl top nodes", "kubectl top pods", "kubectl describe pod <name>"],
                "manifests": [
                    ("resource-heavy-pod.yaml", """# TODO: Complete during practice
# Create a Pod with requests/limits that trigger monitoring signals
apiVersion: v1
kind: Pod
metadata:
  name: resource-demo
  namespace: default
  labels:
    app: resource-demo
spec:
  containers:
  - name: app
    image: nginx:1.25
    resources:
      requests:
        memory: "64Mi"
        cpu: "100m"
      limits:
        memory: "128Mi"   # TODO: adjust to reproduce OOM or throttling
        cpu: "200m"
"""),
                ],
            },
            {
                "slug": "manage-and-evaluate-container-output-streams",
                "title": "Manage and evaluate container output streams",
                "checklist": [
                    "kubectl logs with -c, --previous, -f",
                    "Debug CrashLoopBackOff and exit codes",
                    "Use kubectl exec for interactive debugging",
                    "Correlate logs with events and probes",
                ],
                "objects": ["Pod", "Container", "livenessProbe", "readinessProbe"],
                "lab_type": "yaml",
                "lab_goal": "Break a pod intentionally; recover using logs and probes.",
                "lab_verify": ["kubectl logs <pod> --previous", "kubectl describe pod <pod>"],
                "manifests": [
                    ("failing-pod.yaml", """# TODO: Complete during practice
# Pod that fails probes or exits — fix command, probes, or image
apiVersion: v1
kind: Pod
metadata:
  name: log-demo
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "echo starting; sleep 5; exit 1"]  # TODO: change to stable workload
    livenessProbe:
      exec:
        command: ["true"]  # TODO: align probe with container behavior
      initialDelaySeconds: 2
      periodSeconds: 5
"""),
                ],
            },
            {
                "slug": "troubleshoot-services-and-networking",
                "title": "Troubleshoot services and networking",
                "checklist": [
                    "Verify Service selectors and Endpoints",
                    "Test DNS resolution (CoreDNS)",
                    "Debug NetworkPolicy blocking traffic",
                    "Check Ingress / Gateway API routing",
                ],
                "objects": ["Service", "Endpoints", "NetworkPolicy", "Ingress"],
                "lab_type": "yaml",
                "lab_goal": "Fix broken service connectivity or DNS in a lab namespace.",
                "lab_verify": ["kubectl get endpoints", "kubectl run tmp --rm -it --image=busybox -- wget -qO- http://<svc>"],
                "manifests": [
                    ("broken-service.yaml", """# TODO: Complete during practice
# Service selector mismatch — fix labels so Endpoints populate
apiVersion: v1
kind: Pod
metadata:
  name: net-demo
  labels:
    app: net-demo
spec:
  containers:
  - name: app
    image: nginx:1.25
    ports:
    - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: net-demo-svc
spec:
  selector:
    app: wrong-label  # TODO: fix selector
  ports:
  - port: 80
    targetPort: 80
"""),
                ],
            },
        ],
    },
    {
        "dir": "02-cluster-architecture-installation-configuration",
        "title": "Cluster Architecture, Installation & Configuration",
        "weight": "25%",
        "competencies": [
            {
                "slug": "manage-rbac",
                "title": "Manage role based access control (RBAC)",
                "checklist": [
                    "Create Role / ClusterRole with verbs and resources",
                    "Bind subjects with RoleBinding / ClusterRoleBinding",
                    "Test with kubectl auth can-i",
                    "Use ServiceAccounts for workloads",
                ],
                "objects": ["Role", "ClusterRole", "RoleBinding", "ClusterRoleBinding", "ServiceAccount"],
                "lab_type": "yaml",
                "lab_goal": "Grant least-privilege access to a ServiceAccount in a namespace.",
                "lab_verify": ["kubectl auth can-i list pods --as=system:serviceaccount:default:demo-sa"],
                "manifests": [
                    ("rbac.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: ServiceAccount
metadata:
  name: demo-sa
  namespace: default
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: default
rules: []  # TODO: allow get, list, watch on pods
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: read-pods
  namespace: default
subjects: []  # TODO: bind demo-sa
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: pod-reader
"""),
                ],
            },
            {
                "slug": "prepare-infrastructure-for-kubernetes",
                "title": "Prepare underlying infrastructure for installing a Kubernetes cluster",
                "checklist": [
                    "Configure container runtime (containerd/CRI-O)",
                    "Disable swap, load kernel modules, sysctl",
                    "Open required ports (control plane / workers)",
                    "Plan networking (CIDR, CNI)",
                ],
                "objects": ["containerd", "kubelet", "kubeadm", "CNI"],
                "lab_type": "scenario",
                "lab_goal": "Document or practice pre-flight checks on a Linux host for kubeadm.",
                "lab_verify": ["swapoff -a", "modprobe br_netfilter", "crictl info"],
                "manifests": [],
            },
            {
                "slug": "create-and-manage-clusters-with-kubeadm",
                "title": "Create and manage Kubernetes clusters using kubeadm",
                "checklist": [
                    "kubeadm init / join control plane and workers",
                    "Upload certificates and manage kubeconfig",
                    "Reset and re-join nodes when needed",
                    "Understand bootstrap token flow",
                ],
                "objects": ["kubeadm", "kubelet", "bootstrap token"],
                "lab_type": "scenario",
                "lab_goal": "Walk through kubeadm init and join on lab VMs (or document steps).",
                "lab_verify": ["kubeadm token list", "kubectl get nodes"],
                "manifests": [],
            },
            {
                "slug": "manage-kubernetes-cluster-lifecycle",
                "title": "Manage the lifecycle of Kubernetes clusters",
                "checklist": [
                    "kubeadm upgrade plan / apply",
                    "Drain, cordon, uncordon nodes",
                    "Backup etcd (where applicable)",
                    "Rotate certificates before expiry",
                ],
                "objects": ["kubeadm", "etcd", "Node"],
                "lab_type": "scenario",
                "lab_goal": "Practice node drain and kubeadm upgrade workflow (lab cluster).",
                "lab_verify": ["kubectl drain <node> --ignore-daemonsets", "kubeadm upgrade plan"],
                "manifests": [],
            },
            {
                "slug": "highly-available-control-plane",
                "title": "Implement and configure a highly-available control plane",
                "checklist": [
                    "Stacked etcd vs external etcd topology",
                    "Multiple control plane nodes behind load balancer",
                    "kubeadm join for additional control plane members",
                    "Verify API server endpoint stability",
                ],
                "objects": ["kube-apiserver", "etcd", "load balancer"],
                "lab_type": "scenario",
                "lab_goal": "Study HA topology; diagram stacked vs external etcd.",
                "lab_verify": ["kubectl get endpoints -n default kubernetes"],
                "manifests": [],
            },
            {
                "slug": "helm-and-kustomize",
                "title": "Use Helm and Kustomize to install cluster components",
                "checklist": [
                    "helm install / upgrade / rollback",
                    "Author kustomization.yaml with bases and patches",
                    "Use overlays for environment differences",
                    "Verify released resources in cluster",
                ],
                "objects": ["Helm chart", "Kustomization", "Release"],
                "lab_type": "yaml",
                "lab_goal": "Install a chart with Helm; patch resources with Kustomize.",
                "lab_verify": ["helm list", "kubectl kustomize <dir> | kubectl apply -f -"],
                "manifests": [
                    ("kustomization.yaml", """# TODO: Complete during practice
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: helm-kustomize-lab
resources: []  # TODO: add a base deployment manifest
# patches: []
# commonLabels:
#   env: lab
"""),
                ],
            },
            {
                "slug": "extension-interfaces-cni-csi-cri",
                "title": "Understand extension interfaces (CNI, CSI, CRI, etc.)",
                "checklist": [
                    "Explain CNI pod networking role",
                    "Explain CSI volume attach/mount flow",
                    "Identify CRI-compatible runtimes",
                    "Locate CNI/CRI config on nodes",
                ],
                "objects": ["CNI", "CSI", "CRI", "StorageClass"],
                "lab_type": "scenario",
                "lab_goal": "Map cluster networking and storage plugins to extension interfaces.",
                "lab_verify": ["kubectl get csidrivers", "ls /etc/cni/net.d (on node)"],
                "manifests": [],
            },
            {
                "slug": "crds-and-operators",
                "title": "Understand CRDs, install and configure operators",
                "checklist": [
                    "Define or apply a CustomResourceDefinition",
                    "Create custom resource instances",
                    "Install an operator (OLM or manifest)",
                    "Verify operator-managed resources",
                ],
                "objects": ["CustomResourceDefinition", "CustomResource", "Operator"],
                "lab_type": "yaml",
                "lab_goal": "Apply a minimal CRD and custom resource; observe API extension.",
                "lab_verify": ["kubectl get crd", "kubectl get <plural>"],
                "manifests": [
                    ("crd-example.yaml", """# TODO: Complete during practice — minimal CRD skeleton
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  name: widgets.example.com
spec:
  group: example.com
  names:
    kind: Widget
    plural: widgets
    singular: widget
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
              size:
                type: string  # TODO: add required fields
"""),
                ],
            },
        ],
    },
    {
        "dir": "03-services-and-networking",
        "title": "Services & Networking",
        "weight": "20%",
        "competencies": [
            {
                "slug": "pod-connectivity",
                "title": "Understand connectivity between Pods",
                "checklist": [
                    "Pod IP assignment per node CNI",
                    "Cluster DNS for service discovery",
                    "Test pod-to-pod connectivity across nodes",
                    "Use netshoot / busybox for probes",
                ],
                "objects": ["Pod", "CNI", "Service"],
                "lab_type": "yaml",
                "lab_goal": "Deploy two pods and verify L3/L4 connectivity.",
                "lab_verify": ["kubectl exec <pod-a> -- ping -c 2 <pod-b-ip>"],
                "manifests": [
                    ("pods.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: Pod
metadata:
  name: net-a
  labels:
    role: net-test
spec:
  containers:
  - name: app
    image: nicolaka/netshoot
    command: ["sleep", "3600"]
---
apiVersion: v1
kind: Pod
metadata:
  name: net-b
  labels:
    role: net-test
spec:
  containers:
  - name: app
    image: nicolaka/netshoot
    command: ["sleep", "3600"]
"""),
                ],
            },
            {
                "slug": "network-policies",
                "title": "Define and enforce Network Policies",
                "checklist": [
                    "Default deny ingress/egress patterns",
                    "Allow DNS egress (kube-system / CoreDNS)",
                    "Select pods with matchLabels",
                    "Verify policy with test pods",
                ],
                "objects": ["NetworkPolicy"],
                "lab_type": "yaml",
                "lab_goal": "Implement deny-all plus allow specific ingress/egress.",
                "lab_verify": ["kubectl get networkpolicy", "test curl between labeled pods"],
                "manifests": [
                    ("network-policy.yaml", """# TODO: Complete during practice
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-all
spec:
  podSelector: {}  # all pods in namespace
  policyTypes:
  - Ingress
  - Egress
  # TODO: add rules to allow DNS (udp/53) and required app traffic
"""),
                ],
            },
            {
                "slug": "service-types-and-endpoints",
                "title": "Use ClusterIP, NodePort, LoadBalancer service types and endpoints",
                "checklist": [
                    "Create ClusterIP, NodePort, LoadBalancer Services",
                    "Understand Endpoints / EndpointSlice",
                    "Headless services for direct pod DNS",
                    "Fix selector mismatches",
                ],
                "objects": ["Service", "Endpoints", "EndpointSlice"],
                "lab_type": "yaml",
                "lab_goal": "Expose a deployment via multiple service types.",
                "lab_verify": ["kubectl get svc,endpoints", "curl via ClusterIP and NodePort"],
                "manifests": [
                    ("services.yaml", """# TODO: Complete during practice
apiVersion: apps/v1
kind: Deployment
metadata:
  name: svc-demo
spec:
  replicas: 2
  selector:
    matchLabels:
      app: svc-demo
  template:
    metadata:
      labels:
        app: svc-demo
    spec:
      containers:
      - name: nginx
        image: nginx:1.25
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: svc-demo-clusterip
spec:
  type: ClusterIP  # TODO: add NodePort service variant
  selector:
    app: svc-demo
  ports:
  - port: 80
    targetPort: 80
"""),
                ],
            },
            {
                "slug": "gateway-api-ingress-traffic",
                "title": "Use the Gateway API to manage Ingress traffic",
                "checklist": [
                    "GatewayClass, Gateway, HTTPRoute resources",
                    "Attach routes to backends (Services)",
                    "Compare Gateway API vs classic Ingress",
                    "Verify traffic reaches workloads",
                ],
                "objects": ["GatewayClass", "Gateway", "HTTPRoute"],
                "lab_type": "yaml",
                "lab_goal": "Install Gateway API CRDs (if needed) and route HTTP traffic.",
                "lab_verify": ["kubectl get gateway,httproute", "curl -H 'Host: demo.local' http://<gateway-ip>"],
                "manifests": [
                    ("httproute.yaml", """# TODO: Complete during practice — requires Gateway API CRDs in cluster
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: demo-route
spec:
  parentRefs: []  # TODO: reference Gateway
  hostnames:
  - demo.local
  rules:
  - matches:
    - path:
        type: PathPrefix
        value: /
    backendRefs: []  # TODO: reference Service and port
"""),
                ],
            },
            {
                "slug": "ingress-controllers-and-resources",
                "title": "Know how to use Ingress controllers and Ingress resources",
                "checklist": [
                    "Install or use existing Ingress controller",
                    "Define Ingress rules (host, path, backend)",
                    "TLS secrets for HTTPS",
                    "Annotate for controller-specific behavior",
                ],
                "objects": ["Ingress", "IngressClass"],
                "lab_type": "yaml",
                "lab_goal": "Route external HTTP traffic to a Service via Ingress.",
                "lab_verify": ["kubectl get ingress", "curl -H 'Host: app.example.com' http://<ingress-ip>"],
                "manifests": [
                    ("ingress.yaml", """# TODO: Complete during practice
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: demo-ingress
spec:
  ingressClassName: nginx  # TODO: match your controller
  rules:
  - host: app.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: svc-demo-clusterip  # TODO: create backend service first
            port:
              number: 80
"""),
                ],
            },
            {
                "slug": "coredns",
                "title": "Understand and use CoreDNS",
                "checklist": [
                    "Locate CoreDNS pods and ConfigMap",
                    "Debug cluster.local resolution",
                    "Stub domains and hosts plugin",
                    "Service discovery A/AAAA records",
                ],
                "objects": ["CoreDNS", "ConfigMap kube-system/coredns"],
                "lab_type": "yaml",
                "lab_goal": "Query DNS from a pod; customize CoreDNS ConfigMap (lab only).",
                "lab_verify": ["kubectl get pods -n kube-system -l k8s-app=kube-dns", "nslookup kubernetes.default"],
                "manifests": [
                    ("dns-test-pod.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: Pod
metadata:
  name: dns-test
spec:
  containers:
  - name: test
    image: busybox:1.36
    command: ["sleep", "3600"]
# Run: kubectl exec dns-test -- nslookup kubernetes.default
"""),
                ],
            },
        ],
    },
    {
        "dir": "04-workloads-and-scheduling",
        "title": "Workloads & Scheduling",
        "weight": "15%",
        "competencies": [
            {
                "slug": "deployments-rolling-updates-rollbacks",
                "title": "Understand application deployments and rolling updates and rollbacks",
                "checklist": [
                    "Create and scale Deployments",
                    "Rolling update maxSurge / maxUnavailable",
                    "kubectl rollout status / history / undo",
                    "Record change cause for revisions",
                ],
                "objects": ["Deployment", "ReplicaSet"],
                "lab_type": "yaml",
                "lab_goal": "Perform rolling update and rollback to a prior revision.",
                "lab_verify": ["kubectl rollout history deployment/<name>", "kubectl rollout undo deployment/<name>"],
                "manifests": [
                    ("deployment.yaml", """# TODO: Complete during practice
apiVersion: apps/v1
kind: Deployment
metadata:
  name: rollout-demo
  annotations:
    kubernetes.io/change-cause: "v1 initial"
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1        # TODO: tune for lab
      maxUnavailable: 0
  selector:
    matchLabels:
      app: rollout-demo
  template:
    metadata:
      labels:
        app: rollout-demo
    spec:
      containers:
      - name: app
        image: nginx:1.25  # TODO: change image tag to trigger rollout
        ports:
        - containerPort: 80
"""),
                ],
            },
            {
                "slug": "configmaps-and-secrets",
                "title": "Use ConfigMaps and Secrets to configure applications",
                "checklist": [
                    "Create ConfigMap and Secret",
                    "Mount as volumes and env vars",
                    "Immutable secrets (where used)",
                    "Update workloads to pick up changes",
                ],
                "objects": ["ConfigMap", "Secret"],
                "lab_type": "yaml",
                "lab_goal": "Configure a pod using ConfigMap and Secret.",
                "lab_verify": ["kubectl exec <pod> -- env | grep DEMO", "kubectl get cm,secret"],
                "manifests": [
                    ("config.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  APP_MODE: "production"  # TODO: add keys
---
apiVersion: v1
kind: Secret
metadata:
  name: app-secret
type: Opaque
stringData:
  API_KEY: "changeme"  # TODO: use opaque / tls type as appropriate
---
apiVersion: v1
kind: Pod
metadata:
  name: config-demo
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "env && sleep 3600"]
    env: []  # TODO: envFrom configMapRef and secretKeyRef
"""),
                ],
            },
            {
                "slug": "workload-autoscaling",
                "title": "Configure workload autoscaling",
                "checklist": [
                    "HorizontalPodAutoscaler metrics (CPU, custom)",
                    "metrics-server requirement",
                    "Scale Deployment based on utilization",
                    "Describe HPA status and events",
                ],
                "objects": ["HorizontalPodAutoscaler", "metrics-server"],
                "lab_type": "yaml",
                "lab_goal": "Create HPA targeting a Deployment; generate load to scale.",
                "lab_verify": ["kubectl get hpa", "kubectl describe hpa <name>"],
                "manifests": [
                    ("hpa.yaml", """# TODO: Complete during practice — requires metrics-server
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: demo-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: rollout-demo  # TODO: point to your deployment
  minReplicas: 1
  maxReplicas: 5
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 50  # TODO: adjust
"""),
                ],
            },
            {
                "slug": "robust-self-healing-deployments",
                "title": "Primitives for robust, self-healing application deployments",
                "checklist": [
                    "ReplicaSet / Deployment self-healing",
                    "Liveness vs readiness probes",
                    "PodDisruptionBudget for availability",
                    "Resource requests for scheduling quality",
                ],
                "objects": ["Deployment", "PodDisruptionBudget", "Probe"],
                "lab_type": "yaml",
                "lab_goal": "Add probes and PDB; verify rescheduling on failure.",
                "lab_verify": ["kubectl get pdb", "kubectl delete pod <name> && watch replacement"],
                "manifests": [
                    ("pdb.yaml", """# TODO: Complete during practice
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: rollout-demo-pdb
spec:
  minAvailable: 2  # TODO: align with replica count
  selector:
    matchLabels:
      app: rollout-demo
"""),
                ],
            },
            {
                "slug": "pod-admission-and-scheduling",
                "title": "Configure Pod admission and scheduling",
                "checklist": [
                    "Requests and limits on containers",
                    "nodeSelector, nodeAffinity, podAffinity/antiAffinity",
                    "Taints and tolerations",
                    "PriorityClass and ResourceQuota (basics)",
                ],
                "objects": ["nodeSelector", "affinity", "Taint", "Toleration"],
                "lab_type": "yaml",
                "lab_goal": "Schedule pods using affinity and tolerations.",
                "lab_verify": ["kubectl get pods -o wide", "kubectl describe pod <name> | grep -A5 Events"],
                "manifests": [
                    ("scheduled-pod.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: Pod
metadata:
  name: scheduled-demo
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms: []  # TODO: match node labels
  tolerations: []  # TODO: tolerate a taint if present
  containers:
  - name: app
    image: nginx:1.25
    resources:
      requests:
        cpu: "100m"
        memory: "128Mi"
"""),
                ],
            },
        ],
    },
    {
        "dir": "05-storage",
        "title": "Storage",
        "weight": "10%",
        "competencies": [
            {
                "slug": "storage-classes-dynamic-provisioning",
                "title": "Implement storage classes and dynamic volume provisioning",
                "checklist": [
                    "Define StorageClass with provisioner",
                    "Default StorageClass annotation",
                    "Dynamic PVC provisioning flow",
                    "volumeBindingMode WaitForFirstConsumer",
                ],
                "objects": ["StorageClass", "PersistentVolumeClaim"],
                "lab_type": "yaml",
                "lab_goal": "Create StorageClass and PVC; confirm dynamic PV.",
                "lab_verify": ["kubectl get sc,pvc,pv", "kubectl describe pvc <name>"],
                "manifests": [
                    ("storageclass.yaml", """# TODO: Complete during practice — provisioner must exist in cluster
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: lab-sc
provisioner: kubernetes.io/no-provisioner  # TODO: set real provisioner (e.g. rancher.io/local-path)
volumeBindingMode: WaitForFirstConsumer
reclaimPolicy: Delete
"""),
                ],
            },
            {
                "slug": "volume-types-access-modes-reclaim-policies",
                "title": "Configure volume types, access modes and reclaim policies",
                "checklist": [
                    "RWO vs ROX vs RWX access modes",
                    "ReclaimPolicy Retain vs Delete vs Recycle",
                    "Volume types: emptyDir, hostPath, CSI",
                    "Match access mode to storage backend",
                ],
                "objects": ["PersistentVolume", "accessModes", "reclaimPolicy"],
                "lab_type": "yaml",
                "lab_goal": "Create static PV with Retain policy and bound PVC.",
                "lab_verify": ["kubectl get pv -o custom-columns=NAME:.metadata.name,POLICY:.spec.persistentVolumeReclaimPolicy,MODE:.spec.accessModes"],
                "manifests": [
                    ("static-pv.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: PersistentVolume
metadata:
  name: lab-pv
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce  # TODO: try ReadWriteMany if backend supports
  persistentVolumeReclaimPolicy: Retain
  storageClassName: manual
  hostPath:
    path: /tmp/lab-data  # TODO: use CSI/path appropriate for lab
"""),
                ],
            },
            {
                "slug": "persistent-volumes-and-claims",
                "title": "Manage persistent volumes and persistent volume claims",
                "checklist": [
                    "Create PVC and bind to PV or StorageClass",
                    "Mount PVC in Pod volume",
                    "Expand PVC (where supported)",
                    "Troubleshoot Pending PVCs",
                ],
                "objects": ["PersistentVolume", "PersistentVolumeClaim", "volumeMounts"],
                "lab_type": "yaml",
                "lab_goal": "Bind PVC to workload and verify data persistence.",
                "lab_verify": ["kubectl get pv,pvc", "kubectl exec <pod> -- ls /data"],
                "manifests": [
                    ("pvc-pod.yaml", """# TODO: Complete during practice
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: lab-pvc
spec:
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 500Mi
  storageClassName: ""  # TODO: set StorageClass name
---
apiVersion: v1
kind: Pod
metadata:
  name: pvc-demo
spec:
  containers:
  - name: app
    image: nginx:1.25
    volumeMounts:
    - name: data
      mountPath: /data
  volumes:
  - name: data
    persistentVolumeClaim:
      claimName: lab-pvc
"""),
                ],
            },
        ],
    },
]


def write_domain_readme(domain: dict) -> None:
    path = ROOT / domain["dir"] / "README.md"
    lines = [
        f"# {domain['title']}",
        "",
        f"**Exam weight:** {domain['weight']}",
        "",
        "## Competencies",
        "",
    ]
    for i, c in enumerate(domain["competencies"], 1):
        lines.append(f"{i}. [{c['title']}]({c['slug']}/)")
    lines.extend([
        "",
        "## Suggested practice order",
        "",
        "Work top to bottom, or prioritize competencies you have not timed yet.",
        "",
    ])
    for c in domain["competencies"]:
        lines.append(f"- [{c['slug']}]({c['slug']}/)")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def write_competency(domain_dir: str, comp: dict) -> None:
    base = ROOT / domain_dir / comp["slug"]
    base.mkdir(parents=True, exist_ok=True)

    checklist_md = "\n".join(f"- [ ] {item}" for item in comp["checklist"])
    objects = ", ".join(f"`{o}`" for o in comp["objects"])

    readme = f"""# {comp['title']}

**Official competency:** {comp['title']}

## Practice checklist

{checklist_md}

## Key API objects / tools

{objects}

## Labs

See [labs/](labs/) for hands-on practice.
"""
    (base / "README.md").write_text(readme)

    labs = base / "labs"
    labs.mkdir(exist_ok=True)

    verify_lines = "\n".join(f"- `{cmd}`" for cmd in comp["lab_verify"])
    lab_readme = f"""# Lab: {comp['title']}

## Goal

{comp['lab_goal']}

## Setup

1. Use your practice cluster (document in [shared/cluster-contexts.md](../../../shared/cluster-contexts.md)).
2. Create a dedicated namespace if you prefer: `kubectl create ns cka-lab`

## Steps

<!-- Complete during practice — do not peek at solutions online until timed redo -->

1. Review placeholder files in this directory (if any).
2. Complete all `TODO` items.
3. Apply and verify.

## Verify

{verify_lines}

## Cleanup

```bash
kubectl delete -f . --ignore-not-found
# Or: kubectl delete ns cka-lab
```
"""
    (labs / "README.md").write_text(lab_readme)

    if comp["lab_type"] == "scenario":
        scenario = f"""# Scenario drill: {comp['title']}

Timed troubleshooting exercise (no manifest required).

## Scenario

<!-- Describe a broken state you will simulate, e.g. node NotReady, CrashLoopBackOff -->

1. 
2. 
3. 

## Your tasks

- [ ] Identify root cause
- [ ] Apply fix
- [ ] Verify recovery

## Verify

{verify_lines}

## Debrief (fill after drill)

- Root cause:
- Commands used:
- Time to complete:
"""
        (labs / "scenario.md").write_text(scenario)
    else:
        for filename, content in comp["manifests"]:
            (labs / filename).write_text(content)

    notes = base / "notes"
    notes.mkdir(exist_ok=True)
    (notes / ".gitkeep").write_text("")


def main() -> None:
    for domain in DOMAINS:
        write_domain_readme(domain)
        for comp in domain["competencies"]:
            write_competency(domain["dir"], comp)
    print(f"Generated structure under {ROOT}")


if __name__ == "__main__":
    main()
