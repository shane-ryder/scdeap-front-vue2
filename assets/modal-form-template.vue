<template>
  <CdModal
    :value.sync="value"
    title="TODO_MODAL_TITLE"
    size="small"
    :loading="saveLoading"
    @on-ok="onOk"
    @on-cancel="onCancel"
  >
    <Form ref="formRef" :model="form" :rules="rules" :labelWidth="120" class="detail-form-item">
      <Row>
        <!-- __FORM_LAYOUT__ -->
        <Col span="24">
          <Form-item label="备注" prop="remark">
            <CdInput v-model="form.remark" type="textarea" :rows="4" placeholder="请输入" />
          </Form-item>
        </Col>
      </Row>
    </Form>

    <template #footer>
      <div style="text-align: center">
        <Button type="primary" :loading="saveLoading" @click="onOk">保存</Button>
        <Button @click="onCancel">关闭</Button>
      </div>
    </template>
  </CdModal>
</template>

<script>
import modalMixin from '@c/mixins/modalMixin'
import CdModal from '_c/CdModal'
import CdInput from '_c/CdInput'
import { handleResponse } from '@c/libs/util'
import { Button } from 'view-design'
// __EXTRA_IMPORTS__

export default {
  name: 'ExampleModalForm',
  mixins: [modalMixin],
  components: {
    Button,
    CdModal,
    CdInput,
    // __EXTRA_COMPONENTS__
  },
  props: {
    id: {
      type: [String, Number],
      default: null,
    },
    initData: {
      type: Object,
      default: () => ({}),
    },
  },
  data() {
    return {
      saveLoading: false,
      form: {
        // __FORM_FIELDS__
        remark: '',
      },
      rules: {
        // __RULES__
      },
    }
  },
  created() {
    this.init()
  },
  methods: {
    async init() {
      this.form = {
        ...this.form,
        ...this.initData,
      }
      if (this.id) {
        // __LOAD_DETAIL__
      }
    },
    onOk() {
      this.$refs.formRef.validate(async (valid) => {
        if (!valid) return
        this.saveLoading = true
        try {
          // __SUBMIT_API__
          // On success: emit the parent success event, then close the modal.
          // this.$emit('onOk', result)
          // this.onCancel()
        } finally {
          this.saveLoading = false
        }
      })
    },
    // __METHODS__
  },
}
</script>

<style scoped></style>
