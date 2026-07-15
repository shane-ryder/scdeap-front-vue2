# Source Patterns

Use this file to discover equivalent local examples in the current workspace instead of relying on one hard-coded repository.

## List Page Base

Look for a local file that has most of these traits:

- uses `ListPanel`
- uses `searchForm`
- uses `listConfig`
- optionally uses `queryPanelConfig`
- defines row actions in `listConfig.tableAction`
- renders left-side business buttons and a right-side `设置` button

Use that file when the user wants:

- a standard `ListPanel` page
- `searchForm + listConfig + queryPanelConfig`
- a `function` slot with left-side actions and right-side settings
- row actions defined inside `listConfig.tableAction`

If the workspace does not contain a strong local example, fall back to [../assets/list-page-template.vue](../assets/list-page-template.vue).

## List Import Pattern

Look for one or both of these local signals:

- a mixin such as `src/mixins/importExcelMixin.js`
- any page containing `<ImportExcel`

Use that pattern when the user wants:

- a list page with an Excel import entry
- a modal-wrapped `ImportExcel`
- success feedback followed by list refresh
- a local download template through `localTemplate`

Preferred traits:

- use `importExcelMixin` if the workspace provides it
- mount `ImportExcel` inside a `Modal`
- pass an `importExcelConfig` object through `v-bind`
- handle `@on-cancel-modal` and `@on-success`
- allow `viewNo` to be empty when the import only uses a local template file

If the workspace does not provide `importExcelMixin`, import `ImportExcel` directly and implement only the minimal visible-state, close, and refresh logic.

## Grouped Detail Bases

Page-level grouped detail:

- find a page that uses `Collapse > Panel`
- ideally the page mixes `FormItemPanel`, `Table`, and custom blocks

Use that source when the user wants:

- a full page grouped detail form
- multiple sections
- mixed content such as forms, tables, totals, or summary blocks

Modal grouped detail:

- find a modal component that uses `Collapse > Panel` and has a save footer

Use that source when the user wants:

- a modal detail component
- grouped sections with one form panel plus one or more tables
- a save action in the modal footer

Read-only grouped detail:

- find a detail component that is clearly read-only

Use that source when the user wants:

- grouped read-only detail display
- row/col layout instead of `FormItemPanel`
- a table section plus simple footer buttons

If no strong grouped examples exist, fall back to [../assets/detail-page-grouped-template.vue](../assets/detail-page-grouped-template.vue).

## Single Detail Baseline

Use the bundled [../assets/detail-page-single-template.vue](../assets/detail-page-single-template.vue) as the normalized baseline when the user wants:

- one detail page with no `Collapse`
- one main `FormItemPanel`
- save and load methods
- optional footer buttons

If the user or local reference file clearly uses a modal, replace the outer container with `CdModal`.

## Modal Form Baseline

Use the bundled [../assets/modal-form-template.vue](../assets/modal-form-template.vue) together with [modal-generation.md](modal-generation.md) when the user wants:

- a modal form
- `保存` and `关闭` footer buttons
- validation + submit + success emit flow

If the current workspace contains a stronger local modal example, follow that local example first.

## Project-Level Discovery Hints

When you need a local pattern quickly, search the current workspace for:

- `ListPanel`
- `FormItemPanel`
- `CdModal`
- `ImportExcel`
- `showTableConfigPage`
- `tableAction`
- `children: [`

## Common Naming Patterns

Across compatible projects, common method names include:

- `init`
- `search`
- `onSave`
- `toDelete`
- `toDetail`

Common data names include:

- `searchForm`
- `formObject`
- `listConfig`
- `queryPanelConfig`
- `formPanelConfig`

## Notes

- A user-provided `referenceFiles` list is stronger than any discovery rule in this document.
- Prefer one good local example over many loosely related files.
- If the workspace does not contain a strong example for a requested pattern, use the bundled assets instead of inventing a new structure from scratch.
