import { describe, expect, it } from 'vitest'
import { mount } from '@vue/test-utils'
import RequestForm from '../RequestForm.vue'

describe('RequestForm', () => {
  it('submits the selected service and clears the description', async () => {
    const wrapper = mount(RequestForm, { props: { serviceId: 3 } })
    const description = wrapper.get('textarea')
    await description.setValue('Análisis de una muestra de pintura')
    await wrapper.get('form').trigger('submit')

    expect(wrapper.emitted('submitRequest')).toEqual([
      [{ serviceId: 3, description: 'Análisis de una muestra de pintura', files: null }]
    ])
    expect(description.element.value).toBe('')
    expect(wrapper.text()).toContain('ID del servicio: 3')
  })

  it('requires a description and accepts a request without a file', async () => {
    const wrapper = mount(RequestForm, { props: { serviceId: 1 } })
    const form = wrapper.get('form').element
    expect(form.checkValidity()).toBe(false)
    await wrapper.get('textarea').setValue('Consultar disponibilidad')
    expect(form.checkValidity()).toBe(true)
  })
})
