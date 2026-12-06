# Jenkins build diagnostics lab

An isolated Jenkins lab for reviewing build information, validating a workspace, and collecting safe diagnostic evidence. It does **not** build or push images, deploy workloads, or edit existing Jenkinsfiles.

## Requirements

- Jenkins with a Linux agent, Git, Bash and a workspace checked out from SCM
- Pipeline job configured as **Pipeline script from SCM**
- Script path: `jenkins-lab/build-diagnostics/Jenkinsfile`

## Practice

1. Run the Jenkins job. Review the **Checkout**, **Workspace checks**, and **Diagnostics** stages.
2. Confirm that the build summary lists the short Git revision and job/build identifiers without printing credentials.
3. Try the shell checks locally:

```bash
bash jenkins-lab/build-diagnostics/tests/test-scripts.sh
bash jenkins-lab/build-diagnostics/scripts/check-workspace.sh
bash jenkins-lab/build-diagnostics/scripts/report-build-info.sh
```

The script checks require a Git working tree. They do not require a running Jenkins server when invoked locally. See `docs/troubleshooting.md` for common failures.

## Safety

The example intentionally avoids `env`, secret-bearing environment dumps, shell tracing, destructive cleanup, and deployment credentials. It prints only a small allowlist of build metadata.
