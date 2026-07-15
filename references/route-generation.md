# Route Generation

Use this reference when the user wants router template output or real router integration into `src/modules/*/router`.

## First Decision: `menu` Or `directory`

There are two materially different router shapes in most SCDEAP-style projects:

- `menu`: append a child route into an existing `children` array
- `directory`: create a top-level menu directory route, usually with `LocalMain.vue`, then place one or more child menu routes inside `children`

If the user asks for real router integration and does not specify which one they want, ask one concise question before editing router code.

## Menu Route Shape

Use this shape when the target router file already contains a directory route and you only need to add a child menu:

```js
{
  path: 'deviceFeature',
  name: 'deviceFeature',
  meta: {
    title: '设备功能',
    rootRouter: 'deviceMng',
  },
  component: () => import('@/modules/businessModule/view/deviceFeature'),
}
```

## Directory Route Shape

Use this shape when the user wants a new menu directory plus its child menu:

```js
{
  path: '/deviceMng',
  name: 'deviceMng',
  meta: {
    title: '设备管理',
    icon: 'menu_device',
  },
  component: () => import('@/components/main/LocalMain.vue'),
  children: [
    {
      path: 'deviceFeature',
      name: 'deviceFeature',
      meta: {
        title: '设备功能',
        rootRouter: 'deviceMng',
      },
      component: () => import('@/modules/businessModule/view/deviceFeature'),
    },
  ],
}
```

## JSON Constraint

`route.json` and `route-directory.json` are stored as JSON, so the `component` field cannot be an executable function inside the file.

Keep `component` as a string expression like:

- `"() => import('@/modules/...')"`
- `"() => import('@/components/main/LocalMain.vue')"`

When turning the template into a real router object, unwrap the string in `component`.

## Router Integration In The Current Workspace

Do not stop at the JSON template if the user asks for real project integration.

### If `routerTargetFile` Is Specified

1. Open that business router file.
2. If `routeType=menu`, append the generated child route into the correct `children` array.
3. If `routeType=directory`, append a new top-level directory route object into the exported router array.
4. Preserve the surrounding lazy-load style.

### If `routerTargetFile` Is Not Specified

1. If both `modulePath` and `featureName` are provided, derive:
   - `routerTargetFile`: `${modulePath}/router/${featureName}.js`
   - `routerIndexFile`: `${modulePath}/router/index.js`
2. Create or update the router file under that directory.
3. Register the router file in `routerIndexFile`.

## Practical Guidance

- Keep `path` and `name` consistent unless the user explicitly wants them different.
- Keep `component` aligned with the generated page file path.
- Prefer router import paths that start with `@/` when the workspace uses that alias.
- If the route is a detail page, consider `hideInMenu: true`.
