import axios from "axios";
import store from '@/store/index.js';
import router from '@/router/index.js';
import Swal from 'sweetalert2';



export async function Login(props, routeTo, isFilledUserInfo) {
    let errors = null;
    await axios.post("api/login/", props)
        .then(response => {
              const access = response.data.access
              const refresh = response.data.refresh

              store.commit('setAccess', access)
              store.commit('setRefresh', refresh)

              axios.defaults.headers.common['Authorization'] = "JWT " + access
              if (access && isFilledUserInfo) {
                  sessionStorage.setItem("isAuthenticated", JSON.parse('true'));
              }

              sessionStorage.setItem("access", access)
              sessionStorage.setItem("refresh", refresh)
              sessionStorage.setItem("email", props.email)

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
    let user = response.data
    user.location = fixLocation(user.location);
    let regex_pattern = /\[|\]|'/g;
    user.values = user.values.replaceAll(regex_pattern, '');
    return response.data
}

export async function GetUserPicture(email) {
    const response = await axios.get("/api/retrieve_user_picture/", {params: {'email': email}});
    return response.request.responseURL

}

// ------------- GOODWORKS -------------

export async function GetWorkMatches(email, role) {
    const response = await axios.post(`/api/goodworks/retrieve_works/?role=${role}`, {'email': email})
    return response.data
}

export async function AcceptWorkMatch(user_id, job_id, action_taker) {
    const response = await axios.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': job_id, 'status':'yes', 'action_taker': action_taker})
    return response.data
}

export async function RejectWorkMatch(user_id, job_id, action_taker) {
    const response = await axios.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': job_id,  'status':'no', 'action_taker': action_taker})
    return response.data
}

export async function MaybeWorkMatch(user_id, job_id, action_taker) {
    const response = await axios.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': job_id,  'status':'maybe', 'action_taker': action_taker})
    return response.data
}

// ------------- GOODFRIENDS -------------

export async function GetFriendMatches(email) {
    const response = await axios.post("/api/goodfriends/retrieve_friends/", {'email': email})
    return response.data
}

export async function AcceptFriendMatch(friend_id, user_id) {
    const response = await axios.post("/api/goodfriends/change_friend_status/", {'user_id': user_id, 'friend_id': friend_id, 'user_status':'yes'})
    return response.data
}

export async function RejectFriendMatch(friend_id, user_id) {
    const response = await axios.post("/api/goodfriends/change_friend_status/", {'user_id': user_id, 'friend_id': friend_id, 'user_status':'no'})
    return response.data
}

export async function MaybeFriendMatch(friend_id, user_id) {
    const response = await axios.post("/api/goodfriends/change_friend_status/", {'user_id': user_id, 'friend_id': friend_id, 'user_status':'maybe'})
    return response.data
}

export async function Logout() {
    await ClearData();
}

export async function ClearData() {
    const states = ["access", "refresh", "email", "isAuthenticated"];
    states.forEach((state) => {
        sessionStorage.removeItem(state)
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

export async function GetFreelancerAndOutsourcerIfExists(email) {
    let response = await axios.post("/api/get_freelancer_and_outsourcer_if_exists", {'email': email})
    if (response.data.isOutsourcer === 1) {
        for (const key in response.data.job_posts) {
            response.data.job_posts[key].location = fixLocation(response.data.job_posts[key].location);
            if (response.data.job_posts[key].time_diff_tolerance === '00:00:00') {
                response.data.job_posts[key].time_diff_tolerance = "My Timezone only";
            } else if (response.data.job_posts[key].time_diff_tolerance === 'None') {
                response.data.job_posts[key].time_diff_tolerance = "Any";
            } else {
                response.data.job_posts[key].time_diff_tolerance = response.data.job_posts[key].time_diff_tolerance.slice(0, -3);
            }
        }
    }
    
    if (response.data.isFreelancer === 0) {
        return response.data;
    }

    if (response.data.freelancer.time_diff_tolerance === null) {
        response.data.freelancer.time_diff_tolerance = "Any";
    } else if (response.data.freelancer.time_diff_tolerance === "00:00:00") {
        response.data.freelancer.time_diff_tolerance = "My Timezone only";
    } else {
        response.data.freelancer.time_diff_tolerance = response.data.freelancer.time_diff_tolerance.slice(0, -3);
    }
    response.data.freelancer.work_types = response.data.freelancer.work_types.split('~');
    response.data.freelancer.skills = response.data.freelancer.skills.split('~');
    return response.data;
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

export async function GetAcceptedMatches(email, type){
    let response = await axios.post('/api/get_accepted_matches', {'email': email, 'type': type})
    return response.data;
}

export async function SendMail(to, subject) {
    window.location.href = "mailto:" + to + "?subject=" + subject;
}

export async function Unmatch(freelancer_email, outsourcer_email, job_title){
    await axios.post('/api/unmatch', {'freelancer_email': freelancer_email, 'outsourcer_email': outsourcer_email, 'job_title': job_title})
}

export async function EmptyFieldsAlert(){
    await Swal.fire({
        title: 'You will need to fill all fields in order to continue!',
        showCancelButton: false,
        confirmButtonColor: '#2EAD84',
        confirmButtonText: 'Go back!'
      })
}

export async function InvalidValuesAlert(){
    await Swal.fire({
        title: 'You must pick between 2 and 6 values',
        showCancelButton: false,
        confirmButtonColor: '#2EAD84',
        confirmButtonText: 'Go back!'
      })
}

export async function GetFriends(email){
    let response = await axios.post('/api/get_friends', {'email': email});
    return response.data;
}

export async function Unfriend(email1, email2){
    await axios.post('/api/unfriend', {'email1': email1, 'email2': email2})
}