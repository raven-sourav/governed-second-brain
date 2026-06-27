Org-wide standard operating procedures live here. Department-specific SOPs go to `Departments/{name}/sops/` instead.

## What belongs here
- Cross-functional processes that span multiple departments
- Org-wide playbooks (incident response, hiring, launch)

## Rules
- Each SOP is standalone: clear ownership, version, last-reviewed date in frontmatter.
- Use callouts for non-negotiable steps and known failure modes.

## Frontmatter
```yaml
---
type: sop
scope: org-wide
owner: [[Owner]]
last_reviewed: YYYY-MM-DD
status: active
---
```
