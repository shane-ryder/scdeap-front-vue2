<script>
import listPanelTableMixin from '@c/mixins/listPanelTableMixin'
import FormItemPanel from '_c/page/components/FormItemPanel'
import CdIconButton from '_c/CdIconButton'
import { handleResponse } from '@c/libs/util'
import { Button } from 'view-design'
// Add importExcelMixin when the list includes ImportExcel-based batch import.
// Example: import importExcelMixin from '@/mixins/importExcelMixin'
// __EXTRA_IMPORTS__

export default {
  name: 'ExampleListPage',
  mixins: [listPanelTableMixin],
  components: {
    FormItemPanel,
    CdIconButton,
    Button,
    // __EXTRA_COMPONENTS__
  },
  data() {
    return {
      delLoading: false,
      detailVisible: false,
      currentRow: {},
      detailId: '',
      detailTitle: '详情',
      searchForm: {
        // __SEARCH_FORM_FIELDS__
        keyword: null,
      },
      listConfig: {
        ref: 'listPage',
        class: 'full-item',
        tableWidth: '100%',
        showOtherQueryPanel: false,
        showCheckBox: true,
        tableViewNo: 'TODO_TABLE_VIEW_NO',
        url: 'TODO_LIST_URL',
        tableAction: {
          title: '操作',
          width: 160,
          key: 'action',
          align: 'center',
          render: (h, { row }) => {
            return (
              <div class={'d-flex justify-content-center gap5'}>
                <Button size="small" onClick={() => this.toDetail(row)}>
                  详情
                </Button>
                <Button size="small" onClick={() => this.toEdit(row)}>
                  编辑
                </Button>
              </div>
            )
          },
        },
        // __LIST_CONFIG_EXTRA__
      },
      queryPanelConfig: {
        viewNo: 'TODO_QUERY_VIEW_NO',
        slots: [],
        // __QUERY_PANEL_CONFIG_EXTRA__
      },
      // __EXTRA_DATA__
    }
  },
  // __COMPUTED__
  created() {
    // __CREATED__
  },
  methods: {
    resolveDetailId(row) {
      return row.id || row.bizId || row.sysid || ''
    },
    openDetailModal(row = {}, title = '详情') {
      this.currentRow = row || {}
      this.detailId = this.resolveDetailId(row || {})
      this.detailTitle = title
      this.detailVisible = true
    },
    toAdd() {
      this.openDetailModal({}, '新增')
    },
    toEdit(row) {
      this.openDetailModal(row, '编辑')
    },
    toDetail(row) {
      this.openDetailModal(row, '详情')
    },
    async toDelete() {
      const rows = this.getSelectedRows('listPage', true)
      if (!rows.length) return
      const ids = rows.map((row) => this.resolveDetailId(row)).filter(Boolean)
      if (!ids.length) return
      this.$Modal.confirm({
        title: '确认删除这些数据吗?',
        onOk: async () => {
          this.delLoading = true
          try {
            // __DELETE_REQUEST__
            // Example:
            // const { data: r } = await deleteExample({ ids: ids.join(',') })
            // handleResponse(r, () => this.search())
          } finally {
            this.delLoading = false
          }
        },
      })
    },
    // __METHODS__
  },
}
</script>

<template>
  <div class="container">
    <ListPanel v-bind="listConfig" :searchForm="searchForm">
      <template #search>
        <FormItemPanel v-bind="queryPanelConfig" :formObject="searchForm">
          <!-- __QUERY_SLOT_TEMPLATES__ -->
        </FormItemPanel>
      </template>

      <template #function>
        <Col span="20">
          <CdIconButton icon="md-add-circle" @click="toAdd">新增</CdIconButton>
          <CdIconButton icon="ios-trash" iconColor="#ed4014" :loading="delLoading" @click="toDelete">删除</CdIconButton>
          <!-- __LEFT_FUNCTION_BUTTONS__ -->
        </Col>
        <Col span="4" class="text-end">
          <CdIconButton icon="md-settings" @click="showTableConfigPage">设 置</CdIconButton>
          <!-- __RIGHT_FUNCTION_BUTTONS__ -->
        </Col>
      </template>

      <!-- __LIST_SLOT_TEMPLATES__ -->
    </ListPanel>

    <!-- Mount the generated detail modal here when the feature includes modal detail/edit support. -->
    <!-- If the list includes batch import, mount ImportExcel in a Modal here and wire @on-success to refresh the list. -->
    <!-- __EXTRA_TEMPLATE__ -->
  </div>
</template>

<style scoped></style>
