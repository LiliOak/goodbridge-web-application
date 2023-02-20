<template>
  <body class="main">
    <div class="container_for_content">
      <h1> GOODWORKS</h1>
        <div v-if="job_context_dict=='Freelancer matching query does not exist.'" >
          <p> You're not a freelancer!</p>
          <router-link to='/freelancer_form'>
            <button class="button_for_buttoning">
              Become one!
            </button>
          </router-link>
        </div>
        <div v-else-if="job_context_dict=='No matches.'" >
          <p> No GoodWorks matching your current values. Come back another time!</p>
        </div>
        <div v-else-if="job_context_dict" >
          <!--#TODO add job picture -->
          <h3 > {{ job_context_dict.jobs.join(', ') }} </h3>
          <p> Description: {{job_context_dict.description}} </p>
          <p> Hourly rate: {{job_context_dict.hourly_rate}} </p>
          <p> Location: {{job_context_dict.location}} </p>
          Outsourcer:
          <a href="">
            <!--this hyperlink uses outsourcer id but im not enitrely sure if that's
             what we want. either way, the 'looking at other people's pages'
              view doesn't exist yet #TODO-->
            <router-link :to="`/profile/${outsourcer_link}`">{{job_context_dict.outsourcer}} </router-link>
          </a>
          <p>Company: {{job_context_dict.company}}</p>
          <p> Outsourcer values: {{job_context_dict.outsourcer_values.join(', ')}}</p>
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
import {GetWorkMatches, AcceptWorkMatch, RejectWorkMatch, MaybeWorkMatch, fixLocation} from "@/lib";
export default {
  data() {
    return {
      job_context_dict: '',
      outsourcer_link: '',
    }
  },
  methods: {
    async getData() {
      this.user_email = sessionStorage.getItem("email");
      GetWorkMatches(this.user_email, 'freelancer').then(response => {
        this.job_context_dict = response;
        if (this.job_context_dict.outsourcer) {
          this.outsourcer_link = this.job_context_dict.outsourcer.replace(/ /g, "_").concat("_").concat(this.job_context_dict.outsourcer_id);
          this.job_context_dict.location = fixLocation(this.job_context_dict.location);
        }
      })
    },
    async acceptMatch() {
      await AcceptWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id).then(window.location.reload())
    },
    async rejectMatch() {
      await RejectWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id).then(window.location.reload())
    },
    async maybeMatch() {
      await MaybeWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id).then(window.location.reload())
    }
  },
  created(){
    this.getData();
  }
}
</script>

