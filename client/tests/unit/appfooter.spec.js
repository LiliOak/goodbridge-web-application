import { mount } from '@vue/test-utils'
import AppFooter from '../../src/components/AppFooter.vue'

describe('AppFooter.vue', () => {
  const wrapper = mount(AppFooter)
  it('AppFooter renders', () => {
    expect(wrapper.exists()).toBe(true);
  })
  it('AppFooter has Our Newsletter link', () => {
    expect(wrapper.find('a').text).toMatch('Our Newsletter')
  })
})
