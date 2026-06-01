# CKA Prep

Study repository for the [Certified Kubernetes Administrator (CKA)](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/) exam. Content is organized by official exam domains and competencies, ordered by exam weight so high-impact areas appear first.

## Exam snapshot

| Item | Detail |
|------|--------|
| Format | Online, proctored, performance-based (command line) |
| Duration | 2 hours |
| Kubernetes version | v1.34 (verify on exam day) |
| Pass score | 66% — confirm in the [Candidate Handbook](https://docs.linuxfoundation.org/tc-docs/certification/lf-handbook2) before scheduling |

## Domains (by weight)

| Weight | Domain | Folder |
|--------|--------|--------|
| 30% | Troubleshooting | [01-troubleshooting](01-troubleshooting/) |
| 25% | Cluster Architecture, Installation & Configuration | [02-cluster-architecture-installation-configuration](02-cluster-architecture-installation-configuration/) |
| 20% | Services & Networking | [03-services-and-networking](03-services-and-networking/) |
| 15% | Workloads & Scheduling | [04-workloads-and-scheduling](04-workloads-and-scheduling/) |
| 10% | Storage | [05-storage](05-storage/) |

## How to use this repo

1. Open a competency folder and read its `README.md` checklist.
2. Run the lab in `labs/` (complete the placeholder manifests or scenario drills).
3. Redo the lab **timed** without notes — exam pace matters.
4. Log sessions in [docs/study-log.md](docs/study-log.md).
5. Use [shared/kubectl-cheatsheet.md](shared/kubectl-cheatsheet.md) during drills, then wean off it.

## External practice

- Official curriculum and tips: [docs/exam-resources.md](docs/exam-resources.md)
- Exam simulator (included with CKA purchase): [killer.sh](https://killer.sh/) — use for full exam runs; this repo focuses on per-competency drills.

## Shared resources

- [kubectl cheatsheet](shared/kubectl-cheatsheet.md)
- [Cluster contexts](shared/cluster-contexts.md) — document your local practice clusters here
