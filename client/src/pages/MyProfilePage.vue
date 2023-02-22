<template>
    <div class="container">
      <div class="box">
        <h1>My Profile</h1>

        <img class="profile_picture" id="here_goes_the_fucking_image">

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
      </div>
      <div>
        <button type="button" class="button_for_buttoning" @click="editProfile">Edit Profile</button>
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
    border-radius: 20px;
    margin-top: 3%;
    margin-left: auto;
    margin-right: auto;
    width: 60%;
    border: 2px solid gray;
    background-color: #F5EAE7;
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
    padding: 10px;
  }

  div button{
    margin: 5%;
  }

</style>

<script>
  import {GetUser, fixLocation, GetUserPicture} from '@/lib'
  export default {
    data() {
          return {
              user: '',
          }
      },
      methods: {
        async displayUser(){
          this.user_email = sessionStorage.getItem("email");
          GetUser(this.user_email).then(response => {
              this.user = response;
              this.user.location = fixLocation(this.user.location);
              let regex_pattern = /\[|\]|'/g;
              this.user.values = this.user.values.replaceAll(regex_pattern, '');
          })
        },
        async displayImage() {
          GetUserPicture(this.user_email).then(response => {
            document.getElementById("here_goes_the_fucking_image").src = response;
            }
          )
        },
        async editProfile(){
          this.$router.push('/edit_profile')
        }
      },
      created(){
        this.user_email = sessionStorage.getItem("email");
        this.displayUser();
        this.displayImage();
      }
  }
</script>
