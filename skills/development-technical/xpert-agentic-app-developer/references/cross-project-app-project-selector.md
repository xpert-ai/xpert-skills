# Cross-Project App Project Selector

Use this reference when an App Workbench needs to switch between multiple Xpert
Projects that belong to the same App and project type. The selector is an App
view concern. Project ownership, membership, and authorization remain platform
concerns.

## Boundary

- A Workbench View represents one ERP App. Its first-level menus stay inside
  that App's sidebar.
- The selector lists Projects readable by the current user whose
  `applicationKey` and `projectTypeKey` match the App's declared identity.
- The App does not maintain a second Project directory and does not infer
  membership from business records.
- Selecting a Project changes the host Assistant Project context. It is not a
  business mutation and it must not grant edit, approval, pipeline, or tool
  permissions for the target Project.

## Capability contract

Declare the Project access capability with the read-only directory flag:

```ts
{
  type: 'runtime',
  capability: ProjectAccessRuntimeCapability.id,
  operations: ['assertEdit', 'listReadable'],
  projectDirectory: true
}
```

Use the request-scoped capability registry supplied to the View provider. Call
`listReadable({ actor })` with the trusted host context. The host must continue
to apply tenant, organization, membership, archived-Project, and plugin caller
scope filters.

`projectDirectory: true` is narrowly scoped. For a project-delegated session it
allows `listReadable` to read the user's Project directory. It must not broaden
`assertEdit`, business reads or writes, Pipeline commands, approvals, or Agent
tool calls beyond the selected Project.

## App-side filtering and ordering

Filter the returned directory in the App provider using exact identity values:

```ts
const compatible = projects.filter(
  (project) =>
    project.applicationKey === APP_APPLICATION_KEY &&
    project.projectTypeKey === APP_PROJECT_TYPE_KEY
)
```

Keep the currently selected Project visible and place it first. Use the
platform directory result as the source of names and IDs. A host-provided
fallback may preserve the current option when the directory capability is
temporarily unavailable, but it must not invent additional Projects.

Never show Projects from another App, another project type, another tenant or
organization, or a Project that was only found in plugin-owned business data.

## Switching and refresh

Render the options through the platform's Shadcn control and invoke the public
navigation command with the selected Project ID:

```ts
{
  commandKey: WORKBENCH_NAVIGATION_OPEN_COMMAND,
  payload: { target: 'assistant.project', projectId }
}
```

Do not construct ChatKit URLs, mutate browser history, or change a conversation's
persisted Project in plugin code. After the host switches context, the View must
accept the new `initialQuery`/host context, reload Project-scoped business data,
and reject stale responses from the previous Project. The selected Project
should remain the primary `selectionId` when the View exposes deep-linkable
selection state.

## Required acceptance matrix

Verify all four layers separately:

1. **Runtime permission** — the project-delegated session can call
   `listReadable` only when `projectDirectory: true` is explicitly granted.
2. **Provider filtering** — two same-App/same-type Projects are returned and a
   different App or project type is excluded.
3. **Remote View rendering** — the current Project is selected, the options are
   visible, and the control exposes accessible labels and keyboard interaction.
4. **Browser behavior** — selecting another Project changes the host Project
   route/context, the current name, counts and business rows update, and
   switching back restores the original data.

Also test a missing capability, a denied Project, an archived Project, an empty
directory, and a list failure. These states should fail closed or fall back only
to the current verified option. Do not claim cross-Project support from unit
tests alone. Record the live API readiness, runtime load state, and browser
evidence for the installed package.
