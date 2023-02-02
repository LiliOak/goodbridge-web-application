<template>
  <body class="main">
    <div class="container">
      <h1> GOODWORKS</h1>
      <div v-if="job_context_dict">
        #TODO add job picture
        <h3> {{job_context_dict.work_type}} </h3>
        <p> Description: {{job_context_dict.description}} </p>
        <p> Hourly rate: {{job_context_dict.hourly_rate}} </p>
        <p> Location: {{job_context_dict.location}} </p>
        <p> Outsourcer: {{job_context_dict.outsourcer}} </p>
        <p> Outsourcer values: {{job_context_dict.outsourcer_values}}</p>
        <button type="button" @click="acceptMatch">Yes</button>
        <button type="button" @click="rejectMatch">No</button>
      </div>
      <div v-else>
        <p> No jobs matching your current values. Come back another time!</p>
      </div>

    </div>
  </body>
</template>

<style scoped>
</style>

<script>
  import {GetWorkMatches, AcceptWorkMatch, RejectWorkMatch} from "@/lib";
  export default {
    data() {
      return {
        job_context_dict: ''
      }
    },
    methods: {
      async getData() {
        this.user_email = localStorage.getItem("email");
        GetWorkMatches(this.user_email).then(response => {
          this.job_context_dict = response;
          console.log(this.job_context_dict);
        })
      },
      async acceptMatch() {
        this.user_email = localStorage.getItem("email");
        AcceptWorkMatch(this.user_email).then(window.location.reload())
      },
      async rejectMatch() {
        this.user_email = localStorage.getItem("email");
        RejectWorkMatch(this.user_email).then(window.location.reload())
      },
    },
    created(){
      this.getData();
    }
  }
</script>

