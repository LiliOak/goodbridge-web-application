<template>
  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h1>Edit Profile</h1>
        </div>
        <form @submit.prevent="submitForm">
          <label for="firstname">First name:</label>
          <input type="text" id="firstname" name="firstname" v-model="firstname"><br>

          <label for="surname">Surname:</label>
          <input type="text" id="surname" name="surname" v-model="surname"><br>

          <label for="location">Choose your location:</label>
          <select v-model="selectedLocation">
            <option disabled value="" id="location">Please select one</option>
            <option>Europe</option>
            <option>Asia</option>
            <option>North America</option>
            <option>South America</option>
            <option>Australia</option>
            <option>Africa</option>
            <option>Oceania</option>
          </select><br>

          <label for="timezone">Choose your timezone</label>
          <select v-model="timezone">
            <option disabled value="" id="timezone">Please select one</option>
            <option v-for="tz in timezones" v-bind:key="tz">
              {{ tz }}
            </option>
          </select><br>

          <input type="submit" value="Edit Profile">
        </form>
      </div>
    </div>
  </body>
</template>

<script>
  import axios from 'axios'
  import {GetUser, fixLocation} from '@/lib'
  export default {
      data() {
          return {
              timezones: [''],
              firstname: '',
              surname: '',
              selectedLocation: '',
              timezone: '',
              user: '',
          }
      },
      methods: {
          async getTimezones() {
              try {
                const response = await axios.get('/api/timezones/');
                this.timezones = response.data;
                this.timezones = this.timezones.replace(/[["\]]/g, '').split(',')
              } catch (error) {
                  console.log(error);
              }
          },
          async submitForm() {
            let email = null
            if (localStorage.getItem("email")){
              email = localStorage.getItem("email")
            }
            const formData = {
              firstname: this.firstname,
              surname: this.surname,
              location: this.selectedLocation,
              timezone: this.timezone,
              email: email
            }
             axios.post("/api/update_user/", formData)
              .then(() => {
                this.$router.push('/my_profile')
              })
              .catch(error => {
                console.log(error)
              })
          },
          fixUserLocation(){
            this.user.location = this.user.location.toLowerCase();
            this.user.location =  this.user.location.charAt(0).toUpperCase() + this.user.location.slice(1)
          },
          async loadUser(){
            this.user_email = localStorage.getItem("email");
            GetUser(this.user_email).then(response => {
                this.user = response;
                this.user.location = fixLocation(this.user.location);
                this.firstname = this.user.firstname;
                this.surname = this.user.surname;
                this.selectedLocation = this.user.location;
                this.timezone = this.user.timezone;
            })
        },
      },
      created() {
          this.getTimezones();
          this.loadUser();
      }
  }
</script>

<style scoped>
h2 {
  margin-top: 20px;
}
label{
  display: inline-block;
  float: left;
  clear: left;
  width: 250px;
  text-align: center;
}
input{
  display: inline-block;

}

.button>p {
  font-size: 20px;
  position: relative;
  bottom: 7px;
  margin-left: 5px;
  color: white;
}

.top-row {
  margin-bottom: 70px;
}

.container {
  background: #F5EAE7;
  height: 500px;
  width: 500px;
  margin: 0 auto;
  border-radius: 10px;
  padding: 15px 20px;
}

label {
  font-weight: bold;
  margin-right: 10px;
}

input[type="text"],
input[type="number"], select {
  padding: 10px;
  margin-bottom: 20px;
  width: 200px;
  border-radius: 5px;
  border: 1px solid gray;
}

input[type="submit"] {
  margin-bottom: 2rem;
  margin-top: 1rem;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 15vw;
  height: 3.5vw;
  border-radius: 10px;
  border: none;
  color: white;
}
</style>
