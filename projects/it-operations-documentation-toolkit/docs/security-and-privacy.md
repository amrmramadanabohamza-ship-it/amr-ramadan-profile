# Security and Privacy Baseline

## Objective

Reduce accidental disclosure, unauthorized access, data loss, and operational misuse when adapting this toolkit. This is a baseline, not a guarantee that a system is secure or immune to compromise.

## 1. Public-repository rules

Never commit:
- Passwords, passphrases, API keys, OAuth tokens, cookies, recovery codes, private keys, certificates containing private keys, or database credentials.
- Names, phone numbers, email addresses, student/staff identifiers, attendance, grades, medical or HR information.
- Real device serial numbers, asset tags if sensitive, MAC/IP addresses, Wi-Fi details, network maps, hostnames, VPN details, firewall rules, or security configurations.
- Internal incident reports, vulnerability details, backups, database exports, screenshots of private systems, contracts, quotations, or supplier banking information.
- Any file that the organization has not explicitly approved for public release.

Use fictional data only. If a secret is committed, deleting the file is not enough: revoke/rotate the exposed credential immediately, assess access logs, then remove it from repository history using an approved process.

## 2. Account protection

- Enable GitHub two-factor authentication (2FA), preferably with a passkey or authenticator app; store recovery codes offline in a secure location.
- Use a unique password managed by a reputable password manager.
- Review authorized OAuth apps, GitHub Apps, SSH keys, personal access tokens, and active sessions periodically.
- Prefer fine-grained, short-lived tokens with the minimum required repository permissions. Never paste tokens into chat, code, issues, commits, or screenshots.
- Do not share your GitHub account. Use individual accounts and least-privilege collaborator access.
- Remove access promptly when a collaborator no longer needs it.

## 3. Repository controls

For a public documentation repository:
- Keep the default branch protected where the plan and repository settings support it.
- Require review before merging changes when collaborators are involved.
- Restrict who can push to the default branch.
- Enable vulnerability alerts and Dependabot security updates where available.
- Enable secret scanning and push protection where available.
- Review Actions permissions; use read-only permissions by default and pin third-party Actions to verified commit SHAs in production workflows.
- Do not add CI workflows until their permissions and supply-chain risks are reviewed.
- Review dependencies and external links before adopting them.

Some repository security features depend on GitHub plan, repository visibility, and organization policy. Verify each setting in GitHub rather than assuming it is enabled.

## 4. Operational data controls

For any private operational copy:
- Store it in an organization-approved platform, not a public GitHub repository or personal cloud drive.
- Assign an owner and an approved business purpose to each dataset.
- Apply role-based access and least privilege.
- Use MFA for the storage platform and restrict external sharing.
- Encrypt devices and storage in transit and at rest where supported.
- Maintain tested backups with access separation.
- Set a retention schedule and securely dispose of expired records.
- Keep audit logs where available and review access periodically.
- Avoid collecting personal data unless required for the service.

## 5. Incident handling

If a file is accidentally exposed:
1. Restrict public access or remove the exposed material as a containment step.
2. Revoke or rotate exposed credentials immediately.
3. Preserve relevant logs and evidence; do not destroy evidence during response.
4. Notify the organization's designated security/privacy contact.
5. Assess what was exposed, for how long, and who may have accessed it.
6. Follow applicable notification, legal, contractual, and institutional procedures.
7. Remove sensitive material from repository history after containment and approval.
8. Document corrective actions and prevent recurrence.

## 6. Safe spreadsheet use

- Treat CSV and spreadsheet files as data, not trusted code.
- Do not open unknown files from untrusted sources with macros enabled.
- Be aware of spreadsheet formula injection: values beginning with `=`, `+`, `-`, or `@` may be interpreted as formulas by some spreadsheet applications. Sanitize untrusted text before exporting or opening it in a spreadsheet.
- Restrict editing rights; use validation lists and protected ranges where supported.
- Do not place sensitive data in hidden sheets; hidden is not protected.

## 7. Review checklist

Before publishing or sharing:
- [ ] No secrets, credentials, or private keys.
- [ ] No personal or confidential institutional data.
- [ ] No internal network or security details.
- [ ] Synthetic examples only.
- [ ] Access and sharing permissions reviewed.
- [ ] Retention and ownership defined for operational copies.
- [ ] Security settings verified in GitHub.
- [ ] A second reviewer has checked the release when feasible.

## 8. Limitations

No checklist, repository setting, or template can guarantee prevention of hacking, phishing, insider misuse, software vulnerabilities, or account takeover. Security requires ongoing maintenance, monitoring, training, and incident response.
