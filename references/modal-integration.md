# Modal Integration

Use this reference when the generated modal is opened from a parent list or detail page and the parent page also needs the correct import and mount code.

## Discovery Rule

Before patching a parent page, inspect that page's existing:

- import alias style
- `components` registration style
- visible-state naming style
- event naming style

Follow the parent file first. The snippets below are normalized examples.

## Expected Parent-Page Changes

When a modal is opened from a page, generate all of these pieces together:

1. Import

```js
import DeviceFeatureEditModal from '@/modules/businessModule/view/deviceFeature/components/DeviceFeatureEditModal.vue'
```

2. Components registration

```js
components: {
  DeviceFeatureEditModal,
}
```

3. Data state

```js
data() {
  return {
    editVisible: false,
  }
}
```

4. Template mount

```vue
<DeviceFeatureEditModal
  v-if="editVisible"
  v-model="editVisible"
  ref="editModalRef"
  @onOk="loadList"
/>
```

5. Open method

```js
openEditModal(row) {
  this.editVisible = true
  this.$nextTick(() => {
    this.$refs.editModalRef.init(row)
  })
}
```

## Rules

- Match the alias style already used by the parent file.
- Prefer `v-if` together with `v-model` unless the parent page clearly uses another pattern.
- Use `@onOk` as the default success event unless the child component defines another explicit event.
- If the modal is used for add or edit and needs row data, prefer `ref + $nextTick + child init method`.
