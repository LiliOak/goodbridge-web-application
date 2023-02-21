<template>
    <div class="container">

      <div class="box">
        <h1>My Profile</h1>

        {{picture}}
        <div id="here_goes_the_fucking_image">

        </div>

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
  import {GetUser, fixLocation, GetUserPicture} from '@/lib'
  export default {
    data() {
          return {
              user: '',
              picture: ''
          }
      },
      methods: {
        async displayUser(){
          GetUser(this.user_email).then(response => {
              this.user = response;

              this.user.location = fixLocation(this.user.location);
              let regex_pattern = /\[|\]|'/g;
              this.user.values = this.user.values.replaceAll(regex_pattern, '');
          })
        },
        async displayImage() {
          GetUserPicture(this.user_email).then(response => {
            console.log(URL.createObjectURL(response));
            console.log(response)


            this.picture = 'data:image/jpeg;base64,' + btoa(response);


            const img = new Image();
            img.src = this.picture;
            document.getElementById("here_goes_the_fucking_image").appendChild(img);
              }
          )
        }
      },

      created(){
        this.user_email = localStorage.getItem("email");
        this.displayUser();
        this.displayImage();
      }
  }
</script>
