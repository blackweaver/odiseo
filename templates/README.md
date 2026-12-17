# Odiseo starter templates

These templates preserve a clean starting point for reusing the method in another project. Edit them when changing the method's templates; work for each project belongs in the folders at the project root.

- `stages/`: six initial stage documents, with a pending marker and version 0.1.0. Each stage includes a `docs/` folder that is empty except for `.gitkeep`.
- `odiseo.settings.json`: initial configuration; stages and executions set to `pending`, approvals and plan approvals set to `null`, empty histories, and no additional contracts defined.
- `ai-private/`: initial configuration, prompts, and plans for the local execution workspace.

The documents follow the simplified structure. Analysis preserves its short template from before consolidation; it does not copy the current project's completed version. No briefs, logos, images, fonts, or other project source materials are included.

## Start another project

Work in a copy intended for the new project. From its root, the following procedure archives the previous materials in a sibling folder before restoring the templates. Running it on the current project would reset its methodological work; you do not need to run it just to access the templates.

```bash
(
  set -eu
  backup_dir="../odiseo-respaldo-$(date +%Y%m%d-%H%M%S)"
  mkdir "$backup_dir"
  mv stages "$backup_dir/stages"
  cp odiseo.settings.json "$backup_dir/odiseo.settings.json"
  if [ -d .ai-private ]; then
    mv .ai-private "$backup_dir/ai-private"
  fi
  cp -R templates/stages stages
  cp templates/odiseo.settings.json odiseo.settings.json
  python3 scripts/init_private.py
  python3 scripts/workflow.py validate
)
```

The block stops on error. Keep the backup outside the new project's folder. Do not copy `templates/stages` over an existing stages folder: this mixes materials and may create a nested stages folder. Restoring the JSON as well prevents inheriting approvals and histories from the previous project. Recreating .ai-private prevents reusing its plans and sessions.

On Windows PowerShell, use the equivalent commands below from the project root:

```powershell
$backup = "../odiseo-respaldo-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
New-Item -ItemType Directory -Path $backup | Out-Null
Move-Item stages "$backup/stages"
Copy-Item odiseo.settings.json "$backup/odiseo.settings.json"
if (Test-Path .ai-private) { Move-Item .ai-private "$backup/ai-private" }
Copy-Item templates/stages stages -Recurse
Copy-Item templates/odiseo.settings.json odiseo.settings.json
py -3 scripts/init_private.py
py -3 scripts/workflow.py validate
```

Keep the backup outside the new project's folder. Do not copy `templates/stages` over an existing stages folder. Restoring the JSON as well prevents inheriting approvals and histories from the previous project. Recreating `.ai-private` prevents reusing its plans and sessions.

Next:

1. Change `project.name` in the JSON and `project:` in the six stage documents to the new name.
2. Review scope, instructions, and dependencies. The initial configuration keeps this starter project's profile: frontend is required for Delivery and backend is optional. Add backend to `stages.delivery.requiresExecution` if the project needs it.
3. Add the new materials to `stages/01-analysis/docs/` and apply the Analysis skill.

The procedure restores the initial knowledge, states, and local resources. These copies do not reset any existing code in frontend/, backend/, or infrastructure/, the rules, skills, or Git history; review them when preparing a different project.
