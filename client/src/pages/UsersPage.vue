<template>
  <body>
    <form @submit.prevent="submitData">
          <input type="submit" value="submit">
    </form>
  </body>
</template>

<script>
  import axios from "axios";
  export default {
    data() {
          return {
              email: '', //location, values
              job: '',
              skills: [],
              hourly_rate: 0
          }
      },
    methods: {
      async submitData() {
        this.email = localStorage.getItem("email");
        this.skills = [1,2,3,4,5];
        this.job = 'Christmas Fair Photography';
        this.hourly_rate = 11;

        const formData = {
          email: this.email,
          skills: this.skills,
          job: this.job,
          hourly_rate: this.hourly_rate
        }

        await axios.post('api/algorithm/', formData)
            .then(response => {
              console.log(response);
            })
            .catch(errors => {
              console.log(errors);
            })
      }
    }

  }
</script>
