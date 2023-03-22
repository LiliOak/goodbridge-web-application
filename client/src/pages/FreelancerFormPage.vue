<template>
  <div class="container_for_content">
    <h1>Become a GoodWorks Freelancer</h1>

    <form @submit.prevent="submitForm">
      <label for="timeDifference">How many hours outside of your timezone are you willing to work?</label>
      <label id="time_diff_label">(Remember, a larger time allowance will increase your pool of potential matches)</label>
      <multiselect class='multi' v-model="selectedTimeDifference" :options="this.availableTimeDifferences" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Specify a time difference"></multiselect>

      <label for="location">Hourly rate/pay:</label>
      <multiselect class='multi' v-model="selectedPayRange" :options="this.availablePayRanges" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Choose your pay range"></multiselect>

      <label for="value">Type of freelance:</label>
      <multiselect class='multi' v-model="this.selectedFreelanceTypes" :options="this.availableFreelanceTypes" :multiple="true" :close-on-select="false" placeholder="Choose your types" @select="onSelect" @remove="onRemove"></multiselect>

      <label for="value">Choose your most important Skills:</label>
      <multiselect class='multi' v-model="this.skills" :options="this.availableSkills" :multiple="true" :close-on-select="false" placeholder="Choose your Skills"></multiselect>
      <button>Submit</button>
    </form>
  </div>
</template>
    
    <script>
    import Multiselect from 'vue-multiselect';
    import axios from 'axios';
    import {GetUser, GetFreelancerAndOutsourcerIfExists, EmptyFieldsAlert} from '@/lib';
  
    export default {
      components: { Multiselect },
      data(){
        return {
          availableTimeDifferences: ['My Timezone only', '01:00', '02:00', '03:00', '04:00', '05:00', '06:00', '07:00', '08:00', '09:00', '10:00', '11:00', '12:00', 'Any'],
          availablePayRanges: ['£10-£20', '£20-£30', '£30-£40', '£40-£50', '£50-£60', '£60-£70', '£70+'],
          selectedTimeDifference:'',
          selectedPayRange: '',
          availableFreelanceTypes: [],
          selectedFreelanceTypes: '',
          skills: [],
          availableSkills: [],
        }
      },
      methods: {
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
          skills: this.skills
        };

            if (formData.time_difference === '' || formData.pay_range === null || formData.freelanceTypes.length === 0 || formData.skills.length === 0){
              EmptyFieldsAlert();
            } else{
              axios.post("/api/goodworks-match/?type=freelancer", formData)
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
        await GetUser(this.user_email).then(response => {
            let user = response;
            this.selectedLocation = user.location;
            this.selectedValues = user.values;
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
    },
    async getFreelancerAndOutsourcer(){
      await GetFreelancerAndOutsourcerIfExists(this.user_email).then(response => {
        this.isFreelancer = response.isFreelancer;
        if (this.isFreelancer === 1) {
          this.selectedPayRange = response.freelancer.hourly_rate;
          this.selectedFreelanceTypes = response.freelancer.work_types;
          this.selectedTimeDifference = response.freelancer.time_diff_tolerance;
          this.selectedFreelanceTypes.forEach(freelanceType =>{
            this.onSelect(freelanceType);
          });
          this.skills = response.freelancer.skills;
        }
      });
    },
  },
  created(){
    this.getUserJobs();
    this.getInfoData();
    this.loadUser();
    this.getFreelancerAndOutsourcer();
  }
}
</script>

<style src="vue-multiselect/dist/vue-multiselect.css"></style>
<style scoped>
</style>

  