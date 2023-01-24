import axios from "axios";
import store from '@/store/index.js';
import router from '@/router/index.js'

export function Login(props, routeTo) {
    axios.post("api/login/", props)
        .then(response => {
              const access = response.data.access
              const refresh = response.data.refresh

              store.commit('setAccess', access)
              store.commit('setRefresh', refresh)

              axios.defaults.headers.common['Authorization'] = "JWT " + access
              if (access) {
                  localStorage.setItem("isAuthenticated", JSON.parse('true'));
              }

              localStorage.setItem("access", access)
              localStorage.setItem("refresh", refresh)
              localStorage.setItem("email", props.email)

              router.push(routeTo)
            })
            .catch(error => {
              console.log(error)
            })
}

export async function GetUser(email) {
    const response = await axios.post("/api/retrieve_user/", {'email': email})
    return response.data
}

export async function Logout() {
      const states = ["access", "refresh", "email", "isAuthenticated"];
      states.forEach((state) => {
        localStorage.removeItem(state)
      })
      store.commit('resetState')
}