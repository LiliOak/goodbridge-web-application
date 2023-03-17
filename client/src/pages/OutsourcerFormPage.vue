<template>
  <body>
    <h1>Outsourcer Form</h1>
      <div class="container">
        <form @submit.prevent="submitForm">
          <div class="option">
            <label for="job_post_title">Title of the job posting</label>
            <input type="text" name="job_post_title" v-model="this.jobPostTitle" id="job_post_title" placeholder="Title" required/>
          </div>

          <div class="option">
            <label for="company">What company do you work for?</label>
            <input type="text" name="company" v-model="this.company" id="company" placeholder="Company" required/>
          </div>

          <div class="option">
            <label>Allowable time difference</label>
            <multiselect class='multi' v-model="selectedTimeDifference" :options="this.availableTimeDifferences" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Specify a time difference"></multiselect>
          </div>

          <div class="option">
            <label>Hourly rate/pay:</label>
            <multiselect class='multi' v-model="selectedPayRange" :options="this.availablePayRanges" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Choose your pay range"></multiselect>
          </div>

          <div class="option">
            <label>What types of freelancers are you looking for?</label>
            <multiselect class='multi' v-model="this.selectedFreelanceType" :options="this.availableFreelanceTypes" :close-on-select="true" placeholder="Choose your types" :allow-empty="false" @select="onSelect" @remove="onRemove">
            </multiselect>
          </div>

          <div class="option">
            <label>What are some must-have skills?</label>
            <multiselect class='multi' v-model="this.mustHaveSkills" :options="this.availableSkills" :multiple="true" :close-on-select="false" placeholder="Choose your skills">
            </multiselect>
          </div>

          <div class="option">
            <label>What are some nice-to-have skills?</label>
            <multiselect class='multi' v-model="this.niceHaveSkills" :options="this.availableSkills" :multiple="true" :close-on-select="false" placeholder="Choose your skills">
            </multiselect>
          </div>

          <div class="option">
            <label>Where is the role based?</label>
            <multiselect class='multi' v-model="selectedLocation" :options="this.locations" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Specify a location"></multiselect>
          </div>

          <div class="option">
            <label>Choose your most important values:</label>
            <multiselect class='multi' :min=2 :max=6 v-model="this.selectedValues" :options="this.importantValues" :multiple="true" :close-on-select="false" placeholder="Choose your values"></multiselect>
          </div>

          <div class="option">
            <label>Please give a description of the role</label>
            <textarea v-model="this.description"></textarea>
          </div>

          <button>Submit</button>
        </form>
      </div>
  </body>

    </template>
    
    <script>
    import Multiselect from 'vue-multiselect';
    import axios from 'axios';
    import {GetUser, fixLocation, EmptyFieldsAlert, InvalidValuesAlert} from '@/lib';
  
    export default {
      components: { Multiselect },
      data(){
        return {
          jobPostTitle: '',
          availableTimeDifferences: ['My Timezone only', '01:00', '02:00', '03:00', '04:00', '05:00', '06:00', '07:00', '08:00', '09:00', '10:00', '11:00', '12:00', 'Any'],
          selectedTimeDifference:'',
          availablePayRanges: ['£10-£20', '£20-£30', '£30-£40', '£40-£50', '£50-£60', '£60-£70', '£70+'],
          selectedPayRange: '',
          availableFreelanceTypes: [],
          selectedFreelanceType: '',
          selectedValues: [],
          importantValues: [],
          mustHaveSkills: [],
          niceHaveSkills: [],
          availableSkills: [],
          locations: ['Europe', 'Asia', 'North America',
                          'South America', 'Australia', 'Africa', 'Oceania'],
          selectedLocation: '',
          description: '',
          company: '',
          job_post_id: '',
        }
      },
      methods: {
        async submitForm() {
            let user_email = null
            if (sessionStorage.getItem("email")){
              user_email = sessionStorage.getItem("email")
            }
            const formData = {
              email: user_email,
              title: this.jobPostTitle,
              time_difference: this.selectedTimeDifference,
              pay_range: this.selectedPayRange,
              job: this.selectedFreelanceType,
              must_have_skills: this.mustHaveSkills,
              nice_have_skills: this.niceHaveSkills,
              location: this.selectedLocation,
              description: this.description,
              values: this.selectedValues,
              company: this.company,
              id: this.job_post_id
            };
            if (formData.title === '' || formData.time_difference === '' || formData.pay_range === '' || formData.job === '' ||
                formData.must_have_skills.length === 0 || formData.nice_have_skills.length === 0 || formData.location === '' ||
                formData.description === '' || formData.values.length === 0){

              EmptyFieldsAlert();
            } else if (formData.values.length < 2 || formData.values.length > 6){
              InvalidValuesAlert();
            } else{
              axios.post("/api/goodworks-match/?type=outsourcer", formData)
                .then(() => {
                  if(window.history.state.back === '/my-profile'){
                      this.$router.push('/my-profile')
                    }else{
                      this.$router.push('/matching-goodworks')
                    }
                })
                .catch(error => {
                  console.log(error)
                })
            }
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
        async onSelect(selectedFreelanceType) {
          this.availableSkills = []
          this.mustHaveSkills = []
          this.niceHaveSkills = []
          await axios.post("api/get_skills/", {'selectedFreelanceTypes': selectedFreelanceType,}).then(response => {
            let responseValues = JSON.parse(response.data);
            responseValues.forEach(response_item => {
              this.availableSkills.push(response_item['fields']['skill_name']);
            })
          });
        },
        async getUserJobs(){
          await axios.get("api/get_user_jobs/").then(response => {
            this.availableFreelanceTypes = response.data;
          });
        },
        async getJobPost(){
          let job_post_id = sessionStorage.getItem("job_id");
          if (job_post_id){
            sessionStorage.removeItem("job_id");
            await axios.post("api/get_job_post", {'job_post_id': job_post_id}).then(response => {
              this.jobPostTitle = response.data.job_post.title;
              if (response.data.job_post.time_diff_tolerance === '00:00:00') {
                response.data.job_post.time_diff_tolerance = "My Timezone only";
              } else if (response.data.job_post.time_diff_tolerance === 'None') {
                response.data.job_post.time_diff_tolerance = "Any";
              } else {
                response.data.job_post.time_diff_tolerance = response.data.job_post.time_diff_tolerance.slice(0, -3);
              }
              this.selectedTimeDifference = response.data.job_post.time_diff_tolerance;
              this.selectedPayRange = response.data.job_post.hourly_rate
              this.selectedFreelanceType = response.data.job_post.job_types
              this.onSelect(this.selectedFreelanceType);
              this.mustHaveSkills = response.data.job_post.must_haves
              this.niceHaveSkills = response.data.job_post.could_haves
              this.description = response.data.job_post.description
              this.company = response.data.job_post.outsourcers_company
              this.job_post_id = job_post_id
              
            });
          }
        },
      },
      created(){
        this.getUserJobs();
        this.getInfoData();
        this.loadUser();
        this.getJobPost();             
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
    input {
      margin: 5px 0;
      width: 100%;
      padding: 10px;
      border: 1px solid #ccc;
      box-sizing: border-box;
      border-radius: 5px;
    }
    button {
      margin-top: 2.5rem;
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

    .option textarea{
      border-radius: 10px;
      width: 100%;
      height: 100%;
      margin-bottom: 15px;
      margin-top: 10px;
      padding: 12px 10px;
      box-sizing: border-box;
    }
  </style>
  
  