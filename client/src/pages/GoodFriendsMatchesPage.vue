<template>
    <div class="container">
        <h1>Your Friends</h1>

        <div v-if="friends === 'no matches'">
          <h4> You have no friends :(</h4>
          <router-link to="/matching-goodfriends">
            <button class="button_for_buttoning">Find Friends</button>
          </router-link>
        </div>

        <div v-else class="jobs" v-for="(friend, name) in friends" :key="name">
          <div class="box">
            <br>
            <img class="profile_picture" id="profile_picture" v-bind:src="friend.profile_picture">
            <br><br>

            <p>Name: {{ friend.firstname }} {{ friend.surname }}</p>
            <p>Contact Email: <a href="" @click="sendMail(friend.email, 'GoodFriends')">{{ friend.email }}</a></p>
            <p>Location: {{ friend.location }}</p>
            <p>Timezone: {{ friend.timezone }}</p>
            <p>Work of Interest: {{ friend.work_of_interest }}</p>
            <p>Values: {{ friend.values }}</p>

            <br><br>
            <div>
              <button type="button" class="button_for_buttoning" @click="unfriend(friend.email, this.user_email)">Unmatch</button>
            </div>
          </div>

        </div>
      </div>
      <div v-if="friends !== 'no matches'">
        <button type="button" class="button_for_buttoning" @click="this.$router.push('/matching-goodfriends')">Find More Friends</button>
      </div>

    <div class="pushdown"></div>
</template>

<style scoped>

  .profile_picture{
    height: 150px;
    width: 150px;
  }
  .pushdown{
    height:200px;
  }

</style>

<script>
import {GetFriends, SendMail, fixLocation, GetUserPicture, Unfriend } from "@/lib";
export default {
  data() {
    return {
      user_email: '',
      friends: {},

    }
  },
  methods: {

    async getMatches(){
      await GetFriends(this.user_email).then(response => {
        this.friends = response
        if (this.friends !== 'no matches'){
          for (const key in this.friends){
            this.friends[key].location = fixLocation(this.friends[key].location);
            this.friends[key].values = this.friends[key].values.join(', ');
            this.displayImage(key, this.friends[key].email)
          }
        }
      });
    },
    async sendMail(to, subject) {
      SendMail(to, subject);
    },
    async displayImage(key, email) {
      GetUserPicture(email).then(response => {
            this.friends[key].profile_picture = response;
            document.getElementById("profile_picture").src = response;
          }
      )
    },
    async unfriend(email1, email2){
      Unfriend(email1, email2).then(window.location.reload());
    }
  },
  created(){
    this.user_email = sessionStorage.getItem("email");
    this.getMatches();
  }
}
</script>

