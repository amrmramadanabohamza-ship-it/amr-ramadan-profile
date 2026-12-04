# Access Control and Change Management

## 1. Access-control objective

Keep repository ownership and write access restricted to the account owner unless another person has a documented operational need. A public repository is readable by everyone; repository visibility is not a substitute for access control.

## 2. Recommended access model

| Role | Recommended access |
|---|---|
| Owner | Full administration; retain owner access |
| Maintainer | Only when a trusted person is responsible for maintaining the project |
| Write | Only for contributors who must push changes |
| Triage | For issue and discussion management without code writes |
| Read | For review-only collaborators |

Review the collaborator list periodically and remove access that is no longer needed. Do not share account credentials or personal access tokens.

## 3. Direct-update workflow

This project is intended to remain easy for a single owner to maintain. Pull requests are not mandatory for routine personal updates if the owner prefers direct commits.

Before committing a change:

1. Confirm the target repository and branch are correct.
2. Review the changed file and ensure no credentials, personal data, or institutional secrets are included.
3. Use a concise commit message describing the change.
4. Keep a backup or a known-good copy before significant workbook changes.
5. Verify the committed file opens and the README links still work.

For changes that affect security settings, access permissions, or deletion of files, pause and review the proposed change before applying it.

## 4. Protected branch baseline

The intended ruleset for the default branch should:

- Target `~DEFAULT_BRANCH`.
- Block branch deletion.
- Block force pushes / non-fast-forward updates.
- Have no bypass actors unless a documented exception is approved.
- Remain in **Active** enforcement state.

This is a target configuration, not a claim that the current ruleset is active. See [GitHub Repository Security Review](github-repository-security-checklist.md) for the observed status and required manual action.

## 5. Change record

Record material changes in `CHANGELOG.md`, including:

- Date and version
- Files added, changed, or removed
- Reason for the change
- Validation performed
- Any known limitations

## 6. Incident response for repository exposure

If a password, API token, private key, or other secret is committed:

1. Revoke or rotate the exposed credential immediately at the issuing service.
2. Check for unauthorized use.
3. Remove the secret from the current files and assess whether history cleanup is required.
4. Do not assume deleting the visible file invalidates a leaked credential.
5. Record the incident without copying the secret into the incident report.

If personal or institutional confidential data is exposed, restrict access where possible, notify the responsible data owner, and follow the institution's incident process.

## 7. Review cadence

- Review collaborators and access after any team change.
- Review security settings quarterly and after account-security incidents.
- Review public files before every significant release.
- Review backup and restore procedures at least twice a year.
