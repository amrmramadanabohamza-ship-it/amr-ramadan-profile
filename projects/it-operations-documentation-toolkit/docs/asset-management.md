# IT Asset Management Procedure

## Purpose

Maintain an accurate, accountable inventory across the asset lifecycle without exposing sensitive device or user information.

## Minimum fields

Use `templates/asset-register.csv`. Recommended fields include:
- Internal asset reference (non-sensitive and organization-approved)
- Asset category and manufacturer/model
- Assigned department or location at an appropriately broad level
- Lifecycle status
- Acquisition date and warranty end date, if approved
- Responsible role/team (avoid personal names in public examples)
- Last verification date
- Disposal/retirement status

Do not put serial numbers, MAC addresses, IP addresses, precise room locations, assigned user names, or purchase documents in a public repository.

## Lifecycle

1. **Request and approval:** confirm business need, standard specification, budget, and approval.
2. **Receipt:** verify model, quantity, condition, warranty, and authorized supplier documentation.
3. **Registration:** assign an internal asset reference and record approved minimum metadata in the private inventory.
4. **Deployment:** apply approved configuration, endpoint protection, encryption, updates, and access controls before use.
5. **Maintenance:** record service history in the private maintenance log.
6. **Verification:** reconcile physical assets with inventory on a defined schedule.
7. **Transfer:** record authorized custody/location changes and update access as needed.
8. **Retirement:** revoke access, remove institutional data securely, sanitize or destroy storage media under approved policy, and document disposal.

## Ownership and review

Assign an asset-register owner. Review high-value and portable assets more frequently based on risk. Reconcile exceptions and unresolved discrepancies with the responsible manager.

## Acceptance criteria

- Every in-scope asset has a unique internal reference.
- Every asset has a lifecycle status and accountable owner/team.
- Inventory changes are traceable.
- Retired assets are removed from active inventory only after approved disposal evidence is recorded.
