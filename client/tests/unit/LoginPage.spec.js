import { shallowMount } from '@vue/test-utils'
import LoginPage from '@/pages/LoginPage.vue'


describe('LoginPage.vue', () => {
  // Test case 1: Check if the title exists
  it('renders the title', () => {
    const wrapper = shallowMount(LoginPage)
    expect(wrapper.find('h2').text()).toContain('Login')
  })

   // Test case 2: Check if the subtitle exists
   it('renders the subtitle', () => {
    const wrapper = shallowMount(LoginPage)
    expect(wrapper.find('h3').text()).toContain('Or sign up')
  })

  // Test case 3: Check if the login buttons are rendered correctly
  it('renders the login buttons', () => {
    const wrapper = shallowMount(LoginPage)
    const buttons = wrapper.findAll('.button')
    expect(buttons.length).toBe(4)
    expect(buttons.at(0).find('img').attributes('src'))
    expect(buttons.at(1).find('img').attributes('src'))
    expect(buttons.at(2).find('img').attributes('src'))
    expect(buttons.at(3).find('img').attributes('src'))
  })
})

