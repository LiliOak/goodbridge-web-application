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
  else {
    ClearData();
    next()
  }
}

async function beforeEnterMenuPage(to, from, next) {
  let email = localStorage.getItem("email")
  if (!email) {
    next()
  }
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
    },
    {
      path: '/landing_page',
      name: 'LandingPage',
      component: LandingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/goodfriends_form',
      name: 'GoodFriendsFormPage',
      component: GoodFriendsFormPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/freelancer_form',
      name: 'FreelancerFormPage',
      component: FreelancerFormPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/contact_us',
      name: 'ContactUsPage',
      component: ContactUsPage,
      beforeEnter: beforeEnterMenuPage,
    },
    {
      path: '/Newsletter',
      name: 'NewsletterPage',
      component: NewsletterPage,
      beforeEnter: beforeEnterMenuPage,
    },
    {
      path: '/About-Us',
      name: 'AboutUsPage',
      component: AboutUsPage,
      beforeEnter: beforeEnterMenuPage,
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

    },
    {
      path: '/matching_goodworks',
      name: 'MatchingGoodWorks',
      component: GoodWorksMatchingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/matching_goodfriends',
      name: 'MatchingGoodFriends',
      component: GoodFriendsMatchingPage,
      beforeEnter: checkAuthentication,
    },
    {
      path: '/outsourcer_form',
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
  ],
});
