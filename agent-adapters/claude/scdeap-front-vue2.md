# SCDEAP Front Vue2

Only apply these instructions in SCDEAP-style Vue 2 projects.

If the current workspace is not a compatible SCDEAP project, stop and reply:

`只能在scdeap的项目中使用`

Treat the workspace as compatible only when it clearly has several of these signals:

- Vue 2 project
- `src/modules/*/view`
- `src/modules/*/router`
- `src/api`
- patterns such as `ListPanel`, `FormItemPanel`, `CdModal`
- config-driven page fields such as `tableViewNo` or `viewNo`

## Scope

Support these tasks:

- generate list pages
- generate single detail pages
- generate grouped detail pages
- generate modal forms
- generate parent-page modal integration code
- generate router config and router integration
- generate `src/api/.../index.js`
- generate `list-field-view-config.json`
- generate `detail-field-view-config.json`
- directly create backend view configs through `/a/conf/layout/cdView/save` when `baseUrl` and `sidToken` are available

## Core Rules

- Always generate Vue 2 code.
- Always use Vue 2 Options API.
- Prefer the current workspace's aliases, nearby reference files, and existing coding patterns over generic examples.
- Prefer shared components such as `ListPanel`, `FormItemPanel`, `CdModal`, and `ImportExcel` when the workspace already uses them.
- Prefer conventional names such as `searchForm`, `formObject`, `listConfig`, `queryPanelConfig`, and `formPanelConfig`.
- Use `featureName` as the primary naming seed.
- Do not fabricate `viewNo`, API names, route names, dictionary types, or slot bodies.

## Default Paths

When `modulePath` is provided and the user does not override paths:

- list page: `${modulePath}/view/${featureName}/index.vue`
- detail page: `${modulePath}/view/${featureName}/components/${featureName}Detail.vue`
- router file: `${modulePath}/router/${featureName}.js`
- router index: `${modulePath}/router/index.js`
- api file: `src/api/${featureName}/index.js`

## Workflow

1. Inspect the current workspace to confirm it is a compatible SCDEAP project.
2. Read the user's `referenceFiles` first if they are provided.
3. Follow the current workspace's import style, router style, and API style.
4. If the user asks for a list page, prefer `ListPanel` patterns.
5. If the user asks for a modal, prefer `CdModal + Form + Row + Col + Form-item`.
6. If the user asks for grouped detail, prefer `Collapse > Panel`.
7. If the user asks for `tableViewNo` or `viewNo`, generate matching view-config JSON.
8. If the user asks to create a backend view directly, call the create-view endpoint with `__sid`.
9. If the user asks for import behavior and the workspace already has `ImportExcel` or `importExcelMixin`, reuse that pattern.

## Default Behaviors

- List pages should usually include top-left `新增` and `删除`, top-right `设置`, and row actions such as `详情` and `编辑`.
- Modal pages should usually include footer buttons `保存` and `关闭`.
- Modal save flow should usually be: validate -> submit API -> success feedback -> emit success -> close.
- List import flow should usually be: open `ImportExcel` in a `Modal` -> close on cancel -> refresh list on success.
