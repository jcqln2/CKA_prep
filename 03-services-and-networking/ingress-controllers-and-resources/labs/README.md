# Lab: Know how to use Ingress controllers and Ingress resources

## Goal

Route external HTTP traffic to a Service via Ingress.

## Setup

1. Use your practice cluster (document in [shared/cluster-contexts.md](../../../shared/cluster-contexts.md)).
2. Create a dedicated namespace if you prefer: `kubectl create ns cka-lab`

## Steps

<!-- Complete during practice — do not peek at solutions online until timed redo -->

1. Review placeholder files in this directory (if any).
2. Complete all `TODO` items.
3. Apply and verify.

## Verify

- `kubectl get ingress`
- `curl -H 'Host: app.example.com' http://<ingress-ip>`

## Cleanup

```bash
kubectl delete -f . --ignore-not-found
# Or: kubectl delete ns cka-lab
```
