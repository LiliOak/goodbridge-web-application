<template>
    <div class="hello">
      <h1>Hello, you are logged in!</h1> 
      <br>
      <h2> {{ user_email }}</h2>
      <br>
      <h3>{{ received_user }}</h3>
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
              console.log(response.data)
            })
          } catch(error){
            console.log(error);
          }
        }
      },
    created(){
      this.getUser();
    }
  }
</script>
