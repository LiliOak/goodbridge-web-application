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
        this.email = sessionStorage.getItem("email");

        const formData = {
          email: this.email,
          // hourly_rate: 1.00,
          // skills: [30, 1, 2],
          // job: 'Photography',
          tdf: '02:00:00',
          title: 'On the hunt for a UI designer',
          description: 'It is the perfect opportunity to work for us',
          location: 'Europe',
          jobs: ['Animation', 'Photography'],
          must_have_skills: [30],
          could_have_skills: [1, 2, 3, 4],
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
