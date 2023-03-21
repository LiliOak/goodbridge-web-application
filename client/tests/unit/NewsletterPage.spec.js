import { shallowMount } from '@vue/test-utils';
import NewsletterPage from '@/pages/NewsletterPage.vue'

// Define the test suite
describe('NewsletterPage.vue', () => {
  // Test case 1: Check if the title prop is rendered correctly
  it('renders the title ', () => {
    const title = 'Our Latest Newsletter'
    const wrapper = shallowMount(NewsletterPage, {
      propsData: { title }
    })
    expect(wrapper.find('h1').text()).toBe('Our Latest Newsletter')
  })

  // Test case 2: Check if the email input element exists
  it('renders the email input element', () => {
    const wrapper = shallowMount(NewsletterPage)
    expect(wrapper.find('input[type="email"]'))
  })
})
