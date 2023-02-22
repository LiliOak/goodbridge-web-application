<template>
    <div class="container">
      <div class="box">
        <h1>My Profile</h1>

        <img class="profile_picture" id="here_goes_the_image">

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

      <div v-if="this.isFreelancer===1" class="box">
        <h3>Freelancer Information</h3>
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

      <div v-if="this.isOutsourcer===1" class="box">
        <h3>Outsourcer Information</h3>
        
        <table>
          <tr>
            <td class="label">Your Company</td>
            <td> {{ this.outsourcer_company }}</td>
          </tr>

        </table>

        <div class="jobs" v-for="job_post in this.job_posts" v-bind:key="job_post">
          <table>
            <tr>
              <td class="label">Title</td>
              <td> {{ job_post.title }}</td>
            </tr>

            <tr>
              <td class="label">Location</td>
              <td> {{ job_post.location }}</td>
            </tr>

            <tr>
              <td class="label">Hourly Rate</td>
              <td> {{ job_post.hourly_rate }}</td>
            </tr>

            <tr>
              <td class="label">Time Diff Tolerance</td>
              <td> {{ job_post.time_diff_tolerance }}</td>
            </tr>

            <tr>
              <td class="label">Job Types</td>
              <td v-for="job_type in job_post.job_types" v-bind:key="job_type"> {{ job_type }}</td>
            </tr>

            <tr>
              <td class="label">Must Have Skills</td>
              <ul v-for="skill in job_post.must_haves" v-bind:key="skill"> {{ skill }}</ul>
            </tr>

            <tr>
              <td class="label">Could Have Skills</td>
              <ul v-for="skill in job_post.could_haves" v-bind:key="skill"> {{ skill }}</ul>
            </tr>

            <tr>
              <td class="label">Description</td>
              <td> {{ job_post.description }}</td>
            </tr>
          </table>

          <div>
            <button type="button" class="button_for_buttoning" @click="redirectOutoutsourcerForm(job_post.id)">Edit</button>
          </div>          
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
    padding-bottom: 5%;
  }

  .jobs{
    display: table;
    align-items:center;
    text-align: center;
    font-size: 20px;
    border-radius: 20px;
    margin-top: 3%;
    margin-left: auto;
    margin-right: auto;
    width: 80%;
    border: 2px solid gray;
    background-color: #BAE4F3;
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
  import {GetUser, fixLocation, GetFreelancerAndOutsourcerIfExists, GetUserPicture} from '@/lib'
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
              outsourcer_company: '',
              job_posts: {},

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
            document.getElementById("here_goes_the_image").src = response;
            }
          )
        },
        async editProfile(){
          this.$router.push('/edit_profile');
        },
        async redirectFreelancerForm(){
          this.$router.push('/freelancer_form');
        },
        async redirectOutoutsourcerForm(job_id){
          sessionStorage.setItem("job_id", job_id);
          this.$router.push('/outsourcer_form');
        },
        async getFreelancerAndOutsourcer(){
          await GetFreelancerAndOutsourcerIfExists(this.user_email).then(response => {
            this.isFreelancer = response.isFreelancer;
            this.isOutsourcer = response.isOutsourcer;

            if (this.isFreelancer === 1) {
              this.time_diff_tolerance = response.time_diff_tolerance.slice(0, -3);
              this.freelancer_hourly_rate = response.freelancer_hourly_rate;
              this.freelancer_work_types = response.freelancer_work_types.join(', ');
              this.freelancer_skills = response.freelancer_skills.join(', ');
            } else if (this.isOutsourcer === 1){
              this.outsourcer_company = response.outsourcer.company;
              this.job_posts = response.job_posts;
              
              Object.keys(this.job_posts).forEach(id => {
                this.job_posts[id].location = fixLocation(this.job_posts[id].location);
                this.job_posts[id].time_diff_tolerance = this.job_posts[id].time_diff_tolerance.slice(0, -3)
              })
            }
          });
        }
      },
      created(){
        this.user_email = sessionStorage.getItem("email");
        this.displayUser();
        this.getFreelancerAndOutsourcer();
        this.displayImage();
      }
  }
</script>
