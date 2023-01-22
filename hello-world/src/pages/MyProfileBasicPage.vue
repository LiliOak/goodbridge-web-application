<template>
    <div class="container">
      <div class="box">
        <h1>My Profile</h1>
        <ul>
          <li>Firstname: {{ user.firstname }} </li>
          <li>Surname: {{ user.surname }}</li>
          <li>Email: {{ email }}</li>
          <li>Location: {{ user.location }}</li>
          <li>Timezone: {{ user.timezone }}</li>
          <li>Allowable Time Difference: {{user.time_diff_tolerance}}</li>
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
  export default {
    data() {
          return {
              user: '',
              email: ''
          }
      },
      methods: {
        displayUser(){
          this.user = JSON.parse(localStorage.getItem("user"));
          this.email = localStorage.getItem("email");
          console.log(this.user);
        },
        fixUserLocation(){
          this.user.location = this.user.location.toLowerCase();
          this.user.location =  this.user.location.charAt(0).toUpperCase() + this.user.location.slice(1)
        }
      },
      created(){
        this.displayUser();
        this.fixUserLocation();
      }
  }
</script>
