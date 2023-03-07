import { mount } from '@vue/test-utils'
import GetUsers from '../../src/components/GetUsers.vue'

describe('GetUsers.vue', () => {
  it('GetUsers renders', () => {
    const wrapper = mount(GetUsers)
    expect(wrapper.exists()).toBe(true);
  });
  it('Initial users array is empty', () => {
    const users = ['']
    const wrapper = mount(GetUsers)
    expect(wrapper.data.users).toMatch(users);
  })
})
