import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import axios from "axios"
import store from './store'
import Swal from "sweetalert2"

/* import the fontawesome core */
import { library } from '@fortawesome/fontawesome-svg-core'

/* import font awesome icon component */
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'

/* import specific icons */
import {
    faHouse,
    faHandshake,
    faCircleInfo,
    faQuestion,
    faEnvelope,
    faArrowLeft,
    faSignOut,
    faUser,
    faXmark,
    faCheck,
    faBriefcase
} from '@fortawesome/free-solid-svg-icons'

/* add icons to the library */
library.add(faHouse, faHandshake, faCircleInfo, faQuestion, faEnvelope, faArrowLeft, faSignOut, faUser, faCheck, faXmark, faBriefcase)

axios.defaults.baseURL = process.env.VUE_APP_BASE_URL
createApp(App).use(store).use(router, axios, Swal)
    .component('font-awesome-icon', FontAwesomeIcon)
    .mount('#app')
