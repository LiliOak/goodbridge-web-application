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
          hourly_rate: 1.00,
          skills: [30],
          job: 'Photography',
          tdf: '02:00:00'
          // title: 'On the hunt for a UI designer',
          // description: 'It is the perfect opportunity to work for us',
          // location: 'Europe',
          // jobs: ['Animation', 'Photography'],
          // skills: [30, 31],
          // company: 'Morgan Stanley',
          // values: [13, 7],
          // hourly_rate: 1,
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
