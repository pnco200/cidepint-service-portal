import { expect, it, vi } from 'vitest'
import { flushPromises, mount } from '@vue/test-utils'
import axios from 'axios'
import ServiceListView from '@/views/ServiceListView.vue'

vi.mock('axios', () => ({ default: { get: vi.fn() } }))

it('keeps the current page when types load and starts a new search on page one', async () => {
  axios.get.mockImplementation(async (url, options) => {
    if (url.endsWith('/types')) return { data: { ANALISIS: 'Análisis' } }
    return {
      data: { data: [{ id: 1, name: 'Matematica' }], page: options.params.page, per_page: 5, total: 8 }
    }
  })
  const wrapper = mount(ServiceListView, { global: { stubs: { RouterLink: true } } })
  await flushPromises()
  expect(wrapper.text()).toContain('Pagina 1 de 2')

  const button = text => wrapper.findAll('button').find(item => item.text() === text)
  await button('Siguiente').trigger('click')
  await flushPromises()
  expect(wrapper.text()).toContain('Pagina 2 de 2')

  await wrapper.get('input').setValue('Algebra')
  await wrapper.get('select').setValue('ANALISIS')
  await button('Buscar').trigger('click')
  await flushPromises()
  expect(axios.get).toHaveBeenLastCalledWith(expect.stringMatching(/\/api\/services\/search$/), {
    params: { q: 'Algebra', type: 'ANALISIS', page: 1 }
  })
  expect(wrapper.text()).toContain('Pagina 1 de 2')
})
