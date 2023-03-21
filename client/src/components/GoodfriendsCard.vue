<template>
  <body class="main">
    <div class="container_for_content">
        <div v-if="friend_context_dict.toString() === 'No matches.'">
          <p> No friends matching your current values. Come back another time!</p>
          <button class="button_for_buttoning" @click="this.$router.push('/')">Home</button>
        </div>
        <div v-else-if="friend_context_dict" >
          <img class="profile_picture_mini" v-bind:src="friend_context_dict.picture">
          <p> Name: {{ friend_context_dict.name }} </p>
          <p> Values: {{ friend_context_dict.values }} </p>
          <p> Location: {{ friend_context_dict.location }} </p>
          <p> Interested in: {{ friend_context_dict.work_type }}</p>
          <p> Timezone: {{ friend_context_dict.timezone }}</p>
          <button type="button" title="Accept" id="accept_button" @click="acceptMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-check" /></button>
          <button type="button" title="Maybe" id="maybe_button" @click="maybeMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-question" /></button>
          <button type="button" title="Reject" id="reject_button" @click="rejectMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-xmark" /></button>
        </div>
    </div>
  </body>
</template>

<style scoped>

.container_for_content{
  border-style: solid;
  border-color: #C5B7F4;
  background-color: #F5EAE7;
  margin-bottom: 5rem;
}
.container_for_content h1{
color: #C5B7F4;
}
#accept_button{
  background-color: #50C878;
}
#reject_button{
  background-color: #e50000;
}
</style>
<script>
import {
  AcceptFriendMatch,
  MaybeFriendMatch,
  RejectFriendMatch,
} from "@/lib";

export default {
  props: {
    friend_context_dict: Object,
  },
  methods: {
    async acceptMatch() {
      await AcceptFriendMatch(this.friend_context_dict.user_id, this.friend_context_dict.friend_id).then(this.$router.push('/goodfriends_matches'))
    },
    async rejectMatch() {
      await RejectFriendMatch(this.friend_context_dict.user_id, this.friend_context_dict.friend_id).then(this.$router.push('/goodfriends_matches'))
    },
    async maybeMatch() {
      await MaybeFriendMatch(this.friend_context_dict.user_id, this.friend_context_dict.friend_id).then(this.$router.push('/goodfriends_matches'))
    },
  },
}


</script>