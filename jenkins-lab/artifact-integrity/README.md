# Jenkins build artifact integrity lab

Demonstrate generating and verifying SHA-256 digests for artifacts passed between pipeline stages. Runs offline and does not modify any existing Jenkinsfile or deployment.

From this folder:
```bash
python3 scripts/artifact_hash.py create fixtures/sample-output.txt --manifest /tmp/jenkins-artifact-digest.json
python3 scripts/artifact_hash.py verify fixtures/sample-output.txt --manifest /tmp/jenkins-artifact-digest.json
python3 -m unittest discover -s tests -v
```

The manifest contains only the artifact filename, size and SHA-256 digest. This checks integrity, **not provenance/authenticity**. In CI, preserve manifests as archived artifacts and protect the pipeline definition and artifact storage.
