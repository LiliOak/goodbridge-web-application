<template>
    <div class="container">
      <div class="box">
        <h1>My Profile</h1>
        <table>
          <tr>
            <td>Firstname</td>
            <td>{{ user.firstname }}</td>
          </tr>
          <tr>
            <td>Surname</td>
            <td>{{ user.surname }}</td>
          </tr>
          <tr>
            <td>Email</td>
            <td>{{ this.user_email }}</td>
          </tr>
          <tr>
            <td>Location</td>
            <td>{{ user.location }}</td>
          </tr>
          <tr>
            <td>Timezone</td>
            <td>{{ user.timezone }}</td>
          </tr>
          <tr>
            <td>Allowable Time Difference</td>
            <td>{{ user.time_diff_tolerance }}</td>
          </tr>
        </table>
      </div>
    </div>
  </template>

  <style scoped>
  body {
    margin: 0;
    padding: 0;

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
    margin-top: 10px;
    margin-bottom: 10px;
  }

  /* For when we have profile pictures, this will make it look nice */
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

  table{
    margin: auto;
    text-align: center;
  }

  .box{
    width: 100%;
  }
  </style>

<script>
  import {GetUser} from '@/lib'
  export default {
    data() {
          return {
              user: ''
          }
      },
      methods: {
        async displayUser(){
          this.user_email = localStorage.getItem("email");
          GetUser(this.user_email).then(response => {
              this.user = response;
              this.fixUserLocation();
          })
        },
        fixUserLocation(){
          this.user.location = this.user.location.toLowerCase();
          this.user.location =  this.user.location.charAt(0).toUpperCase() + this.user.location.slice(1)
        }
      },
      created(){
        this.displayUser();
      }
  }
</script>
