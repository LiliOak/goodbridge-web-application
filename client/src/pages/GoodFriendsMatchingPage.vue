<template>
  <body class="main">
  <div class="container_for_content">
    <h1> GOODFRIENDS</h1>
      <div v-if="friend_context_dict=='No matches.'">
        <p> No friends matching your current values. Come back another time!</p>
      </div>
      <div v-else-if="friend_context_dict" >
        <!--#TODO add friend picture -->
        <p> Name: {{friend_context_dict.name}} </p>
        <p> Values: {{friend_context_dict.values}} </p>
        <p> Location: {{friend_context_dict.location}} </p>
        <P> Timezone: {{friend_context_dict.timezone}} +- {{friend_context_dict.timezone_difference}}</P>
        <button type="button" @click="acceptMatch" class="button_for_buttoning">Yes</button>
        <button type="button" @click="rejectMatch" class="button_for_buttoning">No</button>
      </div>
  </div>
  </body>
</template>

<style scoped>
.container_for_content{
  border-style: solid;
  border-color: #dfa5ca;
  background-color: #F5EAE7;
}
.container_for_content h1{
  color: #dfa5ca;

}
</style>

<script>
import {GetFriendMatches, AcceptFriendMatch, RejectFriendMatch, fixLocation} from "@/lib";
export default {
  data() {
    return {
      friend_context_dict: '',
    }
  },
  methods: {
    async getData() {
      this.user_email = sessionStorage.getItem("email");
      GetFriendMatches(this.user_email).then(response => {
        this.friend_context_dict = response;
        if (this.friend_context_dict.location){
          this.friend_context_dict.location = fixLocation(this.friend_context_dict.location)
        }
      })
    },
    async acceptMatch() {
      AcceptFriendMatch(this.friend_context_dict.user_id, this.friend_context_dict.friend_id).then(window.location.reload())
    },
    async rejectMatch() {
      RejectFriendMatch(this.friend_context_dict.user_id, this.friend_context_dict.friend_id).then(window.location.reload())
    },
  },
  created(){
    this.getData();
  }
}
</script>

