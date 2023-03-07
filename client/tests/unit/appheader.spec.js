import { mount } from '@vue/test-utils'
import AppHeader from '../../src/components/AppHeader.vue'

describe('AppHeader.vue', () => {
  const wrapper = mount(AppHeader)
  it('AppHeader renders', () => {
    expect(wrapper.exists()).toBe(true);
  });
  it('AppHeader has Home link', () => {
    expect(wrapper.find('span').text).toMatch('Home')
  })
  it('AppHeader has Profile link', () => {
    expect(wrapper.find('span').text).toMatch('Profile')
  })
})
