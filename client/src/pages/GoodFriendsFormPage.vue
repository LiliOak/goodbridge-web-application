<template>
  <body>
    <div class="container_for_content">
      <h1>GoodFriends Form</h1>

      <form @submit.prevent="submitForm">
        <div class="option">
          <label for="location">Choose your Location:</label>
          <multiselect class='multi' v-model="this.selectedLocation" :options="this.possibleLocations" :multiple="false" :close-on-select="true" placeholder="Choose your location" :allow-empty="false"></multiselect>
        </div>

        <div class="option">
            <label for="value">What sort of work do you do?</label>
            <multiselect class='multi' v-model="this.selectedWorkType" :options="this.workTypes" :multiple="false" :close-on-select="true" placeholder="Choose your work of interest" :allow-empty="false"></multiselect>
        </div>

        <div class="option">
          <label for="value">Choose your most important values:</label>
          <multiselect class='multi' min=2 max=6 v-model="this.selectedValues" :options="this.importantValues" :multiple="true" :close-on-select="false" placeholder="Choose your values" :allow-empty="false"></multiselect>
        </div>

        <button>Submit</button>
      </form>
    </div>
  </body>
</template>
  
<script>
  import Multiselect from 'vue-multiselect';
  import {GetUser, GetFreelancerAndOutsourcerIfExists} from '@/lib';
  import axios from 'axios'
  import Swal from 'sweetalert2'

  export default {
    components: { Multiselect },
    data(){
      return {
        importantValues: [],
        workTypes: [],
        selectedStatus:'',
        selectedLocation:'',
        selectedWorkType:'',
        selectedValues: [],
        possibleLocations: ['Europe', 'Asia', 'Africa', 'North America', 'South America',
                            'Australia', 'Oceania'],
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
              location: this.selectedLocation,
              work_type: this.selectedWorkType,
              values: this.selectedValues
            };
            if (formData.location === '' || formData.work_type === '' || formData.values.length === 0) {
              await Swal.fire({
                title: 'You will need to fill all fields in order to continue!',
                icon: 'warning',
                showCancelButton: false,
                confirmButtonColor: '#3085d6',
                confirmButtonText: 'Go back!'
              })
            }
            else {
              await Swal.fire({
              title: 'Please bear in mind that your profile details will be updated with the ones provided in the form. Would you like to continue?',
              icon: 'warning',
              showCancelButton: true,
              confirmButtonColor: '#3085d6',
              cancelButtonColor: '#d33',
              confirmButtonText: 'Yes, continue!'
            }).then((result) => {
              if (result.isConfirmed) {
                 axios.post("/api/goodfriends-match/", formData)
                  .then(() => {
                    this.$router.push('/matching-goodfriends')
                  })
                  .catch(error => {
                    console.log(error)
                  })
              }
              else { return false; }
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
              this.selectedLocation = user.location;
              this.selectedValues = user.values.split(", ");
          })
        },
        async getUserJobs(){
          await axios.get("api/get_user_jobs/").then(response => {
            this.workTypes = response.data;
          });
        },
        async getFreelancerAndOutsourcer(){
          await GetFreelancerAndOutsourcerIfExists(this.user_email).then(response => {
            this.isFreelancer = response.isFreelancer;
            if (this.isFreelancer === 1) {
              this.selectedWork = response.freelancer_work_types;
            }
          });
        }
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

