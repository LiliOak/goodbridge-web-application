<template>
    <h1>Freelancer Form</h1>
      <div class="container">  
        <form>
          <div class="option">
            <label for="timeDifference">Allowable time difference:</label>
            <multiselect class='multi' v-model="selectedTimeDifference" :options="this.availableTimeDifferences" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Specify a time difference"></multiselect>
          </div>
  
          <div class="option">
            <label for="location">Hourly rate/pay:</label>
            <multiselect class='multi' v-model="selectedPayRange" :options="this.availableTimeRanges" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Choose your pay range"></multiselect>
          </div>

          <div class="option">
            <label for="value">Type of freelance:</label>
            <multiselect class='multi' v-model="this.selectedFreelanceTypes" :options="this.availableFreelanceTypes" :multiple="true" :close-on-select="false" placeholder="Choose your types" @select="onSelect" @remove="onRemove"></multiselect>
          </div>

          <div class="option">
            <label for="value">Choose your most important Skills:</label>
            <multiselect class='multi' v-model="this.skills" :options="this.availableSkills" :multiple="true" :close-on-select="false" placeholder="Choose your Skills"></multiselect>
          </div>

          <div class="option">
            <label for="value">Choose your most important values:</label>
            <multiselect class='multi' min="2" max="6" v-model="this.selectedValues" :options="this.importantValues" :multiple="true" :close-on-select="false" placeholder="Choose your values"></multiselect>
        </div>
          <button @click="submitForm">Submit</button>
        </form>
      </div>
    </template>
    
    <script>
    import Multiselect from 'vue-multiselect';
    import axios from 'axios';
    import {GetUser, fixLocation} from '@/lib';
  
    export default {
      components: { Multiselect },
      data(){
        return {
          availableTimeDifferences: ['My Timezone only', '01:00', '02:00', '03:00', '04:00', '05:00', '06:00', '07:00', '08:00', '09:00', '10:00', '11:00', '12:00', 'Any'],
          availableTimeRanges: ['£10-£20', '£20-£30', '£30-£40', '£40-£50', '£50-£60', '£60-£70', '£70+'],
          selectedTimeDifference:'',
          selectedPayRange: '',
          availableFreelanceTypes: [],
          selectedFreelanceTypes: '',
          selectedValues: [],
          importantValues: [],
          skills: [],
          availableSkills: [],
        }
      },
      methods: {
        showSkills(){
          console.log(this.skills);
        },
        async submitForm() {
            let email = null
            if (sessionStorage.getItem("email")){
              email = sessionStorage.getItem("email")
            }

            const formData = {
              email: email,
              time_difference: this.selectedTimeDifference,
              pay_range: this.selectedPayRange,
              freelanceTypes: this.selectedFreelanceTypes,
              skills: this.skills,
              values: this.selectedValues
            };

             axios.post("/api/freelancerform/", formData)
              .then(() => {
                this.$router.push('/my_profile')
              })
              .catch(error => {
                console.log(error)
              })
          },
          async getInfoData() {
              try {
                const response = await axios.get('/api/infodata/');
                let responseValues = JSON.parse(response.data.values);

                Object.keys(responseValues).forEach(key => {
                  this.importantValues.push(responseValues[key]['fields']['social_value_name'])
                })

              } catch (error) {
                  console.log(error);
              }
          },
          async loadUser(){
            this.user_email = sessionStorage.getItem("email");
            GetUser(this.user_email).then(response => {
                let user = response;
                this.selectedLocation = fixLocation(user.location);
                let regex_pattern = /\[|\]|'/g;
                this.selectedValues = user.values.replaceAll(regex_pattern, '').split(", ");
            })
        },
        async onSelect(selectedFreelanceTypes) {
          await axios.post("api/get_skills/", {'selectedFreelanceTypes': selectedFreelanceTypes,}).then(response => {
            let responseValues = JSON.parse(response.data);
            responseValues.forEach(response_item => {
              this.availableSkills.push(response_item['fields']['skill_name']);
            })
          });
        },
        async onRemove(selectedFreelanceTypes) {
          await axios.post("api/get_skills/", {'selectedFreelanceTypes': selectedFreelanceTypes,}).then(response => {
            let responseValues = JSON.parse(response.data);
            let removedSkills = [];
            responseValues.forEach(response_item => {
              removedSkills.push(response_item['fields']['skill_name']);
            })
            this.availableSkills = this.availableSkills.filter(x => removedSkills.indexOf(x) === -1);
            this.skills = this.skills.filter(x => removedSkills.indexOf(x) === -1);
          });
        },
        async getUserJobs(){
          await axios.get("api/get_user_jobs/").then(response => {
            this.availableFreelanceTypes = response.data;
          });
        }
      },
      created(){
        this.getUserJobs();
        this.getInfoData();
        this.loadUser();
      }
    }
    </script>
  
    <style src="vue-multiselect/dist/vue-multiselect.css"></style>
    <style scoped>
    h1{
      padding-top:1rem;
    }
    .multi {
      min-width: 280px;
      border-width: 1px;
      border-color: -internal-light-dark(rgb(118, 118, 118), rgb(133, 133, 133));
      border-image: initial;
      margin-top: 0.6rem;
      margin-bottom: 0.6rem;
      border-radius: 10px;
    }
    
    form {
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      width: 80%;
      padding: 30px;
      
    }
    button {
      margin-top: 1.5rem;
      margin-bottom: 1.5rem;
      width: 282px;
      padding: 13px;
      background-color: #F9680A;
      border: none;
      color: #fff;
      font-size: 16px;
      cursor: pointer;
      border-radius: 10px;
    }
    @media (max-width: 500px) {
      form {
        width: 100%;
      }
    }
    .container {
      background: #F5EAE7;
      position: relative;
      display: flex;
      top: 55%;
      width: 100%;
      max-width: 700px;
      margin:0 auto;
      border-radius: 10px;
      justify-content: center;
    }

    .option{
      text-align: center;
      margin: 1rem;
      width: 100%;
    }
    
  </style>
  
  