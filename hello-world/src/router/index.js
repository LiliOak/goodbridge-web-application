import { createRouter, createWebHistory } from 'vue-router';
import MainPage from '@/pages/MainPage';
import LoginPage from '@/pages/LoginPage';
import SignupPage from '@/pages/SignupPage';
import UsersPage from '@/pages/UsersPage';
import LoginWithEmailPage from '@/pages/LoginWithEmailPage';
import UserInfoPage from '@/pages/UserInfoPage';
import LandingPage from '@/pages/LandingPage';
import MatchingGoodworksPage from '@/pages/MatchingGoodworksPage';

export default createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'MainPage',
      component: MainPage,
    },
    {
      path: '/login',
      name: 'LoginPage',
      component: LoginPage,
    },
    {
      path: '/signup',
      name: 'SignupPage',
      component: SignupPage,
    },
    {
      path: '/users',
      name: 'UsersPage',
      component: UsersPage
    },
    {
      path: '/login/email',
      name: 'LoginWithEmailPage',
      component: LoginWithEmailPage
    },
    {
      path: '/info',
      name: 'UserInfoPage',
      component: UserInfoPage
    },
    {
      path: '/landing_page',
      name: 'LandingPage',
      component: LandingPage
    },
    {
      path: '/matching_goodworks',
      name: 'MatchingGoodworks',
      component: MatchingGoodworksPage
    }
  ],
});
