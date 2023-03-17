<template>
    <div class="container_for_content">
      <h1>User Information</h1>

      <form @submit.prevent="submitForm">
        <label for="firstname">First name:</label>
        <input type="text" id="firstname" name="firstname" v-model="firstname" required>

        <label for="surname">Surname:</label>
        <input type="text" id="surname" name="surname" v-model="surname" required>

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
        </select>

        <label for="timezone">Choose your timezone</label>
        <select v-model="timezone">
          <option disabled value="" id="timezone">Please select one</option>
          <option v-for="tz in timezones" v-bind:key="tz">
            {{ tz }}
          </option>
        </select>

        <label for="values">Choose your values</label>
        <multiselect class="multi" v-model="selectedValues" min="2" max="6" :options=values :multiple="true" :close-on-select="false" placeholder="Choose your values">
        </multiselect>

        <button>Save Changes</button>
      </form>
    </div>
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

<style scoped>

</style>
<style src="vue-multiselect/dist/vue-multiselect.css"></style>

