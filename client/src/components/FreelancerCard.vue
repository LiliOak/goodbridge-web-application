<template>
  <body class="main">
  <div class="container_for_content">
        <h1 v-if="freelancer_context_dict.freelancer">Freelancers</h1>
        <div v-if="freelancer_context_dict === 'Outsourcer matching query does not exist.'" >
          <p> You're not signed up as an outsourcer!</p>
          <button class="button_for_buttoning" @click="$router.push('/outsourcer-form')">
            Sign up now!
          </button>
        </div>
        <div v-else-if="freelancer_context_dict === ''" >
            <p> No freelancers matching your current values at the moment. Come back another time!</p>
        </div>
        <div v-else-if="freelancer_context_dict" >

        <img class="profile_picture_mini" v-bind:src="freelancer_context_dict.freelancer_picture">
        <p>Freelancer: {{ freelancer_context_dict.freelancer }}</p>
        <p>Contact Email: <a href="" @click="sendMail(freelancer_context_dict.freelancer_email, freelancer_context_dict.job)">{{ freelancer_context_dict.freelancer_email }}</a></p>
        <p>Timezone: {{freelancer_context_dict.timezone}}</p>
        <p>Location: {{freelancer_context_dict.location}}</p>
        <p>Type of work: {{freelancer_context_dict.job}}</p>
        <p> Freelancer values: {{freelancer_context_dict.values.join(', ')}}</p>
        <button type="button" title="Accept" id="accept_button" @click="acceptMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-check" /></button>
        <button type="button" title="Maybe" id="maybe_button" @click="maybeMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-question" /></button>
        <button type="button" title="Reject" id="reject_button" @click="rejectMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-xmark" /></button>
    </div>
      <button class="button_for_buttoning" v-if="freelancer_context_dict !== 'Outsourcer matching query does not exist.'" @click="$router.push('/outsourcer_matches')">
        My Freelancer Matches
      </button>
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
import {AcceptWorkMatch, MaybeWorkMatch, RejectWorkMatch, SendMail} from "@/lib";

export default {
    props: {
      freelancer_context_dict: Array,
      freelancer_link: String,
    },
    methods: {
      async acceptMatch() {
        await AcceptWorkMatch(this.freelancer_context_dict.user_id, this.freelancer_context_dict.job_id, 'outsourcer').then(this.$router.push('/freelancer_matches'))
      },
      async rejectMatch() {
        await RejectWorkMatch(this.freelancer_context_dict.user_id, this.freelancer_context_dict.job_id, 'outsourcer').then(this.$router.push('/freelancer_matches'))
      },
      async maybeMatch() {
        await MaybeWorkMatch(this.freelancer_context_dict.user_id, this.freelancer_context_dict.job_id, 'outsourcer').then(this.$router.push('/freelancer_matches'))
      },
      async sendMail(to, subject){
        SendMail(to, subject);
      }
    }
  }
</script>