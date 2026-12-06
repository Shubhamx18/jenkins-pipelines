# Diagnosing a failed Jenkins build

| Symptom | Likely issue | Safe check |
| --- | --- | --- |
| `checkout scm` fails | SCM credentials, branch, network or repository URL | Review SCM checkout stage and repository permission |
| `git: command not found` | Git absent on build agent | Check installed Git on the agent |
| `not a Git working tree` | Checkout did not run or shell is in wrong directory | Confirm `checkout scm` and current workspace |
| Jenkinsfile missing | Wrong Script Path or branch | Check pipeline configuration in Jenkins |
| Shell syntax validation fails | Script typo or unsupported shell | Run `bash -n scripts/SCRIPT.sh` locally |
| Build times out | Agent unavailable or SCM service slow | Review queue, node availability, and checkout logs |

## Investigation order

1. Check which stage first failed.
2. Verify agent labels and whether an executor is available.
3. Confirm the repository, branch and Jenkins Script Path.
4. Inspect only the necessary console lines; do not copy secrets into issues.
5. Reproduce shell failures locally without modifying the deployment environment.

This lab is intentionally non-deploying. A passing diagnostic job does not prove a separate production pipeline is safe.
