import { shallowMount } from '@vue/test-utils';
import ContactUsPage from '@/pages/ContactUsPage.vue';

describe('ContactUsPage.vue', () => {
  it('renders the title ', () => {
    const title = 'Contact us'
    const wrapper = shallowMount(ContactUsPage, {
      propsData: { title }
    })
    expect(wrapper.find('h1').text()).toBe('Contact us')
  })

})
