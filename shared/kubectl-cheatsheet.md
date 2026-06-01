# kubectl Cheatsheet (CKA)

High-yield commands for timed practice. Prefer `kubectl explain <resource>.<field>` during the exam over memorizing every field.

## Context and namespaces

```bash
kubectl config get-contexts
kubectl config use-context <name>
kubectl config set-context --current --namespace=<ns>
kubectl get ns
kubectl create ns <name>
```

## Imperative resources (exam speed)

```bash
# Pod
kubectl run <name> --image=<image> --restart=Never
kubectl run <name> --image=<image> --dry-run=client -o yaml > pod.yaml

# Deployment
kubectl create deployment <name> --image=<image>
kubectl create deployment <name> --image=<image> --replicas=3 --dry-run=client -o yaml > deploy.yaml

# Service
kubectl expose pod <pod> --port=80 --target-port=8080 --name=<svc>
kubectl expose deployment <deploy> --port=80 --type=NodePort

# ConfigMap / Secret from literal
kubectl create configmap <name> --from-literal=key=value
kubectl create secret generic <name> --from-literal=key=value
```

## Apply, edit, scale

```bash
kubectl apply -f <file>
kubectl replace -f <file> --force
kubectl edit <type> <name>
kubectl scale deployment <name> --replicas=5
kubectl autoscale deployment <name> --min=2 --max=10 --cpu-percent=80
```

## Rollouts

```bash
kubectl rollout status deployment/<name>
kubectl rollout history deployment/<name>
kubectl rollout undo deployment/<name>
kubectl rollout undo deployment/<name> --to-revision=2
```

## Debugging

```bash
kubectl get pods -A -o wide
kubectl describe pod <name>
kubectl logs <pod> [-c container] [--previous]
kubectl exec -it <pod> -- /bin/sh
kubectl get events --sort-by='.lastTimestamp'
kubectl top nodes
kubectl top pods
```

## Auth / RBAC

```bash
kubectl auth can-i <verb> <resource> [--as=user] [-n ns]
kubectl create role <name> --verb=get,list --resource=pods
kubectl create rolebinding <name> --role=<role> --serviceaccount=<ns>:<sa>
```

## Nodes and cluster info

```bash
kubectl get nodes
kubectl describe node <name>
kubectl cordon <node>
kubectl drain <node> --ignore-daemonsets --delete-emptydir-data
kubectl uncordon <node>
kubectl cluster-info
kubectl get componentstatuses   # deprecated; may not exist on all clusters
```

## Certificates / kubeadm (control plane nodes)

```bash
sudo kubeadm certs check-expiration
sudo kubeadm certs renew all
sudo kubeadm upgrade plan
sudo kubeadm upgrade apply v1.x.y
```

## Quick YAML from running object

```bash
kubectl get <type> <name> -o yaml
kubectl get <type> <name> -o jsonpath='{.spec...}'
```
