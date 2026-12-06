# Jenkins stage integration (example only)

Once the build artifact exists, a Jenkins pipeline may run the helper in a `sh` step, archive the artifact and JSON manifest with `archiveArtifacts`, and verify both after transfer.

- Keep Jenkins credentials out of artifacts and console output.
- Avoid reusing a stored checksum as proof that an untrusted build is authentic.
- SHA-256 can detect accidental modifications only when the expected digest is protected.
- This lab does not alter pipeline definitions or perform CI jobs.
