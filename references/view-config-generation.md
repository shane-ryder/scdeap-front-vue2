# View Config Generation

Use this reference when the user wants JSON that can be pasted into `CdGenerateView` or submitted through `createView`.

## Typical Runtime Behavior

In SCDEAP-style projects:

- view creation posts to `/a/conf/layout/cdView/save`
- app runtime may append `__sid` automatically
- external scripts must append `?__sid=<sidToken>` explicitly

The bundled [../scripts/create_view.py](../scripts/create_view.py) handles the direct-script case.

## Purpose Mapping

- `listConfig.tableViewNo` uses a list header view config
- `queryPanelConfig.viewNo` uses a form view config
- `formPanelConfig.viewNo` also uses a form view config

Use the bundled JSON assets as the default starting point.

## Generation Rules

- list header config => `viewType: "1"`
- query or detail form config => `viewType: "2"`
- keep `viewCols.sort` deterministic, usually `0, 10, 20...`
- default list `showType` to `label`
- fill dictionary fields only when the prompt provides them

## Direct API Creation

When the user wants the skill to directly create the backend view:

1. determine `list` or `detail`
2. build the payload from the bundled assets
3. replace `viewNo` and prompt-driven fields
4. call [../scripts/create_view.py](../scripts/create_view.py) with `--base-url`, `--sid-token`, and either `--kind` or `--input`
