import { createRouter, createWebHistory } from 'vue-router';
import { ClearData } from "@/lib";
import MainPage from '@/pages/MainPage';
import LoginPage from '@/pages/LoginPage';
import SignupPage from '@/pages/SignupPage';
import LoginWithEmailPage from '@/pages/LoginWithEmailPage';
import UserInfoPage from '@/pages/UserInfoPage';
import LandingPage from '@/pages/LandingPage';
import ContactUsPage from '@/pages/ContactUsPage';
import AboutUsPage from '@/pages/AboutUsPage';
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
  else {
    ClearData();
    next()
  }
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
      component: ContactUsPage,    },
    {
    path: '/About-Us',
    name: 'AboutUsPage',
    component: AboutUsPage,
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
