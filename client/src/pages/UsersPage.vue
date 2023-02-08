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
          title: 'On the hunt for a UI designer',
          description: 'It is the perfect opportunity to work for us',
          location: 'North America',
          jobs: ['Animation', 'Education'],
          skills: [10,11,12],
          company: 'Morgan Stanley',
          values: [13],
          hourly_rate: 1,
        }

        await axios.post('api/algorithm/?type=outsourcer', formData)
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
