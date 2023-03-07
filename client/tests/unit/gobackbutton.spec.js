import { mount } from '@vue/test-utils'
import GoBackButton from '../../src/components/GoBackButton.vue'

describe('GoBackButton.vue', () => {
  it('GoBackButton renders', () => {
    const wrapper = mount(GoBackButton)
    expect(wrapper.exists()).toBe(true);
  });
  it('GoBackButton has button', () => {
    const wrapper = mount(GoBackButton)
    expect(wrapper.find('button').exists()).toBe(true);
  })
})
