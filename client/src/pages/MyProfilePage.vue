<template>
    <div class="container">
      <h1>My Profile</h1>
      <div class="box">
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
        <div>
          <button type="button" class="button_for_buttoning" @click="editProfile">Edit</button>
        </div>
      </div>

      <div v-if="this.isFreelancer===1" class="freelancer-container">
        <h4>Freelancer Information</h4>
        <table>
          <tr>
            <td class="label">Time Diff Tolerance</td>
            <td> {{ this.time_diff_tolerance }}</td>
          </tr>
          <tr>
            <td class="label">Hourly Rate</td>
            <td> {{ this.freelancer_hourly_rate }}</td>
          </tr>
          <tr>
            <td class="label">Work Types</td>
            <td> {{ this.freelancer_work_types }}</td>
          </tr>
          <tr>
            <td class="label">Skills</td>
            <td> {{ this.freelancer_skills }}</td>
          </tr>
        </table>
        <div>
          <button type="button" class="button_for_buttoning" @click="redirectFreelancerForm">Edit</button>
        </div>
      </div>
      <div class="push-down"></div>
    </div>
  </template>

<style scoped>

  td{
    padding-bottom: 15px;
  }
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

  .freelancer-container{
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
    padding: 10px;
  }

  div button{
    margin: 5%;
  }

</style>

<script>
  import {GetUser, fixLocation, GetFreelancerAndOutsourcerIfExists} from '@/lib'
  export default {
    data() {
          return {
              user: '',
              user_email: '',
              isFreelancer: 0,
              isOutsourcer: 0,
              time_diff_tolerance: '',
              freelancer_hourly_rate: '',
              freelancer_work_types: [],
              freelancer_skills: [],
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
        async editProfile(){
          this.$router.push('/edit_profile')
        },
        async redirectFreelancerForm(){
          this.$router.push('/freelancer_form')
        },
        async getFreelancerAndOutsourcer(){
          await GetFreelancerAndOutsourcerIfExists(this.user_email).then(response => {
            this.isFreelancer = response.isFreelancer;
            console.log(response);
            this.time_diff_tolerance = response.time_diff_tolerance.slice(0, -3);
            this.freelancer_hourly_rate = response.freelancer_hourly_rate;
            this.freelancer_work_types = response.freelancer_work_types.join(', ');
            this.freelancer_skills = response.freelancer_skills.join(', ');
            
          });
        }
      },
      created(){
        this.displayUser();
        this.getFreelancerAndOutsourcer();
      }
  }
</script>
