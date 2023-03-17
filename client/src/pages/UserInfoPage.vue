<template>
  <body>
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h1>User Information</h1>
        </div>
        <form @submit.prevent="submitForm">
          <label for="firstname">First name:</label>
          <input type="text" id="firstname" name="firstname" v-model="firstname" required><br>

          <label for="surname">Surname:</label>
          <input type="text" id="surname" name="surname" v-model="surname" required><br>

          <label for="location">Choose your location:</label>
          <select v-model="selectedLocation">
            <option disabled value="" id="location">Please select one</option>
            <option>Europe</option>
            <option>Asia</option>
            <option>North America</option>
            <option>South America</option>
            <option>Antarctica</option>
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

          <div class="values">
            <p for="values">Choose your values</p>
            <multiselect v-model="selectedValues" min="2" max="6" :options=values :multiple="true" :close-on-select="false" placeholder="Choose your values">
            </multiselect>
          </div>
          

          <input type="submit" value="Sign Up">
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
  import {EmptyFieldsAlert, InvalidValuesAlert} from '@/lib';
  export default {
      data() {
          return {
              timezones: [''],
              firstname: '',
              surname: '',
              selectedLocation: '',
              timezone: '',
              values: [],
              selectedValues: []
          }
      },
      methods: {
          async getInfoData() {
              try {
                const response = await axios.get('/api/infodata/');
                let responseValues = JSON.parse(response.data.values);

                Object.keys(responseValues).forEach(key => {
                  this.values.push(responseValues[key]['fields']['social_value_name'])
                })

                this.timezones = response.data.timezones;
                this.timezones = this.timezones.replace(/[["\]]/g, '').split(',');
              } catch (error) {
                  console.log(error);
              }
          },
          async submitForm() {
            let email = null
            if (sessionStorage.getItem("email")){
              email = sessionStorage.getItem("email")
            }
            const formData = {
              firstname: this.firstname,
              surname: this.surname,
              location: this.selectedLocation,
              timezone: this.timezone,
              email: email,
              values: this.selectedValues
            }
            if (formData.firstname === '' || formData.location === '' || formData.location === '' || formData.timezone === '' || formData.values.length === 0){
              EmptyFieldsAlert();
            }else if (formData.values.length < 2 || formData.values.length > 6) {
              InvalidValuesAlert();
            } else{
              axios.post("/api/userinfo/", formData)
                .then(() => {
                  sessionStorage.setItem("isAuthenticated", JSON.parse('true'))
                  this.$router.push('/landing')
                })
                .catch(error => {
                  console.log(error)
                })
            }
            
          },
      },
      created() {
          this.getInfoData();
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

.container {
  background: #F5EAE7;
  height: 100%;
  width: 500px;
  margin: 5% auto;
  border-radius: 10px;
  padding: 15px 20px;
}

label {
  font-weight: bold;
  margin-right: 10px;
}

input[type="text"],
input[type="number"], select, multi-select {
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
