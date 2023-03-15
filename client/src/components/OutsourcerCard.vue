<template>
  <body class="main">
  <div class="container_for_content">
    <h1 v-if="job_context_dict.outsourcer">Outsourcers</h1>
    <div v-if="job_context_dict === 'Freelancer matching query does not exist.'" >
        <p> You're not a freelancer!</p>
        <router-link to='/freelancer-form'>
          <button class="button_for_buttoning">
            Become one!
          </button>
        </router-link>
      </div>
      <div v-else-if="job_context_dict === ''" >
          <p> No outsourcers matching your current values at the moment. Come back another time!</p>
      </div>
      <div v-else-if="job_context_dict" >
      <h3 > {{ job_context_dict.title }} </h3>
      <p>Work Type: {{ job_context_dict.job }}</p>
      <p> Description: {{job_context_dict.description}} </p>
      <p> Hourly rate: {{job_context_dict.hourly_rate}} </p>
      <p> Location: {{job_context_dict.location}} </p>
      <p> Outsourcer: {{job_context_dict.outsourcer}} </p>
      <p> Contact email:<a href="" @click="sendMail(job_context_dict.outsourcer_email, job_context_dict.title)"> {{ job_context_dict.outsourcer_email }} </a></p>
      <p>Company: {{job_context_dict.company}}</p>
      <p> Outsourcer values: {{job_context_dict.outsourcer_values.join(', ')}}</p>
      <button type="button" title="Accept" id="accept_button" @click="acceptMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-check" /></button>
      <button type="button" title="Maybe" id="maybe_button" @click="maybeMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-question" /></button>
      <button type="button" title="Reject" id="reject_button" @click="rejectMatch" class="button_for_buttoning"><font-awesome-icon icon="fa-solid fa-xmark" /></button>
    </div>
    <router-link v-if="job_context_dict !== 'Freelancer matching query does not exist.'" to="/freelancer_matches">
      <button class="button_for_buttoning">View Freelancer Matches</button>
    </router-link>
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
      job_context_dict: Array,
      outsourcer_link: String,
    },
    methods: {
      async acceptMatch() {
        await AcceptWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id, 'freelancer').then(this.$router.push('/outsourcer_matches'))
      },
      async rejectMatch() {
        await RejectWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id, 'freelancer').then(this.$router.push('/outsourcer_matches'))
      },
      async maybeMatch() {
        await MaybeWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id, 'freelancer').then(this.$router.push('/outsourcer_matches'))
      },
      async sendMail(to, subject){
        SendMail(to, subject);
      }
    }
  }
</script>