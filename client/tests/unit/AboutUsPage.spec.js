import { shallowMount } from '@vue/test-utils'
import AboutUsPage from '@/pages/AboutUsPage.vue'

describe('AboutUsPage.vue', () => {
  it('renders the about us section', () => {
    const wrapper = shallowMount(AboutUsPage)
    const aboutUsSection = wrapper.find('.about-us')
    expect(aboutUsSection.exists()).toBe(true)
  })

  it('contains the GoodBridge mission statement', () => {
    const wrapper = shallowMount(AboutUsPage)
    const missionStatement = wrapper.find('.about-us p')
    expect(missionStatement.text()).toContain('GoodBridge connects professionals who are driven by a sense of purpose or mission')
  })
})
