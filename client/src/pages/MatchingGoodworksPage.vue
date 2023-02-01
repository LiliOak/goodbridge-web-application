<template>
  <body class="main">
    <div class="container">
      <h1> GOODWORKS</h1>
      #TODO add job picture
      <h3> {{job_context_dict.work_type}} </h3>
      <p> Description: {{job_context_dict.description}} </p>
      <p> Hourly rate: {{job_context_dict.hourly_rate}} </p>
      <p> Location: {{job_context_dict.location}} </p>
      <p> Outsourcer: {{job_context_dict.outsourcer}} </p>
      <p> Outsourcer values: {{job_context_dict.outsourcer_values}}</p>
      <button>Yes</button>
      <button>No</button>
    </div>
  </body>
</template>

<style scoped>
</style>

<script>
  import {GetWorkMatches} from "@/lib";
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
    },
    created(){
      this.getData();
    }
  }
</script>

