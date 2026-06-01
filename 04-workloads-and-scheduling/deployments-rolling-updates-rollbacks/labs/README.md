# Lab: Understand application deployments and rolling updates and rollbacks

## Goal

Perform rolling update and rollback to a prior revision.

## Setup

1. Use your practice cluster (document in [shared/cluster-contexts.md](../../../shared/cluster-contexts.md)).
2. Create a dedicated namespace if you prefer: `kubectl create ns cka-lab`

## Steps

<!-- Complete during practice — do not peek at solutions online until timed redo -->

1. Review placeholder files in this directory (if any).
2. Complete all `TODO` items.
3. Apply and verify.

## Verify

- `kubectl rollout history deployment/<name>`
- `kubectl rollout undo deployment/<name>`

## Cleanup

```bash
kubectl delete -f . --ignore-not-found
# Or: kubectl delete ns cka-lab
```
