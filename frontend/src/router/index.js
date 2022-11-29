import Vue from 'vue';
import Router from 'vue-router';
import main from '@/components/Main';
import Login from '@/components/Login';
import SignUp from '@/components/Sign-Up';


Vue.use(Router);

export default new Router({
  routes: [
    {
      path: '/',
      name: 'main',
      component: main,
    },
    {
      path: '/Login',
      name: 'Login',
      component: Login,
    },
    {
      path: '/Sign-Up',
      name: 'Sign-Up',
      component: SignUp,
    },
  ],
});
