---
name: xpert-agentic-app-developer
description: Develop custom Agentic Apps on the Xpert platform as independent plugins, including marketplace appConfig presentation and governed initialization, platform Project Pipelines, extension and Workbench views, remote components, Agent middleware tools, capability and role boundaries, middleware-to-view binding, server modules, data models, Assistant templates, secure local deployment, and production packaging.
---

# Xpert Agentic App Developer

## Choose file declarations first

For Skills, Assistant templates, App catalog/setup, ordinary Project Types and file-based Project Pipelines, use [Xpert Agent Plugin Creator](../xpert-agent-plugin-creator/SKILL.md). Declare `extensions.xpertai` version 3 and reuse host capabilities. No plugin NestJS module, new entity, custom document middleware or native deployment is needed for these features. `appConfig`, `projectTypes` and `projectApps` are independent opt-in declarations. Native code remains appropriate for missing executable capabilities, custom business entities or custom views. The native implementation instructions below apply only after establishing that need.

## Overview

Use this skill to build an Xpert Agentic App as a production plugin, not as a loose prompt or a few attached tools. Compose a complete workflow from the smallest necessary pieces: file declarations, Assistant templates, existing tools and views, optional App setup, and validation. Add server modules or domain persistence only when the workflow needs a capability the host does not provide.

Do not confuse **Agent middleware tools** with workflow **Agent Tool** nodes. In this workflow, "tools" means callable tools returned by Agent middleware to the agent runtime.

The primary UI path for this skill is an Xpert extension view: a Workbench view manifest plus a remote component or platform-rendered view. If a task is primarily about plugin-managed MCP tools or MCP Apps, use the dedicated Xpert plugin development MCP guidance instead; this skill only mentions that path as an optional integration surface.

When designing or refactoring middleware responsibilities, View capability gates, Assistant composition, or the relationship between human and Agent roles, read [references/middleware-view-role-boundaries.md](references/middleware-view-role-boundaries.md) before implementing.

For platform Project Pipelines, read [Project Pipelines](references/project-pipelines.md). Reuse platform dispatch, rounds, execution history, and the Project Tasks View; keep business rules and approvals in the App. Locate current contracts by class, type, capability, and function names rather than fixed source paths.

For Agent-led task sequencing outside platform Project Pipelines or repeated external-role execution, read [Agent, Prompt, and Tool-Owned State](../xpert-plugin-development/references/agent-prompt-tool-orchestration.md). Put task transitions and execution/permission checks in explicit business tools; keep mutable task state and retry policy out of middleware hooks and reusable closures.

When reviewing additions or changes involving `wrapModelCall`, `wrapToolCall`, `afterAgent`, or `beforeAgent`, apply the [required hook review](../xpert-plugin-development/references/agent-prompt-tool-orchestration.md#required-hook-review) and explicitly report the necessity assessment to the user.

## Golden Principle: Review Files Over 1,000 Lines

Treat 1,000 lines as an architecture-review threshold for maintained source files. When a code file exceeds 1,000 lines, pause before adding more behavior and assess whether it combines multiple responsibilities. Split coherent responsibilities into focused files when clear boundaries exist, while preserving explicit ownership, stable public contracts, and test coverage. Do not mechanically fragment a cohesive file merely to satisfy the line count.

## Development Workflow

1. Inspect the target plugin repository and the host app conventions before editing.
2. Define the business loop: what the Agent automates, what humans review, and what the system persists. When each plugin business project, case, or similar entity needs an isolated file space shared by the Primary Agent and subagents, read [references/assistant-workspace-projects-catalog.md](references/assistant-workspace-projects-catalog.md) and bind it to the Assistant `projects` Workspace Catalog.
3. Determine whether the plugin provides host server capabilities; if it registers entities, controllers, routes, or equivalent process-global infrastructure, declare it as system level and define its stable artifact namespace before implementing artifact identifiers.
4. Define domain capability boundaries and map middleware, Views, Agent roles, and human authority according to [references/middleware-view-role-boundaries.md](references/middleware-view-role-boundaries.md).
5. When the plugin should appear as a visually presented App in Xpert Explore and support host-governed setup of a dedicated Workspace, optional Knowledge bases, and a published Assistant, read [Plugin Application `appConfig`](references/plugin-application-app-config.md) and declare a typed `appConfig` linked to exactly one same-plugin Assistant template. For marketplace artwork or card changes, follow its [card and cover design contract](references/plugin-application-app-config.md#marketplace-card-and-cover-design): matching 16:9 proportions, full-bleed cover, crop-safe composition, and progressively disclosed gray glass information layer.
6. Register the server module, entities, services, middleware, and view provider.
7. Expose business actions as Agent middleware tools with strict schemas and explicit prerequisites. For Agent-led workflows, minimize injected procedural prompts: provide clear business rules, consistent scope and current tool feedback, leaving strategy and recovery to the Agent. Read [Agent, Prompt, and Tool-Owned State](../xpert-plugin-development/references/agent-prompt-tool-orchestration.md). Before finalizing any tool input schema, read [references/agent-tool-parameter-design.md](references/agent-tool-parameter-design.md): the model supplies judgments only — call-level context appears once, server-recoverable data is never an input, array-element required fields must vary per element, and the model's natural payload shape must pass validation on the first try.
8. For platform-managed pipelines, follow [Project Pipelines](references/project-pipelines.md). For standalone specialist execution outside those pipelines, read [Assistant Task orchestration](references/assistant-task-orchestration.md); when durable background work must keep the current Agent conversation turn alive because proactive completion delivery is unavailable, read [long-running tasks](../xpert-plugin-development/references/agent-long-running-tasks.md).
9. Persist reviewable business data with evidence, confidence, status, and failure state. Read [Database Access and Transaction Boundaries](../xpert-plugin-development/references/database-access-and-transactions.md): use scoped ORM operations and verified platform atomic capabilities; do not introduce plugin-managed transactions or hold a transaction across external/platform calls. Preserve existing atomic invariants during migration.
10. Add a Workbench or extension view for human review and operational actions. For Assistant Profile tabs and contextual decisions, read [references/assistant-profile-views.md](references/assistant-profile-views.md). When the App must switch between same-type Projects, read [Cross-Project App Project Selector](references/cross-project-app-project-selector.md) and keep directory discovery, App filtering, host navigation, and Project-scoped refresh separate.
11. When the app publishes previews or share links, read [references/artifact-share-links.md](references/artifact-share-links.md) and use the platform Artifacts and Workspace Files capabilities.
12. Provide an Assistant template for first-time installation and subsequent in-place upgrades. Before installing, upgrading, or provisioning a versioned role/Orchestrator acceptance suite, read [references/assistant-template-lifecycle.md](references/assistant-template-lifecycle.md); prefer the supported suite CLI for batch updates, or `Assistant Settings` -> `Update from Template` for an individual UI update, preserving installed identity.
13. Build and register the plugin from an independent plugin repository.
14. Validate with unit, integration, manifest, and end-to-end tests.

## Architecture Checklist

An Agentic App should usually include:

- **Business plugin**: `XpertPlugin` metadata, system level and artifact namespace when server capabilities are present, config schema, target apps, capabilities, templates, lifecycle.
- **Agent middleware tools**: zod schemas, tool semantics and prerequisites, per-item persistence, actionable failure reporting.
- **Services and data models**: domain entities, review state, source evidence, confidence, audit-friendly outputs.
- **Workbench or extension view**: view manifest, actions, data queries, host event subscriptions, optional remote component UI.
- **Assistant template**: DSL content, required plugins, capabilities, model options, starter prompts.
- **Optional marketplace App contract**: typed `appConfig` presentation, explicit same-plugin Assistant-template linkage, governed Workspace/Knowledge initialization, model preflight, and installation health when the product needs an Explore App and one-click organization setup.
- **Optional MCP surface**: only when explicitly requested, expose standard MCP tools or MCP Apps through plugin-managed MCP servers; keep detailed MCP implementation guidance outside this skill.

## Type Boundary Hygiene

When TypeScript code shows `any` or `unknown` around plugin, SDK, React, remote bridge, or domain-library boundaries, inspect the real upstream types before editing. Avoid normalizing patterns such as `as any`, `as unknown as`, `: any`, `: unknown`, `Record<string, any>`, broad callback parameters, or untyped mocks. Prefer importing the concrete type, deriving callback/event types with `Parameters<>` / `ReturnType<>`, writing narrow type guards, or defining a small boundary DTO such as a JSON payload type. Keep unavoidable compatibility assertions local to the integration boundary through a named helper, and do not let the assertion flow into application logic.

## Debug Logging Standard

Every Agentic App with middleware tools, host events, or a remote component should include a switchable debug logger before deep debugging. Do not rely on ad hoc `console.info` statements. Detailed logs must be off by default in production and easy to enable during local development. For remote components, the host renderer should derive the default debug state from the Cloud `environment.production` value and pass it in the iframe `init` message, for example `{ debug: { enabled: !environment.production, production: environment.production } }`; the iframe should consume that value as its default and should not infer development mode from `localhost`, hostname, API URL, tenant, organization, or token-like values.

Treat every Remote View iframe as a sandboxed opaque-origin document. Never read or write `localStorage` or `sessionStorage` from remote-component code; even optional chaining still reads the property and may throw `SecurityError` when the iframe lacks `allow-same-origin`. Keep ephemeral state in React state or refs, persist durable state through the platform bridge, and receive runtime configuration through the host `init` message.

Use a small shared logger per plugin surface:

```ts
interface RemoteDebugConfig { enabled: boolean }
let debugEnabled = false
export function configureRemoteDebug(next: RemoteDebugConfig) { debugEnabled = next.enabled }
export function createPluginDebugLogger(namespace: string) {
  return {
    debug(event: string, data?: object) {
      if (debugEnabled) console.debug(`[${namespace}] ${event}`, redactDebugData(data))
    },
    info(event: string, data?: object) {
      if (debugEnabled) console.info(`[${namespace}] ${event}`, redactDebugData(data))
    },
    warn(event: string, data?: object) {
      console.warn(`[${namespace}] ${event}`, redactDebugData(data))
    },
    error(event: string, data?: object) {
      console.error(`[${namespace}] ${event}`, redactDebugData(data))
    }
  }
}
```

Keep this logger tiny and typed. Implement `redactDebugData` beside it to remove secrets and summarize large values before printing. Call `configureRemoteDebug(init.debug)` when the bridge receives `init`. For preview or query-string overrides, resolve the switch in the host renderer or preview harness and pass the resulting boolean in `init.debug`; do not inspect Web Storage inside the iframe. If server-side debug is needed, gate it through plugin config or an explicit environment flag, never through user-provided request data.

Log only useful checkpoints:

- Middleware: tool name, tool call id, compact input summary, target business id, success/failure, duration.
- Host event bus: event id, event type, source, tool name, target business id, subscription key.
- Remote bridge: init, host event received, event normalization result, requestData/action request id, response summary.
- Remote component state: selected business id, dirty state, refresh decision, diff counts, applied/skipped reason.

Never log tokens, credentials, raw file buffers, base64/data URLs, tenant ids, organization ids, full snapshots, full tool outputs, or personally sensitive content. Redact or summarize large payloads before printing. Production builds may keep `warn` and `error`, but debug/info must stay gated.

## Independent Plugin Repository

Develop production business plugins in an independent plugin repository, commonly with a workspace layout similar to `xpert-plugins`. The host Xpert app should load, validate, and run the plugin; avoid developing production plugin code directly inside the host application repository.

Each plugin package should declare its package metadata and SDK peer dependency:

```json
{
  "name": "@acme/plugin-contract-review",
  "version": "0.1.0",
  "artifactNamespace": "contract_review",
  "main": "dist/index.cjs.js",
  "types": "dist/index.d.ts",
  "peerDependencies": {
    "@xpert-ai/plugin-sdk": "^3.8.0"
  }
}
```

Keep `@xpert-ai/plugin-sdk` in `peerDependencies`, not `dependencies`, so the plugin does not bundle its own SDK copy.

When updating `@xpert-ai/contracts` or `@xpert-ai/plugin-sdk`, verify the versions are actually published or available from the active workspace before committing lockfile changes. If a requested peer range is not published yet, do not force a broad `pnpm-lock.yaml` rewrite or disable peer installation for the whole workspace; record the peer range only when the host is expected to provide it, and keep development-only type packages in `devDependencies` only when they are needed for local compilation.

## System-Level Plugin and Artifact Namespace

An Agentic App that registers TypeORM entities, controllers, server modules, routes, or equivalent host-process capabilities is a system-level plugin. Declare `meta.level: 'system'` and an explicit, stable `meta.artifactNamespace`; never rely on the package-name fallback. The namespace may contain only lowercase letters, numbers, and underscores.

Treat `artifactNamespace` as the root of plugin artifact identity, not as passive metadata:

- Define it once as an exported constant.
- Use `pluginArtifactTableName(namespace, tableKey)` for every entity table so the physical name is `plugin_<artifactNamespace>_<tableKey>`.
- Derive controller route prefixes, provider/view/registry keys, Managed Queue identifiers, cache namespaces, persisted artifact keys, and other process-global unique strings from the same constant through small typed helpers.
- Keep runtime meta, top-level package marketplace metadata, and bundle manifest metadata aligned when those surfaces exist.
- Do not double-prefix contracts the platform already namespaces automatically; document and test the final resolved value.
- Never rename a published namespace without an explicit migration for stored tables, references, and registered identifiers.

```ts
import { pluginArtifactTableName } from '@xpert-ai/plugin-sdk'

export const PLUGIN_ARTIFACT_NAMESPACE = 'contract_review' as const
export const pluginArtifactKey = (localKey: string) =>
  `${PLUGIN_ARTIFACT_NAMESPACE}.${localKey}`

export const CONTRACT_TABLE = pluginArtifactTableName(
  PLUGIN_ARTIFACT_NAMESPACE,
  'contract'
)
export const REVIEW_VIEW_KEY = pluginArtifactKey('review-view')
export const CONTROLLER_ROUTE = `${PLUGIN_ARTIFACT_NAMESPACE}/contracts`
```

## Plugin Entry Pattern

Define `XpertPlugin` metadata as the app-facing capability contract. Prefer `targetApps` and `targetAppMeta` over ad hoc top-level business metadata. If the plugin is a product-level App that needs host-rendered marketplace presentation and governed first-time initialization, declare `PluginMarketplaceContribution.appConfig` under `targetAppMeta.xpert.marketplace.contents`; read [Plugin Application `appConfig`](references/plugin-application-app-config.md) before implementing it.

```ts
const plugin: XpertPlugin<z.infer<typeof ConfigSchema>> = {
  meta: {
    name: '@acme/plugin-contract-review',
    version: '0.1.0',
    level: 'system',
    artifactNamespace: PLUGIN_ARTIFACT_NAMESPACE,
    category: 'middleware',
    targetApps: ['data-xpert'],
    targetAppMeta: {
      'data-xpert': {
        types: ['workbench-view', 'assistant-tool', 'business-app'],
        capabilities: ['contract-review', 'review-workbench']
      }
    },
    displayName: 'Contract Review',
    description: 'Parse contracts and expose a review workbench.',
    author: 'Acme'
  },
  config: { schema: ConfigSchema },
  templates,
  register() {
    return { module: ContractReviewPlugin, global: true }
  }
}
```

Use plugin `config` only for values that administrators or deployments should change: default resource IDs, retrieval modes, external endpoints, feature flags, or credentials handled by the platform config system. Do not put marketplace presentation or declarative App resource initialization in plugin `config`, and do not confuse `appConfig` with bundle `apps` / `connectors` resources or Workbench View configuration.

## Server Module Pattern

Register entities, services, Agent middleware, and view providers in the plugin server module.

```ts
@XpertServerPlugin({
  imports: [TypeOrmModule.forFeature(ENTITIES)],
  entities: ENTITIES,
  providers: [
    ContractReviewService,
    ContractReviewMiddleware,
    ContractReviewViewProvider
  ],
  exports: [ContractReviewService]
})
export class ContractReviewPlugin {}
```

Declare entity names and controller routes from the namespace helpers instead of hardcoded global strings:

```ts
@Entity(CONTRACT_TABLE)
export class ContractEntity {}

@Controller(CONTROLLER_ROUTE)
export class ContractController {}
```

Model for review and recovery, not only for successful tool calls. Persist source document identity, page or location, evidence text, confidence, Agent rationale, human review status, comments, retry jobs, and failure reasons when relevant.

Every plugin entity must support tenant and organization isolation. Add nullable `tenantId` and `organizationId` columns plus a composite index to each persisted entity, populate them from the Integration record or current `RequestContext` on every write, and scope reads, updates, deletes, list endpoints, duplicate checks, cache keys, and xpert/integration reverse lookups by these fields whenever they are available. Do not query plugin-owned data by only business IDs such as `integrationId`, `xpertId`, or external account IDs when tenant or organization context is known.

## Agent Middleware Tools

Expose business actions through middleware tools. Keep each tool narrow and explicit. State prerequisites, effects and recovery options; follow [operation failure boundaries](../xpert-plugin-development/references/agent-prompt-tool-orchestration.md#operation-failures-and-execution-lifecycle) so the Agent can choose its next action or explain a failure.

When creating, changing, or reviewing model-visible middleware tools, also use the Xpert Plugin Development skill and read [its Tool Contract Design reference](../xpert-plugin-development/references/tool-contract-design.md). Treat that document as the canonical detailed contract for schemas, DTOs, pagination, authorization, localized ChatKit titles, Tool/Middleware icon inheritance, `changeSummary`, event payload filtering, and tests.

Good document-intake pattern:

```text
contract_upsert_header
  -> contract_upsert_line
  -> contract_finalize_parse
```

Tool design rules:

- Use zod schemas and precise field descriptions.
- Set `verboseParsingErrors: true` on every LangChain structured tool configuration so schema failures include actionable Zod or JSON Schema details that the Agent can use to correct its next call instead of receiving only `Received tool input did not match expected schema`.
- State required dependencies; prescribe call order only when business correctness requires it.
- Persist large inputs incrementally with bounded items or batches and explicit partial-result semantics.
- Include empty arrays only when the domain contract requires them.
- Require source evidence for important extracted values.
- Provide a failure-reporting tool for unreadable files or incomplete parsing.
- Return compact operation DTOs by default: business ID, status, a version when a later operation needs it, a human message, changed ids/counts, blocking diagnostics, and the next recovery action. Never return a full document, scene, IR, binary payload, or complete history from a mutation or validation tool. Expose full content only through an explicit paged/item-level read tool.
- Follow the Tool Contract Design display contract: use localized `metadata.toolName` as the default title, require bounded `changeSummary` only for genuinely dynamic business descriptions, and never expose `changeSummary` in ChatKit structured details.
- Define the tool-family default icon once on the owning middleware strategy's `meta.icon`; use `metadata.toolIcon` only for a semantically distinct tool override. Never set the host-reserved `middlewareIcon` directly or hardcode business tool-name icon mappings in ChatKit.
- Await every asynchronous service call before serializing the tool result. Never pass a live Promise to `JSON.stringify` or detach a rejecting Promise from the tool invocation.

Example:

```ts
const saveContractHeaderTool = tool(
  async (input) => {
    const contract = await service.upsertContractHeader(input)
    return JSON.stringify({ message: 'Contract header was saved.', contractId: contract.id, status: contract.status })
  },
  {
    name: 'contract_upsert_header',
    description: 'Create or reset the parsed contract header. Call this before saving line items.',
    schema: contractHeaderSchema,
    verboseParsingErrors: true
  }
)
```

## Optional MCP Tools and MCP Apps

This skill is not the primary guide for plugin-managed MCP tools or MCP Apps. When the user explicitly asks for MCP tools, MCP Apps, `.xpertai-plugin/plugin.json` `mcpServers`, `ui://` resources, or ChatKit inline MCP App rendering, switch to the dedicated plugin development guidance for that surface.

Keep the boundary clear:

- Use this skill for Xpert-native Agentic Apps built around server modules, Agent middleware tools, Workbench extension views, remote components, Assistant templates, and persisted business state.
- Use plugin-managed MCP tools when the callable surface must be standard MCP and installed as a Toolset resource.
- Use MCP Apps only for inline interactive HTML returned by MCP tool calls; do not substitute MCP Apps for persistent Workbench or integration pages.
- If an Agentic App also exposes MCP tools, keep the MCP server packaging and bridge details isolated from the extension view implementation.

## Workbench View

Add a Workbench view when users must review, correct, approve, reject, upload files, or submit results. Use a remote component iframe when the UI needs custom interaction beyond declarative tables and forms. Before adding review gates, approval prompts, warnings, diagnostics, or dense detail surfaces, read [references/human-decision-load-and-progressive-disclosure.md](references/human-decision-load-and-progressive-disclosure.md); keep the system behavior thorough while minimizing mandatory user decisions and progressively disclosing non-decision information.

### Business-First Information Architecture

Keep one business decision on one page. Use steps only for distinct, separately completable stages; do not present context, progress, or status as navigation. Prioritize business values, status, blockers, impact, and the next action, while moving implementation identifiers and diagnostics into accessible progressive disclosure.

Choose shared shadcn primitives by interaction intent: `Tooltip` or `HoverCard` for optional context, `Popover` or `DropdownMenu` for compact choices, `Dialog` for bounded tasks, `Drawer` or `Sheet` for sustained detail, and the designated alert-dialog primitive only for justified consequential confirmation. Never hide essential instructions or the only action path in hover-only UI, and preserve evidence and audit details outside the primary reading path.

For React remote component views, prefer TSX as the default development mode. Implement the view as maintainable React TypeScript source, preferably `remote-components/<entry>/src/main.tsx` plus supporting `*.ts`/`*.tsx` files, and generate the iframe entry `app.js` through a repeatable build step such as esbuild. Do not hand-maintain a large `React.createElement` `app.js` as the source of truth unless the user explicitly asks for a no-build static script or the existing plugin already has a deliberate no-build convention. Keep the generated `app.js` only as the runtime artifact read by `renderRemoteReactIframeHtml`, and wire `build`, `typecheck` or an equivalent check so stale generated output is caught.

Unless the user explicitly requests another design system or the existing View has a documented compatibility constraint, use this default implementation baseline for React Extension Views and Workbench Remote Views:

- Resolve the shadcn source with [references/shadcn-ui.md](references/shadcn-ui.md): use `@xpert-ai/plugin-shadcn-ui` only when it is already available from the current repository/workspace; otherwise install the required official components into the current project with the shadcn CLI and import that project-local source. Never reach into another checkout through filesystem paths, aliases, `file:` dependencies, or `NODE_PATH` to obtain the UI package. Do not substitute native selects, ad hoc buttons, copied sibling-project source, emoji, or CSS-drawn control glyphs for an available shadcn primitive or standard icon.
- Compile Tailwind CSS from the maintained TSX source. In shared-package mode, loading its prebuilt stylesheet does not compile consumer utility classes; in CLI-local mode, include the generated component directory in the local scan. Configure the Remote View build to scan its own maintained sources and emit the production `app.css`.
- Load the selected shadcn source's stylesheet once, apply host `--xui-*` tokens, then run the current project's canonical semantic-variable adapter after initialization and on theme changes. Use `installShadcnThemeVars` from the local shared package when available; for CLI-local components, keep the equivalent host-token mapping in the current project. Do not treat stylesheet loading as theme installation.
- Use a Studio floorplan by default: a fixed `width: 100%; height: 100%` shell, `min-width: 0; min-height: 0; overflow: hidden` through the flex/grid ancestor chain, a compact command toolbar, a dominant workspace, and independently scrolling side panels.
- Render every outermost large content section as a flat three-part section, not as a `Card`: a header row containing the section Title and only the Actions scoped to that section; a full-width semantic divider; then the Content. Do not use `Card` merely to create the outer section boundary. Within Content, use `Card` only for genuinely independent business objects or interaction surfaces; render repeated content as rows, lists, tables, or plain subsections with shared dividers.
- Make navigation, object-list, library, or inspector side panels collapsible when their content competes with the primary workspace. Keep collapse state in React memory unless durable state is explicitly required; do not introduce `localStorage` or `sessionStorage`.
- Preserve accessibility names, keyboard focus, iframe-local portals, host theme/density, and responsive behavior in both expanded and collapsed states. A wide screenshot of the expanded happy path is not sufficient acceptance evidence.

Any exception to this baseline must be explicit in the task or recorded beside the View with its reason, scope, risk, and removal condition. A domain canvas or specialized editor may use justified custom layout CSS, but ordinary controls, theme installation, bounded-height behavior, and panel disclosure still follow the baseline.

Before designing a new Workbench or Extension View, or substantially changing its information architecture or visual hierarchy, read [references/enterprise-shadcn-design-principles.md](references/enterprise-shadcn-design-principles.md) and treat it as the product-design standard. For every React Remote View, also read [references/shadcn-ui.md](references/shadcn-ui.md) before implementation unless an explicit, documented exception selects another UI stack. Treat host theme installation as a runtime contract: load the selected current-project stylesheet, map host `--xui-*` tokens to shadcn semantic variables through the selected current-project adapter, propagate density, keep the documented CSS fallback, and verify computed styles in the installed host iframe.

When a Remote View calls `invokeClientCommand`, read [references/view-client-commands.md](references/view-client-commands.md) before implementation. Treat command availability as a closed capability protocol: allowlist the exact key in the View manifest `clientCommands`, register the handler in every intended host surface, invoke it through the remote bridge, consume structured failure results, and verify the real click path in an installed host. Host handler registration alone never grants a View permission to invoke the command. When a plugin View exposes deep-linkable route, selection, filter, tab, or layout state—or opens Assistant conversations while that View remains active—also read [references/view-navigation-state.md](references/view-navigation-state.md). Keep plugin code at the public View-query boundary: declare and send typed state through the bridge, restore it from `initialQuery`, separate navigation updates, dataset refreshes, and iframe replacement, and never construct host URLs or depend on host query-parameter names. When an Extension View publishes the current UI selection to an Assistant with `assistant.context.set`, also read [references/extension-view-agent-context.md](references/extension-view-agent-context.md); do not assume `request.context` or `config.configurable.context` is visible to the model, and deliberately inject a filtered model context, resolve omitted tool arguments from runtime context, or use both patterns.

### Workbench E2E and Visual Validation

For substantive Workbench or remote-component changes, treat end-to-end browser tests as executable acceptance specifications rather than optional smoke tests. Read [references/workbench-e2e-visual-validation.md](references/workbench-e2e-visual-validation.md) before implementing or validating multi-step UI workflows, host-bridge actions, persistence/reload behavior, timeline or canvas interactions, screenshot-driven designs, or visual regressions.

Test the real generated remote-component assets inside a representative Xpert View Host harness, assert both visible behavior and persisted/host-side state, and capture deterministic screenshots at important interaction states. Never make a failing interaction pass with forced clicks or arbitrary sleeps; diagnose layout, state, or event-ordering defects. Follow simulated-host E2E with an installed-platform browser pass whenever the change depends on authentication, permissions, Workspace Files, cookies/CORS, Managed Queue, Sandbox Runtime, or real plugin registration.

When installed-platform browser interaction involves Shadow DOM, nested or cross-origin iframes, React-controlled inputs or `contenteditable`, unreliable locators, or repeated click/type failures, read [references/layered-browser-interaction.md](references/layered-browser-interaction.md). This includes embedded links or citations that invoke host commands, and dialogs or controlled inputs inside embedded views. Escalate through DOM and frame boundaries deliberately, preserve the host page and bridge context, and verify the UI event, bridge transport when applicable, and business postcondition instead of treating a reported click or visible text as success.

When designing, reviewing, or accepting an interactive Remote View prototype, read [references/prototype-as-production-remote-view.md](references/prototype-as-production-remote-view.md) and follow it as a development standard. Build the prototype in the maintained production TSX with the resolved current-project shadcn source, Tailwind, host theme bridge, and generated assets; use the shared Preview Host plus a plugin-owned fixture only as the replaceable business adapter, never a disposable native HTML/CSS implementation or preview-specific branch in business components. Read [references/remote-view-preview-host.md](references/remote-view-preview-host.md) for the harness contract.

### Confirmation Dialog Standard

First use [references/human-decision-load-and-progressive-disclosure.md](references/human-decision-load-and-progressive-disclosure.md) to decide whether a confirmation is actually necessary. Treat confirmation as a dedicated interaction pattern only for consequential, destructive, security-sensitive, or irreversible actions; showing information or proving that the user saw it is not sufficient reason to interrupt the flow. Do not use browser-native dialogs or a generic content modal as a confirmation substitute. Reserve ordinary dialogs for forms, details, previews, and other non-confirmation content.

Provide an explicit title, consequence-focused description, Cancel action, and confirmation action. Visually distinguish destructive actions. Resolve dismiss, Escape, overlay close, and Cancel as cancellation. Execute the protected operation only after explicit confirmation. For asynchronous mutations, prevent duplicate submission, expose pending state, and keep failures recoverable. Keep confirmation copy localized and state-driven.

Audit existing confirmation flows when touching this interaction pattern. Verify that maintained UI source contains no browser-native confirmation calls, rebuild generated remote assets, and exercise both cancel and confirm paths in tests or browser verification. For React implementations using shadcn UI, read [references/shadcn-ui.md](references/shadcn-ui.md) before editing.

For React project and remote component development, especially when React is supplied by the host iframe runtime or when TypeScript hover/types appear as `any`, read `references/react-project-development.md` before editing.

### Plugin i18n Standard

Before adding, reviewing, or migrating user-visible copy or locale support, read [references/i18n.md](references/i18n.md). Use one plugin-owned, typed i18n facade per UI surface; components call semantic translation keys and shared `Intl` formatters instead of importing an engine directly.

Never branch on locale to choose user-visible text inside JSX or ordinary component helpers. This includes labels, tooltips, placeholders, empty states, validation errors, confirmations, toast messages, table actions, filenames, and accessibility text. Organize catalogs by view/domain namespace, use the default catalog as the typed key schema, and enforce catalog parity in CI. Keep domain data raw unless its contract explicitly provides localized variants.

Normalize the host iframe locale once at the remote entrypoint with explicit BCP 47 aliases and fallback. Keep `zh-Hans` and `zh-Hant` distinct; do not map every `zh*` locale to Simplified Chinese. Centralize platform key conversion (`en_US` / `zh_Hans`) and third-party editor locale mapping at narrow adapter boundaries.

Backend services and Agent middleware should return stable language-neutral status/error codes plus structured parameters. Localize display labels at the UI boundary and never return localized prose as the only state representation. Pass a normalized locale only when producing inherently user-facing artifacts such as Excel, PDF, Word, email, toast-style action messages, localized manifest metadata, or export filenames.

Agent middleware tool schemas and descriptions should generally remain stable English unless the platform explicitly supports localized tool metadata. For Workbench manifests and platform metadata, use platform localized objects such as `{ en_US, zh_Hans }` and keep their conversion out of business components.

For remote component data loading, route iframe requests through the platform bridge (`requestData` / `executeAction`) and the view provider. Keep initial `getViewData` responses light enough for first paint, then use tab-specific remote pagination for large tables. A stable pattern is:

- Frontend sends `requestData` with `query.page`, `query.pageSize`, `query.search`, and `query.parameters.table`.
- Use one table key per dataset, such as `accounts`, `conversations`, `messages`, or `logs`.
- Return `{ tableKey, table: { key, items, total, page, pageSize } }` from the view provider.
- Keep each tab's filters, page, and page size independent in component state.
- Reset the page to `1` whenever filters change.

`XpertViewQuery.parameters` only supports scalar values or scalar arrays. Do not send nested filter objects directly from a remote component. Serialize complex filters as a JSON string parameter such as `filtersJson`, parse it in the view provider, and tolerate malformed JSON by falling back to `{}`.

Before adding or changing icons for a Workbench, extension view, or remote component, read and follow [references/remote-view-icons.md](references/remote-view-icons.md).

Manifest essentials:

```ts
{
  key: 'contract_review',
  title: { en_US: 'Contract Review', zh_Hans: '合同审核' },
  hostType: 'agent',
  view: {
    type: 'remote_component',
    runtime: 'react',
    protocolVersion: 1,
    component: {
      isolation: 'iframe',
      entry: 'contract-review'
    },
    dataSource: { mode: 'platform' }
  },
  actions: [
    {
      key: 'approve_line',
      label: { en_US: 'Approve', zh_Hans: '确认' },
      actionType: 'invoke',
      placement: 'row'
    }
  ]
}
```

Security and integration rules:

- Do not send tokens, API URLs, assistant IDs, tenant IDs, or organization IDs into the iframe.
- Route iframe data and actions through the platform bridge and view-host.
- Declare every backend interaction in the manifest before the remote component uses it.
- Use file actions for uploads and JSON actions for normal commands.
- For table views, declare pagination/search support in `querySchema`, and keep backend list endpoints tenant/organization scoped before filtering and paginating.

## Tool Completion Events

Use host event subscriptions so existing Workbench views update when Assistant middleware tools finish.

```ts
hostEvents: {
  subscriptions: [
    {
      key: 'contract-review-tool-completed',
      event: 'assistant.tool.completed',
      filter: {
        sources: ['chatkit'],
        toolNames: ['contract_upsert_header', 'contract_upsert_line']
      },
      action: {
        type: 'forward',
        debounceMs: 1000
      }
    }
  ]
}
```

Use `refresh` for simple declarative views. Use `forward` for remote components so the iframe can switch tabs, update query parameters, or refresh only affected panels.

For remote components, implement the event path as a closed protocol, not a best-effort side effect:

1. Middleware mutation tools must return a compact result that includes the mutated business id whenever possible, such as `documentId`, `drawingId`, `recordId`, `versionId`, and a human `message`.
2. The host event publisher must preserve a compact `data.input` and `data.output` summary when forwarding ChatKit tool logs. It may redact host ids before iframe delivery, but it should not drop the target business id. Apply the Tool Contract Design display and payload-filtering rules before forwarding the event.
3. The view manifest must declare `hostEvents.subscriptions` with stable `key`, exact `event`, `sources`, and `toolNames`. Use `action.type: 'forward'` for remote components and a small debounce only for duplicate bursts.
4. The remote bridge must forward the normalized event to the iframe and tolerate common envelope shapes: `event`, `payload`, `data`, `result`, and the whole message as fallback.
5. The remote component must normalize tool events in one tested helper. Read tool name from top-level fields, `payload/data`, `toolCall/tool_call`, `function`, `content`, and JSON string previews. Read target ids from top-level fields, `input`, `args`, `target`, `output/result`, `document/item`, and truncated `argsPreview` when possible.
6. The remote component must keep current selection, current business id, editor instance, dirty flag, and `loadData`/refresh callbacks in refs used by the host event handler. Do not let a `useEffect([])` event listener call a stale render closure.
7. The event handler must log, when debug is enabled, `received -> normalized -> target resolved -> request started -> response received -> state applied/skipped`.
8. Refresh behavior must match the mutation: update lists and metadata, then apply only the affected remote state. For canvas-like editors, use the domain library's remote-change API such as `store.mergeRemoteChanges`; avoid remounting the whole editor for autosave or tool insertions unless the document id changed.
9. Protect local edits deliberately. If the current scene is dirty and the event targets the same document, either merge safely, defer with a visible warning, or force an autosave first. Do not silently discard local changes.

Add tests for the whole event contract:

- Host event conversion from ChatKit logs includes tool name and target id.
- Renderer forwards the event to the iframe and preserves `data.input` / `data.output` summaries.
- Remote event parser handles direct, nested, `toolCall`, `content`, and truncated `argsPreview` shapes.
- Remote host event handler uses the latest refs, resolves the correct target id, calls `requestData`, and applies or skips state with an explicit reason.
- Generated remote component output is checked so the runtime `app.js` cannot drift from TSX source.

## Assistant Template

Contribute an Assistant template so users do not manually assemble middleware, prompts, model settings, state variables, and starter prompts.

For template DSL construction, use `xpert-assistant-dsl-builder` and its [Primary Agent Middleware Defaults](../xpert-assistant-dsl-builder/references/primary-agent-middleware-defaults.md). Every independent Assistant's primary Agent gets todo management and one context-management strategy by default; compose this shared baseline with each role's own domain middleware. Preserve explicit compatible settings, apply conditional capabilities only when needed, and keep defaults in one generator rather than separate role-specific copies.

Treat template installation and template upgrade as different lifecycle operations. Read [references/assistant-template-lifecycle.md](references/assistant-template-lifecycle.md) before acting. For an existing suite, prefer `assistant:suite:init --refresh` with its installation receipt; for an individual UI update, use `Assistant Settings` -> `Update from Template`. Review graph changes and publish the same instances while preserving their models, environments, and resource bindings.

When an App declares `appConfig`, its `assistantTemplateKey` must match exactly one raw `templates[].key` from the same loaded plugin. The host uses that link for first-time organization initialization and repair; it does not infer the link from names and does not automatically upgrade an already healthy installed Assistant when plugin metadata changes. Follow [Plugin Application `appConfig`](references/plugin-application-app-config.md) for the declaration and [references/assistant-template-lifecycle.md](references/assistant-template-lifecycle.md) for later in-place upgrades.

Template contribution should include:

- `type: XpertTypeEnum.Agent`
- `targetApps`
- `targetAppMeta` with `types`, `capabilities`, and `requiredPlugins`
- DSL content
- starter prompts that describe real business tasks
- a prompt that tells the Assistant what to extract, when to preserve evidence, and how to report failure

## Build and Registration

Typical development loop:

```bash
cd <plugin-repo-root>
corepack pnpm install

cd <platform-root>
corepack pnpm plugin:deploy:local \
  --plugin-dir <plugin-repo-root>/acme/contract-review \
  --api-url "$XPERT_API_URL" \
  --scope tenant \
  --tenant-id "$XPERT_TENANT_ID" \
  --manifest-file <temporary-output>/plugin-deployment.json
```

Use `plugin:deploy:local` as the default local lifecycle command when the platform exposes it. It detects the package name, builds and tests the plugin, refreshes an existing local `source=code` registration, falls back to first-time installation with `sourceConfig.workspacePath`, and verifies the loaded descriptor. Use `--skip-build` or `--skip-test` only when those exact validations already passed in the same task.

Deployment invariants:

- Choose installation scope from `meta.level`: `system` and `tenant` plugins use tenant scope (`system` only in the Default tenant); `organization` plugins use organization scope. Do not infer scope from an available ID or staging path.
- `staged successfully`, `restartRequired: true`, or descriptor `loadStatus: pending_restart` requires runtime verification. Restart the selected API when required, then verify descriptor `currentVersion`, loaded status, and an observable runtime capability.
- Plugin deployment and Assistant initialization are separate lifecycles. Deploy the plugin first. For an `appConfig` App, use the host-governed Explore setup flow to create the first scoped Workspace, Knowledge bases, and published Assistant; for a plugin without `appConfig`, provision the Assistant through its normal template flow. Upgrade an existing Assistant in place through the template lifecycle rather than treating either setup path as automatic upgrade.
- Run the full build and test tier once per unchanged source. A later deployment in the same task may use `--skip-build --skip-test`; declared `verify:dist` still protects generated assets.

For multi-Assistant releases, follow [the suite release workflow](../xpert-plugin-development/references/local-release-and-assistant-suite.md). Include all roles and nested dependencies, update existing instances with `--refresh --installation-file`, and recover interrupted releases with `--resume --manifest-file`. Preserve existing models and environments; publish children before callers and verify all published bindings. Suite publication is separate from business execution acceptance.

Prefer username/password login for local deployment. Configure the current OS user's Xpert username and that Xpert account's password as separate macOS Keychain items:

```bash
security add-generic-password \
  -a "$USER" \
  -s xpert-local-plugin-username \
  -U \
  -w "<xpert-username>"

security add-generic-password \
  -a "<xpert-username>" \
  -s xpert-local-plugin-password \
  -U \
  -w
```

The second command securely prompts for the password. `plugin:deploy:local` reads these credentials, calls `/api/auth/login`, keeps the returned JWT in memory only, and may infer the tenant from the login response. `XPERT_USERNAME` plus `XPERT_PASSWORD` is the non-macOS/current-process alternative. An explicit `--token` remains an intentional override; `XPERT_TOKEN` and the legacy `xpert-local-plugin-token` Keychain item are compatibility fallbacks used only when login credentials are absent.

If credentials are missing or incomplete, stop before mutation, show the Keychain commands above, and wait for confirmation before retrying. Never inspect browser Local Storage, cookies, network headers, or shell history for credentials, and never ask the user to paste a password or token into chat or a repository file. Treat a login `401` as invalid credentials; treat an install or refresh `401` as an expired JWT and retry the normal login path without printing any secret.

Do not manually copy or edit the host plugin staging directory. If runtime behavior remains stale after a successful local deployment, restart the local API and rerun `plugin:deploy:local`. For remote archives, use the platform’s [`plugin:deploy:archive` command](../xpert-plugin-development/SKILL.md#deployment-and-verification). Registry distribution and platform-owned built-in plugins use their respective host release workflows.

If the plugin also has an explicitly requested MCP surface, validate that surface with the dedicated Xpert plugin development MCP guidance; keep that validation separate from the Workbench extension view flow.

## Documentation Guidance

When writing user-facing docs for this workflow:

- Prefer conceptual names and code examples over internal source paths.
- Link platform features such as plugin development, custom middleware, Workbench, ChatKit, remote components, Assistant configuration, and plugin installation.
- Say "Agent middleware tools" when referring to tools exposed by middleware.
- Avoid linking these middleware tools to workflow Agent Tool node documentation unless the text is actually about workflow nodes.
- If MCP tools or MCP Apps are explicitly part of the request, link to the dedicated plugin development MCP guidance instead of expanding that protocol detail in this skill.
- Keep docs bilingual only when requested; otherwise follow the target documentation locale.

## Validation Checklist

Before finishing, verify:

- Plugins that register entities, controllers, routes, or equivalent system capabilities declare `meta.level: 'system'` and an explicit stable `meta.artifactNamespace`.
- Runtime, package, and bundle namespace metadata agree; emitted build output preserves the declaration.
- Every entity table name uses `plugin_<artifactNamespace>_<tableKey>`, and all process-global or persisted routes, providers, views, queues, registries, caches, and artifact keys derive from the shared namespace constant unless the platform contract already namespaces them.
- Plugin metadata declares `targetApps`, `targetAppMeta`, business types, and capabilities.
- Product-level Apps that require Explore presentation and governed one-click setup declare a typed `targetAppMeta.xpert.marketplace.contents[]` entry with `type: 'app'` and `appConfig`; ordinary tools, Views, connectors, and templates do not add `appConfig` merely for discoverability.
- Every `appConfig.assistantTemplateKey` matches exactly one same-plugin raw template key, App and managed-resource keys/order are stable, current setup scope uses the supported organization/dedicated/organization-sharing contract, and presentation copy is not mistaken for an authorization or provisioning instruction.
- Local `appConfig` screenshots are packaged and listed under bundle `assets.screenshots`; initialized App tests cover preflight, scoped one-time creation, published Assistant entry, status/health, idempotent retry, degraded repair without Assistant duplication, and the distinction between initialization and template upgrade.
- SDK dependency is a peer dependency.
- Server module registers entities, services, middleware, and view providers.
- Every domain tool has exactly one owning middleware; middleware tool sets are disjoint unless an explicitly tested shared platform tool is intentional. Views are gated by the owning Feature, and Assistant roles receive only directly connected capabilities.
- All plugin entities include `tenantId` and `organizationId`, write paths populate them, and all data reads/mutations are scoped by tenant/organization whenever context is available.
- Middleware tools follow the canonical Tool Contract Design reference, including strict schemas, compact DTOs, `verboseParsingErrors`, localized default titles, middleware-default/tool-override icon inheritance, bounded dynamic summaries, ChatKit payload filtering, and contract tests.
- Programmatically launched specialist subagents follow the Assistant Task orchestration contract, use stable published `agentKey` values, preserve their parent graph relationship and least-privilege capability set, persist platform execution handles separately from domain task ids, finalize through domain tools, and remain recoverable across retries and restarts; long-running Agent workflows without proactive delivery follow the bounded wait-tool contract, preserve durable recovery, propagate cancellation, and prevent duplicate completion replies.
- Data model preserves source evidence, confidence, review status, and failure reasons.
- Workbench manifest declares data source, actions, file actions, host events, and remote component entry when used.
- Remote-component source and generated assets do not access `localStorage` or `sessionStorage`; sandbox regression tests prove initialization still succeeds when Web Storage property access throws `SecurityError`.
- Every new or substantially refactored Workbench follows the enterprise shadcn design principles for task focus, quiet hierarchy, controlled density, action priority, data and status semantics, human-AI accountability, adaptivity, and accessibility; every shadcn/Tailwind Remote View also follows the host theme bridge contract and passes installed-iframe computed-style checks for `--xui-color-border`, `--border`, `--input`, `--ring`, and representative borders.
- Every Remote View records one current-repository shadcn mode: an already local `@xpert-ai/plugin-shadcn-ui` workspace/dependency or CLI-generated project-local components. Source, manifests, aliases, package dependencies, and emitted bundles contain no UI import or resolution path into another checkout.
- Every outermost large Workbench section uses the flat `Title and scoped Actions` / full-width semantic divider / `Content` structure without an outer `Card`; Cards inside Content represent only genuinely independent business objects or interaction surfaces.
- Every Remote View `invokeClientCommand` key is declared in that View manifest's `clientCommands` allowlist and is registered by every intended host surface; tests cover both undeclared-command rejection and successful dispatch.
- Every Extension View context handoff proves the complete path from selected UI state through `assistant.context.set`, ChatKit `request.context`, and LangGraph `configurable.context`; no prompt claims that the model can directly read runtime context unless a tested prompt-injection boundary exists.
- Context-aware tools resolve omitted business identifiers from a typed runtime-context adapter, prefer explicit tool input, revalidate tenant/organization/user access and current server state, and return `no_active_context` instead of failing schema validation when no selection exists.
- `workbench.navigation.open` targets declare and consume the required query contract, preserve scalar `selectionId` and `parameters`, resolve local versus host-composed View keys deliberately, and pass an installed-platform click-through test. Plugin code restores View state from every relevant `initialQuery`, updates UI-only state without refetching unchanged business data, never constructs host URLs, and verifies that two consecutive Assistant execution-record opens plus refresh/back-forward retain the selected plugin page. Verify document identity and dataset request counts as well as final visible state; preserve scope revalidation and access-denial behavior when reusing a document. If the installed host loses a valid View query, report a platform-contract defect instead of adding plugin-side fallback caching or guessed state.
- Every mandatory confirmation is justified by a concrete consequence and uses the designated accessible confirmation primitive; informational or safely reversible flows continue without confirmation and expose concise status plus progressively disclosed detail. Maintained UI source contains no browser-native confirmation calls or generic content-dialog substitutes.
- Remote component table views use scalar query parameters, remote pagination, per-tab filters, and total/page/pageSize metadata instead of fetching all rows into the iframe.
- Source and test code do not use broad type escape hatches (`as any`, `as unknown as`, `: any`, `: unknown`) except for a deliberately isolated compatibility helper; concrete library, SDK, bridge, and mock types are used instead.
- User-visible text uses the shared typed i18n facade; maintained components contain no inline locale-to-text branches, catalogs pass key/parameter completeness checks, and locale/platform/third-party mappings stay in explicit adapter boundaries.
- Assistant template includes required plugins/capabilities and practical starter prompts; upgrading installed Assistants uses the supported suite refresh CLI or `Assistant Settings` -> `Update from Template`, preserves Xpert ids/slugs and operational bindings, and creates a separate instance only when requested; Project-scoped apps use a distinct persisted `workspaceProjectId`, declare the intended `workspaceScope` policy, and bind Primary and subagent conversations, files, FileAssets, and runs to that same trusted Project.
- Tests cover service behavior, middleware tool calls, manifest/view actions, remote component bridge behavior, and end-to-end user flow.
- Interactive Remote View prototypes follow the prototype-as-production standard: one maintained TSX/shadcn/Tailwind implementation and one generated asset set serve preview and production; only the typed Preview Fixture versus real View Provider adapter changes, with no credentials, production data, disposable native HTML/CSS source, or preview-specific business-component branch.
- Substantive Workbench UI changes follow the E2E and visual-validation reference: real built assets, semantic UI and host-state assertions, deterministic screenshot evidence when visual behavior matters, and installed-platform validation for platform-dependent integrations.
- Installed-platform browser validation follows the layered interaction reference when Shadow DOM, iframe, controlled-input, or locator boundaries are present; it preserves host context, avoids sensitive standalone iframe URLs, and verifies every action by observable state.
- Local deployment uses `plugin:deploy:local`, preserves credentials outside logs and repositories, and verifies the loaded plugin descriptor.
- Multi-Assistant releases use a portable profile covering all roles, exact installation receipts for updates, dependency-ordered publication, and resumable release receipts; creation, refresh, and recovery remain distinct operations.
- Optional MCP surfaces, when explicitly requested, are validated separately with the dedicated plugin development MCP checklist.
