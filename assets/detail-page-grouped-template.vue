<script>
import FormItemPanel from '_c/page/components/FormItemPanel'
import { Button } from 'view-design'
// __EXTRA_IMPORTS__

export default {
  name: 'ExampleGroupedDetailPage',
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
      defaultOpenPanels: ['1'],
      formObject: {
        // __FORM_FIELDS__
      },
      rules: {
        // __RULES__
      },
      groupConfigs: {
        baseInfo: {
          viewNo: 'TODO_GROUP_VIEW_NO',
          slots: [],
        },
        // __GROUP_CONFIGS__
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
      <Collapse :value="defaultOpenPanels" simple>
        <Panel name="1">
          <span>基础信息</span>
          <template #content>
            <FormItemPanel v-bind="groupConfigs.baseInfo" :formObject="formObject">
              <!-- __BASE_INFO_SLOT_TEMPLATES__ -->
            </FormItemPanel>
          </template>
        </Panel>

        <!--
          __GROUP_PANELS__

          Form panel example:
          <Panel name="2">
            <span>扩展信息</span>
            <template #content>
              <FormItemPanel v-bind="groupConfigs.extraInfo" :formObject="formObject">
                ...
              </FormItemPanel>
            </template>
          </Panel>

          Table panel example:
          <Panel name="3">
            <span>设备列表</span>
            <template #content>
              <Table :data="deviceList" :columns="deviceColumns" border />
            </template>
          </Panel>

          Custom panel example:
          <Panel name="4">
            <span>附件信息</span>
            <template #content>
              ...
            </template>
          </Panel>
        -->
      </Collapse>
    </Form>

    <div class="d-flex justify-content-center gap10 mt20" v-if="!readonly">
      <Button type="primary" :loading="saveLoading" @click="onSave">保存</Button>
      <!-- __FOOTER_BUTTONS__ -->
    </div>

    <!-- __EXTRA_TEMPLATE__ -->
  </div>
</template>

<style scoped></style>
