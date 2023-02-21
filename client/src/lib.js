import axios from "axios";
import store from '@/store/index.js';
import router from '@/router/index.js'

export async function Login(props, routeTo, isFilledUserInfo, setAuthentication = false) {
    let errors = null;
    await axios.post("api/login/", props)
        .then(response => {
              const access = response.data.access
              const refresh = response.data.refresh

              store.commit('setAccess', access)
              store.commit('setRefresh', refresh)

              axios.defaults.headers.common['Authorization'] = "JWT " + access
              if (access && setAuthentication) {
                  localStorage.setItem("isAuthenticated", JSON.parse('true'));
              }

              localStorage.setItem("access", access)
              localStorage.setItem("refresh", refresh)
              localStorage.setItem("email", props.email)

              if (!isFilledUserInfo) {
                  router.push('/info')
              }
              else {
                  router.push(routeTo)
              }
            })
            .catch(error => {
              errors = error.response.data.detail;
            })
    return errors;
}

export async function GetUser(email) {
    const response = await axios.post("/api/retrieve_user/", {'email': email})
    return response.data
}

export async function GetUserPicture(email) {
    const response = await axios.post("/api/retrieve_user_picture/", {'email': email})
    return response.data

    //const data = response.json();
    //const pictureUrl = data.picture_url;

    // display the picture in your template
    //const imgElement = document.createElement('img');
    //imgElement.setAttribute('src', pictureUrl);
    //document.getElementById('picture-container').appendChild(imgElement);
}


export async function GetWorkMatches(email) {
    const response = await axios.post("/api/goodworks/retrieve_works/", {'email': email})
    return response.data
}

export async function AcceptWorkMatch(user_id, job_id) {
    const response = await axios.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': job_id, 'status':1})
    return response.data
}

export async function RejectWorkMatch(user_id, job_id) {
    const response = await axios.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': job_id,  'status':0})
    return response.data
}
export async function GetFriendMatches(email) {
    const response = await axios.post("/api/goodfriends/retrieve_friends/", {'email': email})
    return response.data
}

export async function AcceptFriendMatch(friend_id, user_id) {
    const response = await axios.post("/api/goodfriends/change_friend_status/", {'user_id': user_id, 'friend_id': friend_id, 'user_status':1})
    return response.data
}

export async function RejectFriendMatch(friend_id, user_id) {
    const response = await axios.post("/api/goodfriends/change_friend_status/", {'user_id': user_id, 'friend_id': friend_id, 'user_status':0})
    return response.data
}

export async function Logout() {
    await ClearData();
}

export async function ClearData() {
    const states = ["access", "refresh", "email", "isAuthenticated"];
    states.forEach((state) => {
        localStorage.removeItem(state)
    })
    store.commit('resetState')
}

export async function CheckUserInformation(email) {
    var result = true
    await axios.post("/api/check_info/", {'email': email})
        .then(response => {
            if (!response.data.isUserInfoFilled) {
                result = false;
            }
        })
        .catch(() => {
            // do nothing as routeToUserInfo is already true
        })
    return result
}

export function fixLocation(location){

    let location_words = location.split("_");
    let location_words_fixed = [];   
          
    location_words.forEach(location => {
        location = location.toLowerCase();
        location = location.charAt(0).toUpperCase() + location.slice(1);
        location_words_fixed.push(location);
    });

    return location_words_fixed.join(" ");
}