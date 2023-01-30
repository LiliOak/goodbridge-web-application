import { createRouter, createWebHistory } from 'vue-router';
import MainPage from '@/pages/MainPage';
import LoginPage from '@/pages/LoginPage';
import SignupPage from '@/pages/SignupPage';
import LoginWithEmailPage from '@/pages/LoginWithEmailPage';
import UserInfoPage from '@/pages/UserInfoPage';
import LandingPage from '@/pages/LandingPage';
import ContactUsPage from '@/pages/ContactUsPage';
import MyProfilePage from '@/pages/MyProfilePage';
import {CheckUserInformation} from "@/lib";

function checkAuthentication(to, from, next) {
  const isAuthenticated = localStorage.getItem("isAuthenticated")
  if (isAuthenticated) {
    next()
  }
  else { next('/')}
}

async function beforeEnterHome(to, from, next) {
  const isAuthenticated = localStorage.getItem("isAuthenticated")
  if (isAuthenticated) {
    let email = localStorage.getItem("email")
    if (await CheckUserInformation(email)) {
          next('/landing_page')
    }
    else {
      alert("You need to fill in your information first!")
      next(false)
    }
  }
  else { next() }
}

async function beforeEnterMenuPage(to, from, next) {
  let email = localStorage.getItem("email")
  if (await CheckUserInformation(email)) {
    next()
  }
  else {
    alert("You need to fill in your information first!")
    next(false)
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
      beforeEnter: beforeEnterMenuPage,
    },
    {
      path: '/my_profile',
      name: 'MyProfilePage',
      component: MyProfilePage,
      beforeEnter: checkAuthentication,
    }
  ],
});
