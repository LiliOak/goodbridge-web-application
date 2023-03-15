import { shallowMount } from '@vue/test-utils'
import MainPage from '@/pages/MainPage.vue'

describe('MainPage.vue', () => {
  // Test case 1: Check if the "Welcome to GoodBridge" title is rendered correctly
  it('renders the title', () => {
    const wrapper = shallowMount(MainPage)
    expect(wrapper.find('h1').text()).toContain('Welcome to GoodBridge')
  })

  // Test case 2: Check if the "Login" and "Sign-Up" buttons exist
  it('renders the "Login" and "Sign-Up" buttons', () => {
    const wrapper = shallowMount(MainPage)
    const loginButton = wrapper.find('#login-button')
    expect(loginButton.exists()).toBe(true)
    expect(loginButton.text()).toBe('Login')
    const signupButton = wrapper.find('#signup-button')
    expect(signupButton.exists()).toBe(true)
    expect(signupButton.text()).toBe('Sign Up')
  })
})
