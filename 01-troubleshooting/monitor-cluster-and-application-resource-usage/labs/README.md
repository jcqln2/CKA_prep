# Lab: Monitor cluster and application resource usage

## Goal

Deploy a workload that exceeds limits; observe monitoring output.

## Setup

1. Use your practice cluster (document in [shared/cluster-contexts.md](../../../shared/cluster-contexts.md)).
2. Create a dedicated namespace if you prefer: `kubectl create ns cka-lab`

## Steps

<!-- Complete during practice — do not peek at solutions online until timed redo -->

1. Review placeholder files in this directory (if any).
2. Complete all `TODO` items.
3. Apply and verify.

## Verify

- `kubectl top nodes`
- `kubectl top pods`
- `kubectl describe pod <name>`

## Cleanup

```bash
kubectl delete -f . --ignore-not-found
# Or: kubectl delete ns cka-lab
```
