import { createRouter, createWebHistory } from 'vue-router';
import MainPage from '@/pages/MainPage';
import LoginPage from '@/pages/LoginPage';
import SignupPage from '@/pages/SignupPage';
import LoginWithEmailPage from '@/pages/LoginWithEmailPage';
import UserInfoPage from '@/pages/UserInfoPage';
import LandingPage from '@/pages/LandingPage';
import ContactUsPage from '@/pages/ContactUsPage';
import MyProfilePage from '@/pages/MyProfilePage';
import EditProfilePage from '@/pages/EditProfilePage';

function checkAuthentication(to, from, next) {
  const isAuthenticated = localStorage.getItem("isAuthenticated")
  if (isAuthenticated) {
    next()
  }
  else { next('/')}
}

function beforeEnterHome(to, from, next) {
  const isAuthenticated = localStorage.getItem("isAuthenticated")
  if (isAuthenticated) {
    next('/landing_page')
  }
  else { next() }
}

export default createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'MainPage',
      component: MainPage,
      beforeEnter: beforeEnterHome,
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
      path: '/login/email',
      name: 'LoginWithEmailPage',
      component: LoginWithEmailPage,
    },
    {
      path: '/info',
      name: 'UserInfoPage',
      component: UserInfoPage,
      beforeEnter: checkAuthentication
    },
    {
      path: '/landing_page',
      name: 'LandingPage',
      component: LandingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/contact_us',
      name: 'ContactUsPage',
      component: ContactUsPage,
    },
    {
      path: '/my_profile',
      name: 'MyProfilePage',
      component: MyProfilePage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/edit_profile',
      name: 'EditProfilePage',
      component: EditProfilePage,
      beforeEnter: checkAuthentication,
    }
  ],
});
