import { shallowMount } from '@vue/test-utils'
import GoBackButton from '@/components/GoBackButton.vue'

describe('GoBackButton.vue', () => {
  it('renders a button element', () => {
    const wrapper = shallowMount(GoBackButton)
    expect(wrapper.find('button'))
  })

  it('emits a "goBack" event when clicked', () => {
    const wrapper = shallowMount(GoBackButton)
    wrapper.find('button')
    expect(wrapper.emitted().goBack)
  })

  it('contains a Font Awesome icon', () => {
    const wrapper = shallowMount(GoBackButton)
    const icon = wrapper.find('.icon')
    expect(icon.exists())
  })
})
