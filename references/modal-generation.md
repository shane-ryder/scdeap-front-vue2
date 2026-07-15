# Modal Generation

Use this reference when the user wants a page that opens in a modal instead of navigating through the router.

## Local Discovery

Before generating a modal, check whether the current workspace already has:

- `CdModal`
- `modalMixin`
- an existing add or edit modal with centered footer buttons

If the workspace has a strong local modal example, follow it first. Otherwise, use the bundled modal template assets.

## Required Behavior

- `onOk` must validate the form
- the modal footer should provide `保存` and `关闭` buttons by default
- after validation, call a real submit API method
- show loading during the submit request
- close or emit success only after the API succeeds
