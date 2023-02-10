<template>
    <h1>Outsourcer Form</h1>
      <div class="container">  
        <form>

          <div class="option">
            <label for="job_post_title">Title of Job Post</label>
            <input type="text" name="job_post_title" v-model="this.jobPostTitle" id="job_post_title" placeholder="Job Title" required/>
          </div>
          
          <div class="option">
            <label for="timeDifference">Allowable time difference</label>
            <select v-model="this.selectedTimeDifference" required>
              <option disabled value="" id="timeDifference">Please select one</option>
              <option v-for="time_diff in this.availableTimeDifferences" v-bind:key="time_diff">
                {{ time_diff }}
              </option>
            </select><br>
          </div>
  
          <div class="option">
            <label for="location">Hourly rate/pay</label>
            <input type="number" min="8" step="any" v-model="this.pay" required/>
          </div>

          <div class="option">
            <label for="value">What types of freelancers are you looking for?</label>
            <multiselect class='multi' v-model="this.selectedFreelanceTypes" :options="this.availableFreelanceTypes" :multiple="true" :close-on-select="false" placeholder="Choose your types" :allow-empty="false" @select="onSelect" @remove="onRemove">
            </multiselect>
          </div>

          <div class="option">
          <label for="value">What are some must have skills?</label>
          <multiselect class='multi' v-model="this.mustHaveSkills" :options="this.availableSkills" :multiple="true" :close-on-select="false" placeholder="Choose your Skills">
          </multiselect>
          </div>

          <div class="option">
          <label for="value">What are some nice to have skills?</label>
          <multiselect class='multi' v-model="this.niceHaveSkills" :options="this.availableSkills" :multiple="true" :close-on-select="false" placeholder="Choose your Skills">
          </multiselect>
          </div>

          <div class="option">
            <label for="location">Where is the role based?</label>
            <select v-model="selectedLocation">
              <option disabled value="" id="location">Please select one</option>
              <option v-for="loc in this.locations" v-bind:key="loc">
                {{ loc }}
              </option>
            </select><br>
          </div>

          <div class="option">
            <label for="value">Choose your most important values:</label>
            <multiselect class='multi' min="3" max="6" v-model="this.selectedValues" :options="this.importantValues" :multiple="true" :close-on-select="false" placeholder="Choose your values"></multiselect>
          </div>

          <div class="option">
            <label for="value">Please give a description of the role</label>
            <textarea v-model="this.description"></textarea>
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
          jobPostTitle: '',
          availableTimeDifferences: ['My Timezone only', '01:00', '02:00', '03:00', '04:00', '05:00', '06:00', '07:00', '08:00', '09:00', '10:00', '11:00', '12:00', 'Any'],
          selectedTimeDifference:'',
          pay: '',
          availableFreelanceTypes: [],
          selectedFreelanceTypes: '',
          selectedValues: [],
          importantValues: [],
          mustHaveSkills: [],
          niceHaveSkills: [],
          availableSkills: [],
          locations: ['Europe', 'Asia', 'North America',
                          'South America', 'Australia', 'Africa', 'Oceania'],
          selectedLocation: '',
          description: '',
        }
      },
      methods: {
        async submitForm() {
            let user_email = null
            if (localStorage.getItem("email")){
              user_email = localStorage.getItem("email")
            }

            if (this.selectedFreelanceTypes.length == 0) {
              alert("Please select at least one freelancer type that you're looking for")
              return
            } else if (this.selectedValues.length < 3) {
              alert("Please select at least one value that best aligns with yourself")
              return
            } else if (this.mustHaveSkills.length == 0) {
              alert("Please select at least one must have skill that applicants should have")
              return
            } else if (this.niceHaveSkills.length == 0) {
              alert("Please select at least one nice to have skill that applicants would ideally have")
              return
            }

            const formData = {
              email: user_email,
              title: this.jobPostTitle,
              time_difference: this.selectedTimeDifference,
              hourly_rate: this.pay,
              jobs: this.selectedFreelanceTypes,
              must_have_skills: this.mustHaveSkills,
              nice_have_skills: this.niceHaveSkills,
              location: this.selectedLocation,
              description: this.description,
              values: this.selectedValues
            };

            axios.post("/api/submit_freelancer_form/", formData)
            .then(() => {
              this.$router.push('/matching_goodworks')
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
            this.user_email = localStorage.getItem("email");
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
            this.niceHaveSkills = this.niceHaveSkills.filter(x => removedSkills.indexOf(x) === -1);
            this.mustHaveSkills = this.mustHaveSkills.filter(x => removedSkills.indexOf(x) === -1);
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
      border-radius: 0px;
      margin-top: 0.6rem;
      margin-bottom: 0.6rem;
      border-radius: 10px;
    }
    
    form {
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      width: 350px;
      padding: 30px;
      
    }
    input {
      margin: 5px 0;
      width: 100%;
      padding: 10px;
      border: 1px solid #ccc;
      box-sizing: border-box;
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
    @media (max-width: 480px) {
      form {
        width: 100%;
      }
    }
    .container {
      background: #F5EAE7;
      position: absolute;
      display: flex;
      top: 55%;
      left: 50%;
      transform: translate(-50%, -25%);
      width: 100%;
      max-width: 400px;
      margin:50px 0 0 0;
      border-radius: 10px;
       
    }
    select{
      margin-top: 0.6rem;
      margin-bottom: 0.6rem;
      width: 280px;
      height: 35px;
      
    }
    option{
      text-align: center;
    }
    .option input{
      border-radius: 10px;
    }
    .option select{
      border-radius: 10px;
    }

    .option textarea{
      border-radius: 10px;
      width: 100%;
      height: 100%;
    }
  
    
  </style>
  
  