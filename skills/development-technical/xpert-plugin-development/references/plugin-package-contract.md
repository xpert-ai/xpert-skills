# Plugin Package Contract

Use this reference when creating or reviewing a new Xpert plugin package. It defines the package boundary independently from a specific business feature. Existing Legacy v1 plugins remain supported by the host normalizer and do not need to be rewritten only to satisfy this guide.

## Choose the feature surface first

Start with [Xpert Agent Plugin Creator](../../xpert-agent-plugin-creator/SKILL.md) for Skills, Assistant templates, App setup, Project Types and file-based Project Pipelines. Declare `extensions.xpertai` version 3 and reuse host capabilities.

Keep these declarations independent so installation can initialize only the capabilities the plugin provides:

- `appConfig` for application identity, roles, Assistants, pipelines and UI setup
- `projectTypes` for the project types the application owns
- `projectApps` for project-level application contributions

Use native plugin code only when the feature needs executable Tools or Providers, custom business entities, persistence, or a custom View.

## Strict v2 is the new-plugin standard

The deployable package root must contain these files:

```text
index.cjs.js
index.esm.js
index.d.ts
package.json
```

The package manifest must use the exact entrypoint contract below. Do not add `type: module` blindly. The build must emit a CommonJS file that the host can require and an ESM file that the host can import. If a build changes the module mode or file names, update the host contract and verifier together rather than relying on a fallback.

```json
{
  "name": "@xpert-ai/plugin-example",
  "version": "0.1.0",
  "license": "AGPL-3.0",
  "main": "./index.cjs.js",
  "module": "./index.esm.js",
  "types": "./index.d.ts",
  "exports": {
    ".": {
      "types": "./index.d.ts",
      "import": "./index.esm.js",
      "require": "./index.cjs.js"
    }
  },
  "xpert": {
    "plugin": {
      "level": "organization",
      "artifactNamespace": "example"
    }
  }
}
```

`artifactNamespace` must be stable and unique. Use lowercase letters, numbers and underscores. Select `system`, `tenant` or `organization` from the installation and infrastructure requirements described in [general.md](general.md). A plugin with process-global host infrastructure must use `system` or `tenant`, never `organization`.

Keep the level and namespace identical in every metadata surface that exists, including runtime metadata, `package.json`, and `.xpertai-plugin/plugin.json` or `plugin.json` bundle metadata. Treat a mismatch as a package error.

## Package contents

When `files` is present, include every runtime file required by the plugin, including:

- the Strict v2 entrypoints
- type declarations
- `.xpertai-plugin` or bundle metadata
- remote View assets
- declared images, icons and other runtime assets
- `LICENSE`, `THIRD_PARTY_NOTICES.md` and documentation when they are part of the release contract

The source build may still use a `dist/` directory. `dist/index.js` is a build output or diagnostic path, not a substitute for the Strict v2 deployable root unless the host's package contract explicitly says so.

## Required verification

Run the plugin's typecheck, unit and contract tests, then its declared `verify:dist` check. In an Xpert platform checkout, the shared verifier is:

```sh
corepack pnpm verify:plugin-packages
corepack pnpm test:verify:plugin-packages
```

The verifier must check all of the following:

1. source and emitted package manifests have the same package identity and Strict v2 entries
2. every referenced entrypoint exists in the emitted package root
3. the package can be loaded with both `require()` and dynamic `import()`
4. the clean runtime test runs without `NODE_PATH`, extra symlinks or undeclared host dependencies

For a packed archive, run `npm pack`, extract the actual tarball into a clean directory and repeat the same checks against the extracted package. A source-tree import does not prove that the archive contains the required files.

## Staging and production acceptance

Keep these states separate:

```text
built -> verified -> archived -> staged -> admitted -> running -> accepted
```

For staging and archive acceptance:

1. inspect the archive or staging root and confirm the Strict v2 files are at its root
2. verify package metadata and artifact namespace
3. install or stage without `NODE_PATH` or undeclared host links
4. verify the runtime descriptor and plugin admission result
5. honor `pending_restart` or `restartRequired`
6. restart the API when required
7. check `/api/health/ready`
8. verify one live capability and the actual View or Tool surface

Do not claim runtime acceptance from a passing build, a staged receipt or a source import alone.

## Legacy v1 boundary

Legacy v1 is supported for existing plugins through the host's package normalizer. It may have older entrypoint layout or metadata placement. New plugins must not add another Legacy fallback or copy the old layout. Keep compatibility in the host normalizer and keep new package code Strict v2 only.

## Review checklist

- [ ] Feature declarations use `extensions.xpertai` v3 where applicable.
- [ ] `appConfig`, `projectTypes` and `projectApps` are declared separately.
- [ ] `xpert.plugin.level` matches the intended installation scope.
- [ ] `artifactNamespace` is stable, unique and consistent across metadata.
- [ ] `main`, `module`, `types` and `exports` match the Strict v2 contract.
- [ ] CJS, ESM and declaration files exist at the deployable package root.
- [ ] `files` includes runtime assets and release notices.
- [ ] `verify:dist`, package contract and clean runtime checks pass.
- [ ] The extracted archive loads without `NODE_PATH` or undeclared host links.
- [ ] Staging admission, restart, readiness and one live capability are verified separately.
