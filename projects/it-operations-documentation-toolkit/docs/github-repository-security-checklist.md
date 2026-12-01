# GitHub Repository Security Configuration

This checklist is an implementation guide. Items are **not considered enabled** until they are checked in GitHub settings and verified.

Repository: `amr-ramadan-profile`
Default branch: `main`

## 1. Protect the GitHub account

- [ ] Enable two-factor authentication (2FA) or a passkey for the GitHub account.
- [ ] Store recovery codes offline in a secure location.
- [ ] Review active sessions and authorized applications; revoke anything unrecognized.
- [ ] Use a unique password managed by a reputable password manager.
- [ ] Keep the primary email account protected with 2FA as well.

## 2. Review repository security features

Open **Repository → Settings → Security** (the exact menu wording may vary).

- [ ] Enable Dependabot alerts, if available.
- [ ] Enable Dependabot security updates, if available.
- [ ] Enable secret scanning, if available for this repository and plan.
- [ ] Enable push protection, if available.
- [ ] Review the repository's security policy and confirm the private vulnerability reporting option is available before advertising it as an active reporting channel.

Do not assume a feature is active merely because it appears in documentation. Verify the toggle and its resulting status in GitHub.

## 3. Protect the `main` branch

Open **Repository → Settings → Rules → Rulesets** or **Branches**, depending on the GitHub interface.

Recommended controls where available:

- [ ] Require a pull request before merging changes into `main`.
- [ ] Require at least one approval only when another trusted reviewer is available. For a solo-maintained repository, do not create a rule that permanently blocks your own work.
- [ ] Block force pushes.
- [ ] Prevent branch deletion.
- [ ] Require status checks only after reliable checks have actually been configured.
- [ ] Consider requiring conversation resolution before merging.

After saving, verify that the rule targets `main` and is active. Avoid enabling settings that make the repository impossible for its owner to maintain.

## 4. Keep public content safe

Never commit or publish:

- Passwords, API keys, access tokens, private keys, recovery codes, or session cookies.
- Real student, staff, customer, or applicant personal information.
- Internal IP addresses, MAC addresses, network diagrams, VPN details, or infrastructure credentials.
- Confidential incident evidence, screenshots, logs, contracts, or institutional records.
- Real asset serial numbers or device identifiers unless publication is explicitly authorized.

Use fictional sample records in public examples. Store real operational records only in an approved private system with access controls.

## 5. If a secret is exposed

1. Revoke or rotate the exposed credential immediately at the service that issued it.
2. Review audit logs and access history for suspicious use.
3. Remove the secret from the repository and prevent it from being reintroduced.
4. Remember that deleting a file in a later commit does not erase the secret from Git history.
5. Notify the affected system owner and follow the organization's incident process.
6. Do not paste the exposed secret into an issue, chat, or public report.

## 6. Verification record

Record each check only after inspecting the live GitHub setting.

| Control | Status | Verified date | Notes |
|---|---|---|---|
| Account 2FA / passkey | Not yet verified | — | Check account settings |
| Dependabot alerts | Not yet verified | — | Check repository security settings |
| Dependabot security updates | Not yet verified | — | Check repository security settings |
| Secret scanning | Not yet verified | — | Availability depends on repository/plan |
| Push protection | Not yet verified | — | Availability depends on repository/plan |
| `main` branch rules | Not yet verified | — | Confirm target and enforcement |

## Security scope and limitations

These measures reduce risk; they do not make a repository or account immune to compromise. No penetration test or independent security audit is represented by this checklist. The project is a documentation toolkit and should not be treated as a certified security product.
