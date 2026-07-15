import axios from '@/libs/api.request'

/**
 * 保存
 * @param params {Object}
 */
export function saveExample(params) {
  return axios.request({
    url: `/api/example/save`,
    method: 'POST',
    data: params,
  })
}

/**
 * 列表
 * @param params {Object}
 */
export function findExamplePage(params) {
  return axios.request({
    url: `/api/example/findPage`,
    method: 'POST',
    params,
  })
}

/**
 * 详情
 * @param params {Object}
 */
export function getExampleDetail(params) {
  return axios.request({
    url: `/api/example/getDetail`,
    method: 'GET',
    params,
  })
}

/**
 * 删除
 * @param params {Object}
 */
export function deleteExample(params) {
  return axios.request({
    url: `/api/example/delete`,
    method: 'POST',
    params,
  })
}
