<template>
    <div class="hello">
      <h1>Hello {{ received_user.firstname }}, you are logged in!</h1> 
      <br>
    </div>

</template>


  <style scoped>
  body {
    margin: 0px;
    padding: 0px;
  }
  .hello{
    height: 1200px;
  }
  h1, h2 {
    font-weight: normal;
  }
  ul {
    list-style-type: none;
    padding: 0;
  }
  li {
    display: inline-block;
    margin: 0 10px;
  }
  a {
    color: #42b983;
  }
  </style>

<script>
  import axios from 'axios'
  export default {
    data() {
          return {
              user_email: '',
              received_user: ''
          }
      },
    props: ['forceRerender'],
    methods: {
      async getUser(){
        const isAuthenticated = localStorage.getItem("isAuthenticated")
        if (isAuthenticated) {
          try {
            this.user_email = localStorage.getItem("email")

            await axios.post("/api/retrieve_user/", {'email': this.user_email}).then(response => {
              this.received_user = response.data;
            })
          } catch(error){
            console.log(error);
          }
        }
      }
    },
    created(){
      this.forceRerender()
      this.getUser();
    },
  }
</script>
