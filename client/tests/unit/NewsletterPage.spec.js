import { shallowMount } from '@vue/test-utils';
import NewsletterPage from '@/pages/NewsletterPage.vue'

// Define the test suite
describe('NewsletterPage.vue', () => {
  // Test case 1: Check if the title prop is rendered correctly
  it('renders the title ', () => {
    const title = 'Welcome to GoodBridge Newsletter'
    const wrapper = shallowMount(NewsletterPage, {
      propsData: { title }
    })
    expect(wrapper.find('h2').text()).toBe('Welcome to GoodBridge Newsletter')
  })

  // Test case 2: Check if the email input element exists
  it('renders the email input element', () => {
    const wrapper = shallowMount(NewsletterPage)
    expect(wrapper.find('input[type="email"]'))
  })
})
