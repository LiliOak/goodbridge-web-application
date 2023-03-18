import { shallowMount } from '@vue/test-utils'
import AboutUsPage from '@/pages/AboutUsPage.vue'

describe('AboutUsPage.vue', () => {
  it('renders the about us section', () => {
    const wrapper = shallowMount(AboutUsPage)
    const aboutUsSection = wrapper.find('.container_for_content')
    expect(aboutUsSection.exists()).toBe(true)
  })

  it('contains the GoodBridge mission statement', () => {
    const wrapper = shallowMount(AboutUsPage)
    const missionStatement = wrapper.find('.container_for_content')
    expect(missionStatement.text()).toContain('GoodBridge connects professionals who are driven by a sense of purpose or mission')
  })
})
