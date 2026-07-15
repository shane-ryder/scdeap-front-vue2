# Project Conventions

Use this file as the first-stop reference before generating code for any SCDEAP-style Vue 2 workspace.

## Compatibility Check

Treat the current workspace as compatible only when it clearly looks like a SCDEAP-style project.

Strong compatibility signals include:

- Vue 2 project
- `src/modules/*/view`
- `src/modules/*/router`
- `src/api`
- page patterns such as `ListPanel`, `FormItemPanel`, `CdModal`
- config-driven fields such as `tableViewNo` or `viewNo`

If these signals are absent and the workspace looks like a different architecture, do not continue with this skill. Reply:

`只能在scdeap的项目中使用`

## Discovery Checklist

Before generating code in a new project, inspect the current workspace for:

- `package.json` to confirm Vue 2 and router or store versions
- `vue.config.js`, `build/`, or equivalent config to detect aliases
- `src/main.js` and `src/config/` to understand runtime globals
- one existing list page that uses `ListPanel`
- one existing detail or modal page that uses `FormItemPanel` or `CdModal`
- one business router file under `src/modules/*/router`
- one API module under `src/api/**/index.js`

If the workspace already contains strong local patterns, use them instead of assuming this skill's historical examples.

## Typical Stack

Many compatible projects in this family use:

- Vue `2.x`
- `view-design` or an equivalent iView-compatible UI layer
- `vue-router` `3.x`
- `vuex` `3.x`
- multi-page or modular builds driven from root config

Verify the actual workspace before relying on any version-specific behavior.

## Alias Discovery

Inspect the current workspace's build config first. Common aliases in this project family often include:

- `@` => `src`
- `@c` => shared view library source
- `_c` => shared components
- `_api` => `src/api`
- `_base@`, `_common@`, `_inspection@`, `_supervise@` => module roots

Rules:

- Prefer aliases that already appear in nearby files.
- If the current workspace lacks `_c` or `@c`, do not invent them.
- If a parent file uses relative imports instead of aliases, follow the parent file.

## Component Priority

When the current workspace uses a shared SCDEAP or `chuangda-view` library, prefer shared components first:

- `ListPanel`
- `FormItemPanel`
- `CdIconButton`
- `CdInput`
- `CdSelect`
- `CdDateRange`
- `CdModal`
- `ImportExcel`

Use local `@/components` only when:

- the project defines a stronger business component
- the shared library does not contain the needed component
- nearby reference files already use the local component

## Common Runtime Conventions

In many SCDEAP-style projects:

- `ListPanel` and `FormItemPanel` can load remote config by `tableViewNo` or `viewNo`
- list pages often auto-query unless explicitly disabled
- view config may be cached or remotely loaded
- the runtime may inject helpers, directives, or globals through `main.js`

Verify these behaviors in the current workspace before assuming them.

## Shared Mixins And Helpers

Common reusable pieces in this project family:

- `listPanelTableMixin`
- `modalMixin`
- `onCloseTagPageMixin`
- `cascaderMixin`
- `importExcelMixin`
- `handleResponse` from a shared util module

Rules:

- Reuse an existing mixin when it clearly matches the needed behavior.
- If a mixin exists in the current workspace, prefer it over reimplementing the same logic inline.
- If a mixin does not exist, recreate only the minimal required behavior.

## Router Organization

Typical structure in compatible projects:

- root router files under `src/router/`
- business router indexes under `src/modules/*/router/index.js`
- leaf router files under `src/modules/*/router/*.js`

Rules:

- Add new page routes to the relevant business router file under `src/modules/*/router/*.js`.
- If a new business grouping is introduced, also wire it into that module's `router/index.js`.
- Distinguish clearly between:
  - directory routes: top-level route with `LocalMain.vue` and `children`
  - menu routes: child entries inside an existing `children` array
- Follow the surrounding file's component import style:
  - modern: `() => import('@/modules/...')`
  - legacy: `(resolve) => require([...], resolve)`

## Page Pattern Notes

List pages often:

- use `mixins: [listPanelTableMixin]` or more
- keep `searchForm`, `listConfig`, and optional `queryPanelConfig` in `data`
- define row actions inside `listConfig.tableAction`
- use top-left business buttons and top-right `设置`

Detail pages often:

- use `FormItemPanel` with `viewNo` or local form config
- load detail by route query, prop id, or modal init method
- close by route navigation or modal `v-model`
- use `Collapse > Panel` for grouped sections

Modal pages often:

- use `CdModal`
- use centered `保存` and `关闭` buttons
- validate before submit
- emit success back to the parent page

## File Placement Rules

When the current workspace follows the standard module structure and the user does not override paths:

- list pages usually live under `${modulePath}/view/${featureName}/index.vue`
- detail pages usually live under `${modulePath}/view/${featureName}/components/${featureName}Detail.vue`
- modal pages usually live under the business directory `components` folder
- router files usually live under `${modulePath}/router`

If the user explicitly provides a concrete target path, follow the user's path.

## What The Skill Should Assume

- Generate Vue 2 Options API only.
- Prefer shared library components and helpers first when the workspace uses them.
- Generate router output in two layers when needed:
  - `route.json` template artifact
  - matching insertion into the correct business router file
- Generate API modules under `src/api/<feature>/index.js` by default unless nearby references show a stronger grouping rule.
- Avoid reading large business directories unless the user points to a concrete reference file or the skill needs one local example to discover conventions.
