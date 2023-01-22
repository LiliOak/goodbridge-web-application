<template>
    <div class="hello">
      <h1>Hello {{ received_user.firstname }}, you are logged in!</h1> 
      <br>
      <h2> <a href="/my_profile_basic">My Profile</a></h2>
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
      methods: {
        async getUser(){
          try {
            this.user_email = localStorage.getItem("email")
      
            axios.post("/api/retrieve_user/", {'email': this.user_email}).then(response => {
              this.received_user = response.data;
              return this.received_user;
            })
          } catch(error){
            console.log(error);
          }
        }
      },
    created(){
      let user_details = this.getUser();
      console.log(user_details);
      console.log(user_details.data);
      console.log(user_details.firstname);
    }
  }
</script>
