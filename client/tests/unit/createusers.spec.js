import { mount } from '@vue/test-utils'
import CreateUsers from '../../src/components/GetUsers.vue'

describe('CreateUsers.vue', () => {
  const wrapper = mount(CreateUsers)
  it('CreateUsers renders', () => {
    expect(wrapper.exists()).toBe(true);
  });
  it('Initial users array is empty', () => {
    const users = ['']
    expect(wrapper.data.users).toMatch(users);
  })
  it('Has first name input', () => {
    expect(wrapper.find('input')).toHaveAttribute('id', 'firstName');
  })
})
