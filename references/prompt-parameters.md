# Prompt Parameters

Use these parameters as the preferred contract between the external prompt and the templates.

## Framework Constraint

- Always generate Vue 2 code.
- Always use Vue 2 Options API.
- Do not switch to Vue 3, `<script setup>`, Composition API, or a different component library unless the user explicitly asks to leave this template system.

## Common Parameters

Required in most cases:

- `pageType`: `list`, `detail-single`, `detail-grouped`, or `modal-form`
- `featureName`: the primary naming seed for generated files and Vue component names

Optional but useful:

- `targetFile`
- `modulePath`
- `referenceFiles`
- `listFieldViewConfig`
- `detailFieldViewConfig`
- `createViewRequest`
- `modalConfig`
- `modalIntegration`
- `routeConfig`
- `routeType`
- `routerTargetFile`
- `routerIndexFile`
- `apiTargetFile`
- `apiConfig`
- `extraImports`
- `extraComponents`
- `mixins`
- `importExcelConfig`
- `computed`
- `watch`
- `methods`
- `notes`

## List Page Parameters

```yaml
pageType: list
featureName: exampleList
modulePath: src/modules/exampleModule
searchForm:
  keyword: null
listConfig:
  tableViewNo: demo_table_fields
  url: /api/example/list
queryPanelConfig:
  viewNo: demo_query_fields
functionButtons:
  left:
    - label: 新增
  right:
    - label: 设置
importExcelConfig:
  title: 导入
  url: /api/example/import
  viewNo: ''
```

Rules:

- Treat every field under `listConfig` as a direct pass-through.
- Build `searchForm` from the prompt. Do not infer fields the user did not request.
- If `functionButtons` is omitted, scaffold default CRUD buttons.
- If `importExcelConfig` is provided, prefer the current workspace's existing `ImportExcel` pattern.

## Detail Parameters

```yaml
pageType: detail-single
featureName: example
modulePath: src/modules/exampleModule
formObject:
  id: null
  name: ''
formPanelConfig:
  viewNo: demo_detail_form_fields
```

Rules:

- Build `formObject`, `rules`, and `formPanelConfig` directly from the prompt.
- If `loadDetail` or `saveDetail` is missing, leave a focused `TODO`.

## Route Parameters

```yaml
featureName: deviceFeature
modulePath: src/modules/businessModule
routeType: menu
routeConfig:
  path: deviceFeature
  name: deviceFeature
  meta:
    title: 设备功能
    rootRouter: deviceMng
  component: "() => import('@/modules/businessModule/view/deviceFeature')"
```

Rules:

- Keep `component` as a string in `route.json`.
- Ask a concise question if `routeType` is missing and real router integration is requested.

## API Parameters

```yaml
featureName: deviceFeature
apiTargetFile: src/api/deviceFeature/index.js
apiConfig:
  baseUrl: /api/deviceFeature
  methods:
    - name: saveDeviceFeature
      method: POST
      url: /save
      payload: data
```

Rules:

- Default to `src/api/${featureName}/index.js` unless nearby references show a stronger grouping rule.
- Follow the current workspace's request wrapper style.
