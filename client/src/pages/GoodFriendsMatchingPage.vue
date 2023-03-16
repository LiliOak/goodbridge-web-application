<template>
  <body class="main">
    <h1>GOODFRIENDS</h1>
    <GoodfriendsCard :friend_context_dict="this.friend_context_dict" />
    <router-link to="/goodfriends_matches">
      <button class="button_for_buttoning">Your Friends</button>
    </router-link>
  </body>
</template>

<script>
import {GetFriendMatches, fixLocation} from "@/lib";
import GoodfriendsCard from "@/components/GoodfriendsCard";
export default {
  components: {GoodfriendsCard},
  data() {
    return {
      friend_context_dict: '',
    }
  },
  methods: {
    async getData() {
      this.user_email = sessionStorage.getItem("email");
      await GetFriendMatches(this.user_email).then(response => {
        this.friend_context_dict = response;
        if (this.friend_context_dict.location){
          this.friend_context_dict.location = fixLocation(this.friend_context_dict.location)
        }
      })
    },
  },
  created(){
    this.getData();
  }
}
</script>

