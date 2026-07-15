<!-- Parent page modal integration snippet -->

<!-- template -->
<ExampleModalForm
  v-if="exampleModalVisible"
  v-model="exampleModalVisible"
  ref="exampleModalRef"
  @onOk="loadList"
/>

<script>
import ExampleModalForm from '@/modules/待替换/components/ExampleModalForm.vue'

export default {
  components: {
    ExampleModalForm,
  },
  data() {
    return {
      exampleModalVisible: false,
    }
  },
  methods: {
    openExampleModal(row) {
      this.exampleModalVisible = true
      this.$nextTick(() => {
        if (this.$refs.exampleModalRef && this.$refs.exampleModalRef.init) {
          this.$refs.exampleModalRef.init(row)
        }
      })
    },
  },
}
</script>
