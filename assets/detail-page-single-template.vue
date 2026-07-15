<script>
import FormItemPanel from '_c/page/components/FormItemPanel'
import { Button } from 'view-design'
// __EXTRA_IMPORTS__

export default {
  name: 'ExampleDetailPage',
  components: {
    FormItemPanel,
    Button,
    // __EXTRA_COMPONENTS__
  },
  props: {
    id: {
      type: [String, Number],
      default: null,
    },
    readonly: Boolean,
  },
  data() {
    return {
      loading: false,
      saveLoading: false,
      formObject: {
        // __FORM_FIELDS__
      },
      rules: {
        // __RULES__
      },
      formPanelConfig: {
        viewNo: 'TODO_FORM_VIEW_NO',
        slots: [],
        // __FORM_PANEL_CONFIG_EXTRA__
      },
      // __EXTRA_DATA__
    }
  },
  created() {
    this.init()
  },
  methods: {
    async init() {
      if (this.id) {
        // __LOAD_DETAIL__
      } else {
        // __INIT_NEW_FORM__
      }
    },
    async onSave() {
      const valid = await this.$refs.formRef.validate()
      if (!valid) return
      // __SAVE_DETAIL__
    },
    // __METHODS__
  },
}
</script>

<template>
  <div class="container">
    <Form :model="formObject" :rules="rules" ref="formRef" :labelWidth="140" :disabled="readonly">
      <FormItemPanel v-bind="formPanelConfig" :formObject="formObject">
        <!-- __FORM_SLOT_TEMPLATES__ -->
        <!-- __AFTER_CONFIG_COLUMN__ -->
      </FormItemPanel>
    </Form>

    <div class="d-flex justify-content-center gap10 mt20" v-if="!readonly">
      <Button type="primary" :loading="saveLoading" @click="onSave">保存</Button>
      <!-- __FOOTER_BUTTONS__ -->
    </div>

    <!-- __EXTRA_TEMPLATE__ -->
  </div>
</template>

<style scoped></style>
