import { shallowMount } from '@vue/test-utils'
import AppFooter from '@/components/AppFooter.vue'

describe('AppFooter.vue', () => {
  // Test case 1: Check if the footer content is rendered
  it('renders the footer content', () => {
    const wrapper = shallowMount(AppFooter)
    expect(wrapper.find('.footer-content').exists()).toBe(true)
  })
  // Test case 2: Check if the newsletter link is rendered
  it('renders the newsletter link', () => {
    const wrapper = shallowMount(AppFooter)
    expect(wrapper.find('a[href="/newsletter"]').exists())
  })
})
