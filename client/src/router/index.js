import { createRouter, createWebHistory } from 'vue-router';
import { ClearData } from "@/lib";
import MainPage from '@/pages/MainPage';
import LoginPage from '@/pages/LoginPage';
import SignupPage from '@/pages/SignupPage';
import LoginWithEmailPage from '@/pages/LoginWithEmailPage';
import UserInfoPage from '@/pages/UserInfoPage';
import LandingPage from '@/pages/LandingPage';
import GoodFriendsFormPage from '@/pages/GoodFriendsFormPage';
import FreelancerFormPage from '@/pages/FreelancerFormPage';
import ContactUsPage from '@/pages/ContactUsPage';
import AboutUsPage from '@/pages/AboutUsPage';
import MyProfilePage from '@/pages/MyProfilePage';
import GoodWorksMatchingPage from '@/pages/GoodWorksMatchingPage';
import GoodFriendsMatchingPage from '@/pages/GoodFriendsMatchingPage';
import EditProfilePage from '@/pages/EditProfilePage';
import OutsourcerFormPage from '@/pages/OutsourcerFormPage';
import NewsletterPage from '@/pages/NewsletterPage';
import FreelancerMatchesPage from '@/pages/FreelancerMatchesPage';
import OutsourcerMatchesPage from '@/pages/OutsourcerMatchesPage';
import GoodFriendsMatchesPage from '@/pages/GoodFriendsMatchesPage';
import {CheckUserInformation} from "@/lib";

function checkAuthentication(to, from, next) {
  const isAuthenticated = sessionStorage.getItem("isAuthenticated")
  if (isAuthenticated) {
    next()
  }
  else { next('/')}
}

async function beforeEnterHome(to, from, next) {
  const isAuthenticated = sessionStorage.getItem("isAuthenticated")
  if (isAuthenticated === 'true') {
    let email = sessionStorage.getItem("email")
    if (await CheckUserInformation(email)) {
          next('/landing')
    }
    else {
      alert("You need to fill in your information first!")
      next(false)
    }
  }
  else {
    ClearData();
    next()
  }
}

async function beforeEnterMenuPage(to, from, next) {
  let email = sessionStorage.getItem("email")
  if (!email || await CheckUserInformation(email)) {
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
    },
    {
      path: '/landing',
      name: 'LandingPage',
      component: LandingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/goodfriends-form',
      name: 'GoodFriendsFormPage',
      component: GoodFriendsFormPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/freelancer-form',
      name: 'FreelancerFormPage',
      component: FreelancerFormPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/contact-us',
      name: 'ContactUsPage',
      component: ContactUsPage,
      beforeEnter: beforeEnterMenuPage,
    },
    {
      path: '/newsletter',
      name: 'NewsletterPage',
      component: NewsletterPage,
      beforeEnter: beforeEnterMenuPage,
    },
    {
      path: '/about-us',
      name: 'AboutUsPage',
      component: AboutUsPage,
      beforeEnter: beforeEnterMenuPage,
    },
    {
      path: '/my-profile',
      name: 'MyProfilePage',
      component: MyProfilePage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/edit-profile',
      name: 'EditProfilePage',
      component: EditProfilePage,
      beforeEnter: checkAuthentication,

    },
    {
      path: '/matching-goodworks',
      name: 'MatchingGoodWorks',
      component: GoodWorksMatchingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/matching-goodfriends',
      name: 'MatchingGoodFriends',
      component: GoodFriendsMatchingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/outsourcer-form',
      name: 'OutsourcerFormPage',
      component: OutsourcerFormPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/freelancer_matches',
      name: 'FreelancerMatchesPage',
      component: FreelancerMatchesPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/outsourcer_matches',
      name: 'OutsourcerMatchesPage',
      component: OutsourcerMatchesPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/goodfriends_matches',
      name: 'GoodFriendsMatchesPage',
      component: GoodFriendsMatchesPage,
      beforeEnter: checkAuthentication,
    },
  ],
});
