# Post-incident review

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PRC-02 | 0.1 | Draft | Security Engineer | Annual |

Required for every High and Critical incident within 10 business days; optional for others. The review is **blameless**: it looks for system and control causes, not someone to blame.

## Agenda (60 minutes)
1. **Timeline:** what happened, minute by minute, from the incident record.
2. **Detection:** how we found out, and how we could have found out sooner.
3. **Response:** what worked, what slowed us down.
4. **Root cause:** ask "why" until you reach a control or design cause, not a person.
5. **Actions:** each fix has an owner, a due date and the control or standard it changes.

## Output
A short write-up using the [post-incident review template](../templates/program/post-incident-review.md). Actions are tracked to closure; controls that failed are re-tested after the fix.
