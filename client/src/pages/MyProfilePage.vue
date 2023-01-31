<template>
    <div class="container">
      <div class="box">
        <h1>My Profile</h1>
        <table>
          <tr>
            <td class="label">Firstname</td>
            <td>{{ user.firstname }}</td>
          </tr>
          <tr>
            <td class="label">Surname</td>
            <td>{{ user.surname }}</td>
          </tr>
          <tr>
            <td class="label">Email</td>
            <td>{{ this.user_email }}</td>
          </tr>
          <tr>
            <td class="label">Location</td>
            <td>{{ user.location }}</td>
          </tr>
          <tr>
            <td class="label">Timezone</td>
            <td>{{ user.timezone }}</td>
          </tr>
          <tr>
            <td class="label">Values</td>
            <td>
              {{ user.values }}
            </td>
          </tr>
        </table><br>
        <a href="edit_profile">edit profile</a>
      </div>

      <div class="push-down"></div>
    </div>
  </template>

<style scoped>

  .push-down{
    margin-bottom: 175px;
  }
  .label{
    font-weight: bold;
    padding-right: 1em;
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
    width: 100%;
  }

  /* For when we have profile pictures, this will make it look nice */
  .box img{
    border-radius: 50%;
    border: 2px solid rgb(0, 0, 0);
    height: 250px;
    width: 250px;
  }

  table{
    margin: auto;
    text-align: center;
  }

</style>

<script>
  import {GetUser, fixLocation} from '@/lib'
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
              let location_words = this.user.location.split("_");
              let location_words_fixed = [];              
              location_words.forEach(location => {
                location_words_fixed.push(fixLocation(location));
              });

              this.user.location = location_words_fixed.join(" ");
              console.log(this.user.location);
              let regex_pattern = /\[|\]|'/g;
              this.user.values = this.user.values.replaceAll(regex_pattern, '');
          })
        },
      },
      created(){
        this.displayUser();
      }
  }
</script>
