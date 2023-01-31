<template>
  <body>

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
            <option v-for="loc in this.locations" v-bind:key="loc">
              {{ loc }}
            </option>
          </select><br>

          <label for="timezone">Choose your timezone</label>
          <select v-model="timezone">
            <option disabled value="" id="timezone">Please select one</option>
            <option v-for="tz in timezones" v-bind:key="tz">
              {{ tz }}
            </option>
          </select>

          <div class="values">
            <p for="values">Choose your values</p>
            <multiselect v-model="this.values" :options=this.values_available :multiple="true" :close-on-select="false" placeholder="Choose your values">
            </multiselect>
          </div>

          <br>
          <input type="submit" value="Edit Profile">
        </form>
      </div>
    </div>
  </body>
</template>

<script setup>
import Multiselect from 'vue-multiselect';
</script>

<script>
  import axios from 'axios'
  import {GetUser, fixLocation} from '@/lib'
  export default {
      data() {
          return {
              timezones: [''],
              locations: ['Europe', 'Asia', 'North America',
                          'South America', 'Australia', 'Africa', 'Oceania'],
              firstname: '',
              surname: '',
              selectedLocation: '',
              timezone: '',
              values: [],
              user: '',
              values_available: [],
          }
      },
      methods: {
        async getInfoData() {
              try {
                const response = await axios.get('/api/infodata/');
                let responseValues = JSON.parse(response.data.values);

                Object.keys(responseValues).forEach(key => {
                  this.values_available.push(responseValues[key]['fields']['social_value_name'])
                })

                this.timezones = response.data.timezones;
                this.timezones = this.timezones.replace(/[["\]]/g, '').split(',');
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
              email: email,
              values: this.values
            }
             axios.post("/api/update_user/", formData)
              .then(() => {
                this.$router.push('/my_profile')
              })
              .catch(error => {
                console.log(error)
              })
          },
          async loadUser(){
            this.user_email = localStorage.getItem("email");
            GetUser(this.user_email).then(response => {
                this.user = response;
                this.firstname = this.user.firstname;
                this.surname = this.user.surname;

                let location_words = this.user.location.split("_");
                let location_words_fixed = [];              
                location_words.forEach(location => {
                  location_words_fixed.push(fixLocation(location));
                });

                this.user.location = location_words_fixed.join(" ");
                this.selectedLocation = this.user.location;
                this.timezone = this.user.timezone;
                this.values = this.user.values;

                let regex_pattern = /\[|\]|'/g;
                this.values = this.values.replaceAll(regex_pattern, '').split(", ");
            })
        },
      },
      created() {
          this.getInfoData();
          this.loadUser();
      }
  }
</script>

<style src="vue-multiselect/dist/vue-multiselect.css"></style>
<style scoped>
.values{
  margin: auto;
  width: 75%;
  padding: 10px;
}

p{
  display: inline-block;
  clear: left;
  width: 250px;
  text-align: center;
  font-weight: bold;
  margin-right: 10px;
}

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
