# Applications, Projects and Pipelines in file-only packages

Use `extensions.xpertai.version: 3`. These declarations compose existing host capabilities; importing the ZIP does not execute a plugin module or an install script. Resolve supported fields against the target host's production parser. Do not revive `cn.xpertai` or native `.xpertai-plugin` metadata in a portable package.

## Choose the independent pieces

| Need | Declaration | Host behavior |
| --- | --- | --- |
| Reusable Assistant | `templates` | Template catalog, installation and published Assistant lifecycle |
| App discovery and guided setup | `appConfig` | Explore App entry, model/tool prerequisite checks, private workspace and Assistant provisioning |
| Classify ordinary Projects | `projectTypes` | Project type catalog; no Assistant, workflow or custom entity required |
| Managed stages using files | `projectApps` | Project type, Pipeline configuration, stage tasks, run context and file evidence through shared adapters |
| Execution expertise | `skills/` and template dependencies | Agent reads instructions and uses existing host/executor tools |

`appConfig` is optional and independent of `projectApps`. It is an App installation contract, not a Pipeline definition. A Project App's `key` is not the App catalog identity. Do not couple Project Type discovery to a Pipeline just to expose a type.

## Assistant and App example

Root `plugin.json`:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "research-desk",
  "version": "1.0.0",
  "extensions": {
    "xpertai": {
      "version": 3,
      "role": "assistant",
      "interface": {
        "displayName": { "en_US": "Research desk", "zh_Hans": "调研工作台" },
        "description": { "en_US": "Research and deliver files", "zh_Hans": "调研并交付文件" }
      },
      "templates": [{ "key": "assistant", "path": "templates/assistant.json" }],
      "appConfig": {
        "scope": ["personal", "organization"],
        "assistantTemplateKey": "assistant",
        "workspace": { "mode": "dedicated", "name": "Research desk" },
        "modelRequirements": { "primary": true },
        "presentation": {
          "tagline": { "en_US": "From questions to deliverables", "zh_Hans": "从问题到成果" },
          "features": [{ "key": "files", "title": "Project file delivery" }],
          "initializationSummary": "Create a private workspace and publish the Assistant."
        },
        "entry": { "type": "assistant-chat" }
      }
    }
  }
}
```

Use a real Assistant DSL export with `template.schemaVersion: 2`; keep stable logical Agent keys, nodes and connections. Declare each packaged Skill under `template.dependencies.skills`, for example:

```json
{
  "componentKey": "research",
  "source": { "kind": "agent-plugin", "name": "research-desk" },
  "targetAgentKey": "assistant"
}
```

The host pins the package digest during installation. Do not ship instance UUIDs, credential values, generated dependency locks, tenant IDs or organization IDs. `role: assistant` hides the package from general chat resource browsing; it still exposes its templates and App.

### Supported file-package App setup

- Exactly one optional `appConfig` per package. `assistantTemplateKey` must reference a successfully parsed template from this package.
- `scope`: `personal`, `organization`, or an ordered array of both. The first is the default. Tenant-wide initialization is not supported. Installing the package into an organization and choosing a personal App installation are different scopes.
- `workspace`: `mode: dedicated`, localized/string `name`, optional `description`; omit `sharing` or set `private`. Organization installation does not imply organization-wide workspace access.
- `modelRequirements`: optional `primary`, `embedding`, `vision`, `speechToText`, exact `auxiliary` models and embedding/vision labels. These configure platform prerequisites; they do not change a cloud Coding CLI's authentication or model routing.
- `knowledgebases`: optional declared keys, names, descriptions, `permission: private|organization`, tags and GraphRAG enablement. Personal installations create private knowledge bases.
- `presentation`: tagline, long description, developer, screenshots, features, use cases, data scope and initialization copy. Text can be a string or localized object with required `en_US`. Feature icons currently support emoji. Screenshots can be HTTPS URLs without credentials or package-relative PNG/JPG/WebP/GIF/SVG files, at most 5 MiB each. Local files are verified and served through host App responses; never provide a host filesystem path.
- `entry`: optional `assistant-chat`.
- Advanced native `assistantSuite`, `organizationSetup`, `analyticsSetup` and resource import/export contracts are not accepted by this file-package schema. Do not silently suggest they work. Add generic host support only when required.

App catalog identity is `agent-plugin/<package-name>:<package-name>`. Its entry template has canonical ID `agent-plugin/<package-name>/<template-key>`. The host owns identity resolution, permissions, model preflight, workspace creation, installation receipts, retries and health checks. Reimporting a ZIP updates available package versions; it does not silently replace installed Assistants or existing conversations. Use the existing Assistant template update flow for an installed Assistant; the native App suite updater is not available for file packages.

## Independent Project Types

Add only this when a classification is enough:

```json
{
  "projectTypes": [{ "key": "research", "title": { "en_US": "Research", "zh_Hans": "调研" } }]
}
```

The host defaults `binding` to `{ "kind": "project" }`. It represents an ordinary platform Project, not a plugin-owned business entity. Use the host-resolved Project type identity rather than display names. No `projectApps`, Assistant or Pipeline is required.

## File-based Project Pipeline

Manifest fragment:

```json
{
  "projectApps": [{ "key": "production", "path": "xpertai/project.json" }]
}
```

`xpertai/project.json` composes the files:

```json
{
  "schemaVersion": 1,
  "key": "production",
  "title": "Research production",
  "projectType": { "key": "research", "title": "Research", "binding": { "kind": "project" } },
  "assistantTemplateKey": "assistant",
  "pipeline": "xpertai/pipeline.json",
  "form": "xpertai/form.json",
  "document": "xpertai/document.json",
  "skillKey": "research",
  "stages": {
    "research": { "instructions": "skills/research/research.md", "files": ["research.md"] },
    "deliver": { "instructions": "skills/research/deliver.md", "files": ["report.md"] }
  }
}
```

Keep all referenced files inside the package. `document.json` is authoring guidance only:

```json
{ "schemaVersion": 1, "title": "Requirements", "directory": "briefs", "template": "skills/research/assets/brief.md" }
```

The `directory` and `template` are optional. There is no machine-parsed requirements schema, document-embedded approval state, custom document registration or separate snapshot entity. Optional approval belongs to the Pipeline. Use an ordinary Markdown/text Project file; the executor reads it directly and reconciles changes.

Build the Pipeline configuration with the host's existing configuration/form schemas. Reuse a target-version example, such as `agent-plugins/release-video/xpertai` when available. Preserve these current adapter rules:

- Platform execution with sequential work stages and optional human approval gates. An approved branch continues work; rework/cancelled branches end at terminals. Other graph patterns need explicit host support.
- `subjectResolverRef: platform.document-subject@1` accepts generic run context; the historical adapter name does not imply document parsing.
- First stage: `operationRef: platform.file-stage-start@1`. Later stages: `platform.file-stage@1`.
- Each work node: `completionRef: platform.file-stage-completion@1`, input `requirement: { from: subject }`, output port `result: platform.file-stage-evidence-schema@1`.
- Later stages also bind `previous: { from: node_output, nodeKey: <previous-work-node>, port: result }`.
- Each work-node key matches a `stages` key, and uses an Assistant executor slot. Form `assistantSlots` expose those slots. Keep `templateRef` and template version consistent.
- Template Project Type, Pipeline Project Type and Project App must match: `applicationKey: agent-plugin/<package-name>:<project-app-key>` and the declared `projectTypeKey`.
- The entry Assistant uses `team.options.workspaceScope` with `mode: project-required`, `onMissing: create` and that Project Type. Include the existing `project-tasks` middleware and a same-package dependency on the declared Skill. Reuse existing file, question and delivery tools rather than adding document or Pipeline middleware.
- Shared run and operation records own context/evidence. Do not create an `AgentProjectStage` table, per-plugin scheduler or per-plugin evidence collector.

### Start and deliver

Collect missing choices through the Assistant's question capability; put common questions in the Skill. Create/update requirements with existing Project file tools. Connect/select the configured Pipeline and call `project_start_pipeline` using its discovered parameters and a generic `context` object, for example:

```json
{ "requirementsPath": "briefs/product-intro.md", "audience": "first-time users" }
```

This is an example **context value**, not a fixed tool schema or a required `objectKey` contract. The executor receives run context, instructions and ordinary current Project paths. Keep research inside the Pipeline: include it in planning when approval is required, or in the single production node otherwise. Do not dispatch a preliminary task just because a source SHA is not yet known.

The host supplies output paths `.agent-project/runs/<runId>/<stageKey>/<fileName>` and normal summary tasks. Reuse these tasks, implementation/review children and ordinary task acceptance. Declared files must appear as accepted task artifacts; shared completion automatically uses that receipt to advance the Pipeline. `requireExecutionReview` defaults to false; enable it only for stages that need an independent execution review. No custom submission tool or extra acceptance questionnaire is needed.

Deliver results through existing file operations/Artifacts and `present_files` resource cards with open/download actions. CLI/tool execution success alone does not mean the user's requested result exists. For cloud production, let the execution agent solve dependencies, credentials and production details inside its authorized environment. Keep platform instructions focused on the requirement and deliverables.

## Human approval before downstream work

When the user requires approval of a concrete proposal, use two work nodes with a `human_gate` between them. Keep reviewable plans as ordinary files; the gate uses the existing Pipeline decision and attention UI. Do not add a document approval middleware, a polling Assistant or a second stage entity.

```json
{
  "key": "approve_plan", "kind": "human_gate",
  "stageKey": "approval", "laneKey": "approver",
  "policyRef": "platform.file-stage-approval@1",
  "candidateRoleKey": "approver",
  "outcomes": ["approved", "rework", "cancelled"],
  "outcomeLabels": {"approved": "Approve and produce", "rework": "Request changes", "cancelled": "Cancel"},
  "inputBindings": {"previous": {"from": "node_output", "nodeKey": "plan", "port": "result"}}
}
```

Declare the template's `approval` stage and a human `approver` role and lane. In `binding.roleBindings`, use `approver: {kind: "human", selectionKey: "project-approver", approval: {projectRoles: ["owner"]}}`; selected users/groups must still have owner, manager or editor access to the Project. Declare host feature `pipeline.approval_assignments: 1`. Do not include the gate in the app's work `stages` declarations or give it file output ports. The downstream work binds `previous` to the upstream work (`plan.result`), while the gate controls when it can dispatch.

Connect `plan → approve_plan`, then `approved → produce`, `rework → rework`, `cancelled → cancelled`; the last two nodes are terminals with matching outcomes and the default complete disposition. Include those outcomes in `roundPolicy.terminalOutcomes`. Use the released host adapter above; do not emulate approval with a chat response or self-acceptance. The decision service rechecks live membership and the current gate version and saves the upstream file evidence with its decision. Waiting creates no running CLI or model polling. Omit `runTimeoutMinutes` when human response has no agreed deadline.

A request for changes ends the run and preserves its plan and human decision. Update ordinary files and deliberately start a new run with a fresh `requestId`; reference previous output paths so the Agent can reuse research. `nextRound` is for a changed source identity; editing bytes at the same file path does not change generic startup context. Do not add file freezing or content hashing just to support proposal edits. Technical retries within a work stage remain in the existing task.

## Choose execution boundaries

A work node is a durable dispatch/recovery boundary, not every step an Agent performs. Start cohesive work with one work node. Research, writing, dependency setup, rendering and deterministic self-checks can remain internal activities of the same execution. Use task progress or files to expose progress without creating another model session.

Split only for a concrete benefit: different authority/owner/runtime; useful parallel work; a reusable output with valuable independent retries; an expensive downstream operation that requires prior user approval; or a genuinely independent final inspection. Describe the benefit before adding the node. A new file, Skill reference, checklist, or display label alone is insufficient. A long execution alone does not justify splitting if the runtime already supports durable continuation.

For a short video, a suitable default is one production work node whose implementation researches, scripts and renders, followed by one existing independent review subtask. Enable `requireExecutionReview` on that node when needed. Do not also add a Pipeline review work node that repeats the same checks, and do not require review of the reviewer. When the user requires script approval, use plan → human_gate → produce as described above. Only produce needs independent execution review by default; the human reviews the intermediate plan. Verify the deployed host supports platform.file-stage-approval@1.

Keep requirements and full evidence in ordinary Project files; send concise outcomes and paths between coordinator and executor. The executor owns technical discovery and bounded repair. On revisions, preserve valid media and review unaffected evidence by reference; inspect the changed scope rather than recreating everything.

Waiting for subjective feedback is not failure. Use the Assistant's question capability and resume from its saved answer; do not poll or redispatch production while waiting. Distinguish confirmed defects, unverified checks and optional preferences. Missing audio input or uncertain ASR is a reason to ask, not to force re-synthesis. Record explicit acceptance plus improvement remarks without inventing a mandatory repair.

Resume and technical retry are different operations. Resume preserves the responsible conversation; a retry may create a new operation, conversation and summary task. Do not assume existing files or shared Project membership transfer a previous task's decision authority. Verify the bound task and caller before closing a recovered run. Preserve accepted files and decisions, and report any remaining historical-run reconciliation separately from delivery rather than silently rerendering or claiming the Pipeline completed.

Measure actual coordinator model calls, input/output tokens, CLI implementation/review/retry counts and elapsed time. Token totals are not billing amounts, and host model usage does not include CLI usage unless explicitly attributed. Split when reduced rework/context or parallelism outweighs repeated setup, handoffs and review; do not prescribe a universal node count. Keep package updates separate from historical runs and use normal version/install controls.

## Validate and install

1. Run this skill's production-parser validator. It now reports templates, App setup, Project Types and Project Apps; inspect every diagnostic.
2. Pack a ZIP with root `plugin.json`, templates, Skills, declarations and all referenced assets. Revalidate the extracted ZIP; importing a source directory alone does not prove archive completeness.
3. Use the existing environment's Agent Plugins import flow. Verify the App capability, templates and Project/Pipeline capabilities in the import dialog.
4. Open Explore, select the App, choose the allowed scope and model, and initialize. Check workspace privacy, successful publication, retry behavior and the same installed Assistant on reopen.
5. Start a new conversation, confirm Project Type and Pipeline availability, run a small real requirement and open/download its output card. Package import does not execute the workflow or authenticate a cloud CLI.

Host source entry points (relative to a trusted checkout): `packages/contracts/src/agent-plugin*.ts`, `packages/server-ai/src/agent-plugin/{packages,templates,applications,projects}`, and `packages/server-ai/src/plugin-resource/application`. File-package App support is host-version dependent; upgrade the host first if its parser or catalog lacks this capability.
