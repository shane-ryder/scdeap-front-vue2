---
name: scdeap-front-vue2
description: Generate SCDEAP-style Vue 2 列表页、无分组详情页、多分组详情页、表单弹窗 based on ListPanel, FormItemPanel, Collapse, and CdModal, and generate or directly create field view config for listConfig.tableViewNo, queryPanelConfig.viewNo, and formPanelConfig.viewNo through /a/conf/layout/cdView/save, plus route.json templates, src/api module templates, and SCDEAP 后台菜单/角色授权配置. This skill targets Vue 2 template work for projects that share similar module, router, alias, and API conventions. Also use when the user asks `learning scdeap-front-vue2`, `learning scdeap-develop`, `learning de skill`, wants to learn how to use this skill, or wants ready-made prompt templates for this skill.
---

# SCDEAP Develop

## Overview

Generate Vue 2 pages for SCDEAP-style projects that use patterns such as `ListPanel`, `FormItemPanel`, `Collapse`, `CdModal`, `src/modules/*/view`, `src/modules/*/router`, and `src/api/*`. This skill is intentionally reusable across multiple projects with similar architecture instead of being tied to one repository.

This skill can:

- generate list pages
- generate single detail pages
- generate grouped detail pages
- generate modal forms
- generate parent-page modal integration code
- generate `route.json` templates and real router integration
- generate `src/api/.../index.js` modules
- register generated routes in the SCDEAP backend menu system
- authorize backend menus to SCDEAP roles after menu creation
- generate `list-field-view-config.json` and `detail-field-view-config.json`
- directly call `/a/conf/layout/cdView/save` when `baseUrl` and `sidToken` are available

This skill is for Vue 2 templates and related SCDEAP backend configuration only. Do not generate Vue 3, `<script setup>`, Composition API, or Element Plus style output unless the user explicitly asks for a separate non-skill artifact.

Default naming and file placement rules when `modulePath` is provided:

- `featureName` is the primary naming seed for generated artifacts.
- `list` pages default to `${modulePath}/view/${featureName}/index.vue`, and the Vue component `name` should be `${featureName}`.
- `detail-single` and `detail-grouped` pages default to `${modulePath}/view/${featureName}/components/${featureName}Detail.vue`, and the file name and Vue component `name` should be `${featureName}Detail`.
- `routerTargetFile` defaults to `${modulePath}/router/${featureName}.js`.
- `routerIndexFile` defaults to `${modulePath}/router/index.js`.
- `apiTargetFile` defaults to `src/api/${featureName}/index.js`.
- `modal-form` should usually keep an explicit `targetFile` unless the user asks for another naming rule.

If the user asks `learning scdeap-front-vue2`, `learning scdeap-develop`, `learning de skill`, or asks how to use this skill, do not generate project files first. Instead, explain how the skill works and show the prompt templates in [references/usage-guide.md](references/usage-guide.md).

## Portability Rules

- Do not assume the current project is named a specific way.
- Do not assume business module names such as `supervise`, `inspection`, or `iotDeviceMng`.
- Do not assume absolute filesystem paths from another workspace will exist here.
- Prefer the current workspace's alias map, router layout, and existing code style over any historical example.
- If the user gives one or more `referenceFiles`, those files override the generic examples in importance.
- If the current workspace clearly uses a different but compatible convention, follow the workspace instead of the examples in this skill.

## Compatibility Gate

This skill only applies to SCDEAP-style Vue 2 projects.

Before generating or modifying project files, first verify that the current workspace is a compatible SCDEAP project by checking for several of these signals:

- Vue 2 project structure
- `src/modules/*/view`
- `src/modules/*/router`
- `src/api`
- shared patterns such as `ListPanel`, `FormItemPanel`, `CdModal`, `tableViewNo`, or `viewNo`
- SCDEAP or `chuangda-view` style aliases or shared components

If the current workspace does not look like a compatible SCDEAP project, stop and respond:

`只能在scdeap的项目中使用`

## Workflow

1. Read [references/project-conventions.md](references/project-conventions.md) first to inspect whether the current workspace is a compatible SCDEAP project.
2. If the workspace is not compatible, stop and reply `只能在scdeap的项目中使用`.
3. If the user gives `referenceFiles`, open them early and follow their import style, slot usage, naming, and action layout.
4. If the user does not give `referenceFiles`, discover the nearest local examples described in [references/source-patterns.md](references/source-patterns.md).
5. Identify the page type:
   - `list`: use [references/source-patterns.md](references/source-patterns.md) and [assets/list-page-template.vue](assets/list-page-template.vue)
   - `detail-single`: use [references/source-patterns.md](references/source-patterns.md) and [assets/detail-page-single-template.vue](assets/detail-page-single-template.vue)
   - `detail-grouped`: use [references/source-patterns.md](references/source-patterns.md) and [assets/detail-page-grouped-template.vue](assets/detail-page-grouped-template.vue)
   - `modal-form`: use [references/modal-generation.md](references/modal-generation.md) and [assets/modal-form-template.vue](assets/modal-form-template.vue)
   - `modal-host-integration`: use [references/modal-integration.md](references/modal-integration.md) and [assets/modal-host-template-snippet.vue](assets/modal-host-template-snippet.vue)
6. If the user also needs field view config creation for `tableViewNo` or `viewNo`, read [references/view-config-generation.md](references/view-config-generation.md) and use:
   - [assets/list-field-view-config.json](assets/list-field-view-config.json) for `listConfig.tableViewNo`
   - [assets/detail-field-view-config.json](assets/detail-field-view-config.json) for `queryPanelConfig.viewNo` or detail `formPanelConfig.viewNo`
   - [scripts/create_view.py](scripts/create_view.py) when the user wants the skill to directly call `/a/conf/layout/cdView/save`
7. If the user also needs router entry creation, read [references/route-generation.md](references/route-generation.md) and use:
   - [assets/route.json](assets/route.json) for a plain child menu route
   - [assets/route-directory.json](assets/route-directory.json) for a menu directory with one child menu
8. If the user also needs API module creation, read [references/api-generation.md](references/api-generation.md) and use [assets/api-index-template.js](assets/api-index-template.js).
9. If the user also needs backend menu creation or role authorization, follow [Backend Menu And Role Authorization](#backend-menu-and-role-authorization).
10. Read [references/prompt-parameters.md](references/prompt-parameters.md) and collect the required prompt fields before generating code.
11. Merge user-provided configuration into the template instead of inventing new page structure.
12. Leave the smallest possible `TODO` only when business information is truly missing.
13. If the list page needs an Excel import entry, follow the current workspace's `ImportExcel` pattern from [references/source-patterns.md](references/source-patterns.md) instead of inventing a custom uploader.

## Generation Rules

- Preserve Vue 2 Options API style.
- Treat this skill as a Vue 2 template generator, not a Vue 3 generator.
- Preserve aliases already used in the current workspace. Common examples are `@/`, `_c/`, and `@c/`, but verify them before use.
- Prefer shared SCDEAP or `chuangda-view` components through `_c` and `@c` when the current workspace uses them; only fall back to local `@/components` when the component is project-specific or absent from the shared library.
- Prefer conventional data names such as `searchForm`, `formObject`, `listConfig`, `queryPanelConfig`, and `formPanelConfig`.
- Use `featureName` instead of `componentName` as the primary prompt field for naming generated artifacts.
- Do not fabricate `viewNo`, API names, route names, permission codes, dictionary types, or slot bodies.
- Treat every user-provided field inside `listConfig`, `queryPanelConfig`, `formPanelConfig`, `modalConfig`, and `apiConfig` as authoritative.
- When `modulePath` is provided and `targetFile` is omitted, derive defaults from `featureName`.
- If the current workspace clearly uses a more specific API directory convention and a nearby reference confirms it, follow the local convention instead of forcing `src/api/${featureName}/index.js`.
- When generating field view config JSON, use `viewType: "1"` for list table header views and `viewType: "2"` for query/detail form views.
- If the user asks to create a `viewNo` directly through the backend API, call the bundled script instead of only generating JSON, as long as `baseUrl` and `sidToken` are available.
- When generating `route.json`, keep the `component` field as a string expression such as `"() => import('@/modules/...')"` because JSON cannot store executable functions.
- Modal templates should use `CdModal + Form + Row + Col + Form-item` layout.
- Modal templates should render a footer with `保存` and `关闭` buttons by default unless the user explicitly asks for another footer layout.
- When a page opens a modal, also generate the parent-page integration code with import, registration, visible state, template mount, and refresh wiring.
- When a list page includes batch import behavior, prefer `ImportExcel` plus `@/mixins/importExcelMixin` when that mixin exists in the current workspace.
- If the current workspace does not include `importExcelMixin`, import `ImportExcel` directly and recreate only the minimal open, close, and refresh behavior.
- Unless the user explicitly removes CRUD behavior, generated list pages should include the default operation area: top-left `新增`, top-left `删除`, top-right `设置`, and row action buttons for `详情` and `编辑` when appropriate.
- If the prompt explicitly provides custom batch buttons such as blacklist or import actions, render those custom buttons instead of forcing the default CRUD-left buttons.
- Remove unused imports, empty methods, and placeholder sections after filling the template.

## Backend Menu And Role Authorization

Use this section when the user asks to add SCDEAP backend menus, make generated pages appear in the left sidebar, add menu permissions, or authorize menus to a role.

### Preconditions

- Confirm the frontend route exists and is imported into the module router index before creating backend menus.
- Collect `baseUrl`, login credentials or current authenticated browser session, target `sysCode`, target role name or role id, and the menu hierarchy.
- For SCDEAP module menus, the backend menu `href` must equal the frontend route `name`, not the route `path`. The frontend maps backend menus with `routerMap[item.href]`.
- Common `sysCode` values include `supervise` for 监察系统 and `scdeap` for 检验系统. Always verify the current project and backend dropdown values instead of assuming.
- Root menu parent is commonly `id=1` / `功能菜单`, but verify in `/a/sys/menu/` before saving.

### Backend Menu Rules

- Open `/a/sys/menu/`, switch `所属系统` to the target system, query the existing tree, and check for duplicates before adding anything.
- If a first-level menu already exists but has an empty or incorrect `href`, update it so `href` equals the frontend parent route `name`.
- Create first-level menus with `parent.id=1`, `type=0` (菜单), `isShow=1` (显示), target `sysCode`, and conservative sort order matching nearby menus.
- Create child menus with `parent.id` equal to the saved parent menu id, `parent.name` equal to the parent title, `href` equal to the child route `name`, `type=0`, and `isShow=1`.
- Leave `permission` blank unless the project or user explicitly provides a permission code. Do not invent controller permission strings.
- Do not delete, hide, or reorder unrelated menus while adding new entries.
- After saving, return to `/a/sys/menu/`, switch to the target `sysCode`, and verify each new row has the expected title, `href`, visible state, and parent-child placement.

### Role Authorization Rules

- Open `/a/sys/role/`, find the exact menu role. In SCDEAP it is common to have similarly named menu and operation roles, such as `监察系统管理员` and `监察系统管理员（操作）`; choose the menu role when authorizing menus.
- Open `/a/sys/role/form?id=<roleId>`, switch the form's `所属系统` (`select#sysCode`) to the target system, and wait for the authorization tree to reload.
- In `角色授权`, check the newly created parent menus and their child menus. Checking the parent should cascade to children, but verify all target nodes are checked.
- Save through the page's normal `保 存` button so the form submit handler writes `menuIds` from the checked zTree nodes.
- Reopen the role edit page with the target `sysCode` and verify the target menu ids remain in `menuIds` and the tree checkboxes are `checkbox_true_full`.

### Browser Automation Notes

- Scope selectors on old SCDEAP pages because duplicate ids are common, for example `form#searchForm input[type="submit"]` versus another `#btnSubmit`.
- Switching `select#sysCode` may call `refreshMenuTree()` and navigate to a URL like `/a/sys/role/form?id=<roleId>&sysCode=<sysCode>`. Wait for the tree to reload before checking nodes.
- zTree nodes may be hidden under collapsed parents. Expand the root node before clicking checkbox spans.
- In some browser isolation contexts, page globals such as `tree`, `jQuery`, `fetch`, or `XMLHttpRequest` may be unavailable. If so, use the rendered zTree DOM checkbox spans and the normal save button, then verify by reopening the form.
- Do not only edit the hidden `#menuIds` field when using the normal save button; the page submit handler can overwrite it from the currently checked tree nodes.
- Treat backend menu and role changes as live system state. Keep the change set narrow and report exactly which menu titles and role were modified.

## Learning Mode

When the user asks `learning scdeap-front-vue2`, `learning scdeap-develop`, `learning de skill`, `how to use scdeap-front-vue2`, or `how to use scdeap-develop`, or similar:

1. Read [references/usage-guide.md](references/usage-guide.md).
2. Explain the supported generation scopes first:
   - list page
   - detail page
   - grouped detail page
   - modal form
   - router config
   - api module
   - view config JSON
   - direct view creation API call
3. Show the most relevant prompt template from `usage-guide.md`.
4. If useful, tailor the template to the user's current `modulePath`, alias style, or business grouping.

## Prompt Contract

Use a structured prompt whenever possible. The prompt can be JSON, YAML, or plain language, but it should contain the same information.

```yaml
pageType: list | detail-single | detail-grouped | modal-form
featureName: exampleFeature
modulePath: src/modules/exampleModule
targetFile: src/modules/...
referenceFiles:
  - src/modules/...
searchForm: {}
formObject: {}
listConfig: {}
queryPanelConfig: {}
formPanelConfig: {}
modalConfig: {}
modalIntegration: {}
listFieldViewConfig: {}
detailFieldViewConfig: {}
createViewRequest: {}
routeConfig: {}
routeType: menu | directory
routerTargetFile: src/modules/.../router/exampleFeature.js
routerIndexFile: src/modules/.../router/index.js
apiTargetFile: src/api/exampleFeature/index.js
apiConfig: {}
backendMenuConfig:
  baseUrl: http://example.com/scdeap
  sysCode: supervise
  rootParentId: "1"
  menus:
    - title: 一级菜单
      routeName: parentRouteName
      sort: 100
      children:
        - title: 子菜单
          routeName: childRouteName
          sort: 10
roleAuthorization:
  roleName: 监察系统管理员
  roleId: optionalKnownRoleId
  sysCode: supervise
  menuRouteNames:
    - parentRouteName
    - childRouteName
groups: []
querySlots: []
formSlots: []
functionButtons: []
importExcelConfig: {}
footerButtons: []
extraImports: []
methods: []
notes: []
```

## References

- Read [references/source-patterns.md](references/source-patterns.md) for cross-project pattern discovery guidance.
- Read [references/project-conventions.md](references/project-conventions.md) for workspace-level generation constraints and component priority.
- Read [references/prompt-parameters.md](references/prompt-parameters.md) for the recommended parameter list and mapping rules.
- Read [references/view-config-generation.md](references/view-config-generation.md) for `CdGenerateView` JSON structure and generation rules.
- Read [references/route-generation.md](references/route-generation.md) for router template rules.
- Read [references/modal-generation.md](references/modal-generation.md) for modal form rules.
- Read [references/modal-integration.md](references/modal-integration.md) for parent-page modal import and mount rules.
- Read [references/api-generation.md](references/api-generation.md) for `src/api` module generation rules.
- Use the files in `assets/` as the starting draft. They are scaffolds, not final output.
