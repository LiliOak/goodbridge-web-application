<template>
  <body class="main">
  <div class="container_for_content">
        <h1 v-if="freelancer_context_dict.freelancer">Freelancers</h1>
        <div v-if="freelancer_context_dict === 'Outsourcer matching query does not exist.'" >
          <p> You're not an outsourcer!</p>
          <router-link to='/outsourcer_form'>
            <button class="button_for_buttoning">
              Become one!
            </button>
          </router-link>
        </div>
        <div v-else-if="freelancer_context_dict === ''" >
            <p> No freelancers matching your current values at the moment. Come back another time!</p>
        </div>
        <div v-else-if="freelancer_context_dict" >
        <!--#TODO add job picture -->
        Freelancer:
        <a href="">
          <!--this hyperlink uses outsourcer id but im not enitrely sure if that's
           what we want. either way, the 'looking at other people's pages'
            view doesn't exist yet #TODO-->
          <router-link :to="`/profile/${freelancer_link}`">{{freelancer_context_dict.freelancer}} </router-link>
        </a>
        <p>Timezone: {{freelancer_context_dict.timezone}}</p>
        <p>Location: {{freelancer_context_dict.location}}</p>
        <p>Type of work: {{freelancer_context_dict.jobs.join(', ')}}</p>
        <p> Freelancer values: {{freelancer_context_dict.values.join(', ')}}</p>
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
import {AcceptWorkMatch, MaybeWorkMatch, RejectWorkMatch} from "@/lib";

export default {
    props: {
      freelancer_context_dict: Array,
      freelancer_link: String,
    },
    methods: {
      async acceptMatch() {
        await AcceptWorkMatch(this.freelancer_context_dict.user_id, this.freelancer_context_dict.job_id, 'outsourcer').then(window.location.reload())
      },
      async rejectMatch() {
        await RejectWorkMatch(this.freelancer_context_dict.user_id, this.freelancer_context_dict.job_id, 'outsourcer').then(window.location.reload())
      },
      async maybeMatch() {
        await MaybeWorkMatch(this.freelancer_context_dict.user_id, this.freelancer_context_dict.job_id, 'outsourcer').then(window.location.reload())
      }
    }
  }
</script>