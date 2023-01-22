<template>
    <div class="container">
      <div class="box">
        <h1>My Profile</h1>
        <ul>
          <li>Fistname: Robert Downey Jr.</li>
          <li>Surname: Downey Jr.</li>
          <li>Email: 50 years</li>
          <li>Date Joined: xxx</li>
          <li>Location: xxx</li>
          <li>Time Zone: xxx</li>
          <li>Allowable Time Difference: xxx</li>
            </ul>
      </div>
    </div>

  </template>


  <style scoped>
  body {
    margin: 0;
    padding: 0;

  }

  *{
    box-sizing: border-box;
  }

  ul{
    list-style: none;
  }
  .box{
    display: table;
    align-items:center;
    text-align: center;
    font-size: 20px;
    padding: 30px 30px;
    border-radius: 20px;
  }

  .box img{
    border-radius: 50%;
    border: 2px solid rgb(0, 0, 0);
    height: 250px;
    width: 250px;
  }
  .container{
    margin: auto;
    text-align: center;
  }

  .box{
    width: 100%;
  }

  .About{
    width: 100%;
    margin: 0;
    margin-top: 20px;
  }

  .About h1{
    text-align: center;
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
