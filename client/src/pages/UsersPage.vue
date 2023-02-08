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
          }
      },
    methods: {
      async submitData() {
        this.email = localStorage.getItem("email");

        const formData = {
          email: this.email,
          // hourly_rate: 12.50,
          // skills: [1,2,3],
          // job: 'Photography'
          title: 'On the hunt for a UI designer',
          description: 'It is the perfect opportunity to work for us',
          location: 'North America',
          jobs: ['Animation', 'Education'],
          skills: [10,11,12],
          company: 'Morgan Stanley',
          values: [13],
          hourly_rate: 1,
        }

        await axios.post('api/algorithm/?type=freelancer', formData)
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
