<template>
  <body class="main">
    <h1>Outsourcer confirmed matches</h1>
    <div v-if="response_dict == 'no matches'">
      <h4>You have no matches at the moment</h4>
    </div>
    <div v-else class="box" v-for="(value, job_post_title) in response_dict" :key="job_post_title" >
      <h3> Candidates for {{ job_post_title }}: </h3>
      <div class="candidates" v-for="candidate in value" :key="candidate">

        <img class="profile_picture" id="candidate_picture" v-bind:src="candidate.freelancer_picture">
        <br/><br/>

        <p>Name: {{ candidate.firstname }} {{ candidate.surname }}</p>
        <p>Location: {{ candidate.location }}</p>
        <p>Timezone: {{ candidate.timezone }}</p>
        <p>Time Difference: {{ candidate.time_diff_tolerance }}</p>
        <p>Email: <a href="" @click="sendMail(candidate.email, job_post_title)"> {{ candidate.email }}</a></p>
        <p>Hourly Rate: {{ candidate.hourly_rate }}</p>
        <p>Work Types: {{ candidate.work_types }}</p>
        <p>Values: {{ candidate.values }}</p>
        <br>

        <div>
          <button type="button" class="button_for_buttoning" @click="unmatch(candidate.email, this.user_email, job_post_title)">Unmatch</button>
        </div>
        
      </div>
      
      <br>
    </div>

    <button type="button" class="button_for_buttoning" @click="this.$router.push('/matching-goodworks')">Go Back To Matching</button>
    <div class="pushdown"></div>
  </body>
</template>

<style scoped>
  .candidates{
    display: table;
    align-items:center;
    text-align: center;
    font-size: 20px;
    border-radius: 20px;
    margin-top: 3%;
    margin-left: auto;
    margin-right: auto;
    width: 80%;
    border: 2px solid gray;
    background-color: #BAE4F3;
  }

  .pushdown{
    height:200px;
  }

  .profile_picture{
    height: 100px;
    width: 100px;
  }

  /* Centering text horizontally */
  td {
    text-align: center;
  }

  /* Centering text vertically */
  td {
    vertical-align: middle;
  }
</style>

<script>
import {GetAcceptedMatches, fixLocation, GetUserPicture, SendMail, Unmatch} from "@/lib";
export default {
  data() {
    return {
      user_email: '',
      response_dict: {},
    }
  },
  methods: {
    async getMatches(){
      await GetAcceptedMatches(this.user_email, 'outsourcer').then(response => {
        this.response_dict = response;
        if (this.response_dict !== 'no matches') {
          for (const key in response) {
            for (const candidate in response[key]){
              response[key][candidate].location = fixLocation(response[key][candidate].location)
              response[key][candidate].time_diff_tolerance = response[key][candidate].time_diff_tolerance.slice(0, -3);
              response[key][candidate].work_types = response[key][candidate].work_types.join(", ");
              response[key][candidate].values = response[key][candidate].values.join(", ");
              this.displayImage(key, candidate, response[key][candidate].email);
            }
          }
        }
        
      });
    },
    async displayImage(key, candidate, email) {
      GetUserPicture(email).then(response => {
            this.response_dict[key][candidate].freelancer_picture = response;
            document.getElementById("candidate_picture").src = response;
          }
      )
    },
    async sendMail(to, subject){
      SendMail(to, subject);
    },
    unmatch(freelancer_email, outsourcer_email, job_title){
      Unmatch(freelancer_email, outsourcer_email, job_title).then(window.location.reload());
    },
  },
  created(){
    this.user_email = sessionStorage.getItem('email');
    this.getMatches();
  }
}
</script>

