# Usage Guide

Use this file when the user asks `learning scdeap-front-vue2`, `learning scdeap-develop`, `learning de skill`, or wants prompt templates for this skill.

## Usage Boundary

This skill is only for SCDEAP-style Vue 2 projects.

If the current workspace is not a SCDEAP-style project, the correct response is:

`只能在scdeap的项目中使用`

## What This Skill Can Generate

- Vue 2 list pages
- Vue 2 single detail pages
- Vue 2 grouped detail pages
- Vue 2 modal forms
- parent-page modal integration code
- route templates and router integration
- `src/api/<feature>/index.js`
- `list-field-view-config.json`
- `detail-field-view-config.json`
- direct backend view creation through `/a/conf/layout/cdView/save`

## Cross-Project Positioning

This skill is meant for multiple SCDEAP-style projects that share similar architecture, for example:

- `src/modules/*/view`
- `src/modules/*/router`
- `src/api/*`
- Vue 2 + shared components such as `ListPanel`, `FormItemPanel`, and `CdModal`

When moving between projects, the skill should first follow the current workspace's aliases, router layout, and nearby reference files.

## Default File Placement

If `modulePath` is provided and explicit output paths are omitted:

- list pages: `${modulePath}/view/${featureName}/index.vue`
- detail pages: `${modulePath}/view/${featureName}/components/${featureName}Detail.vue`
- `routerTargetFile`: `${modulePath}/router/${featureName}.js`
- `routerIndexFile`: `${modulePath}/router/index.js`
- `apiTargetFile`: `src/api/${featureName}/index.js`
- modal pages: prefer an explicit `targetFile` unless the user gives another naming rule

## General Prompt Template

```yaml
使用 $scdeap-front-vue2

需求:
  - 必须使用 Vue2 Options API
  - 根据模板生成页面
  - 如果需要，生成 router
  - 如果需要，生成 src/api 下的接口文件
  - 如果需要，生成或直接创建 viewNo

pageType: list | detail-single | detail-grouped | modal-form
featureName: 功能名
modulePath: src/modules/业务模块
targetFile: 可选，未传时按 modulePath + featureName 推导
referenceFiles:
  - src/modules/xxx/xxx.vue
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
routeType: menu | directory
routeConfig: {}
routerTargetFile: 可选
routerIndexFile: 可选
apiTargetFile: 可选
apiConfig: {}
notes: []
```

## List Page Template

```yaml
使用 $scdeap-front-vue2

pageType: list
featureName: deviceFeature
modulePath: src/modules/businessModule
searchForm:
  keyword: null
  status: null
listConfig:
  tableViewNo: demo_device_feature_result_fields
  url: /api/deviceFeature/findPage
queryPanelConfig:
  viewNo: demo_device_feature_query_fields
  slots: []
```

## Modal Form Template

```yaml
使用 $scdeap-front-vue2

pageType: modal-form
featureName: DeviceFeatureEditModal
targetFile: src/modules/businessModule/view/deviceFeature/components/DeviceFeatureEditModal.vue
modalConfig:
  title: 设备功能维护
  size: small
modalIntegration:
  hostTargetFile: src/modules/businessModule/view/deviceFeature/index.vue
  importPath: '@/modules/businessModule/view/deviceFeature/components/DeviceFeatureEditModal.vue'
  featureName: DeviceFeatureEditModal
  visibleKey: editVisible
  refName: editModalRef
  successEvent: onOk
  successHandler: loadList
  openMethod: openEditModal
  initMode: nextTick
  initCall: this.$refs.editModalRef.init(row)
```

## Router Template

```yaml
使用 $scdeap-front-vue2

routeType: menu
featureName: deviceFeature
modulePath: src/modules/businessModule
routeConfig:
  path: deviceFeature
  name: deviceFeature
  meta:
    title: 设备功能
    rootRouter: deviceMng
  component: "() => import('@/modules/businessModule/view/deviceFeature')"
```

## API Module Template

```yaml
使用 $scdeap-front-vue2

featureName: deviceFeature
apiTargetFile: src/api/deviceFeature/index.js
apiConfig:
  baseUrl: /api/deviceFeature
  methods:
    - name: findDeviceFeaturePage
      method: POST
      url: /findPage
      payload: params
    - name: getDeviceFeatureDetail
      method: GET
      url: /getDetail
      payload: params
    - name: saveDeviceFeature
      method: POST
      url: /save
      payload: data
```

## Direct View Creation Template

```yaml
使用 $scdeap-front-vue2

createViewRequest:
  enabled: true
  kind: detail
  viewNo: demo_test_view_no
  payloadSource: detailFieldViewConfig
```
