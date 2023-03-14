<template>
  <h1>GoodFriends Form</h1>
    <div class="container">  
      <form>

        <div class="option">
          <label for="location">Choose your Location:</label>
          <select v-model="selectedLocation">
            <option disabled value="" id="location">Please select one</option>
            <option v-for="loc in this.possibleLocations" v-bind:key="loc">
              {{ loc }}
            </option>
          </select><br>
        </div>

        <div class="option">
            <label for="value">What sort of work do you do?</label>
            <multiselect class='multi' min="1" max="6" v-model="this.selectedWork" :options="this.workTypes" :multiple="true" :close-on-select="false" placeholder="Choose your types" :allow-empty="false"></multiselect>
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
  import {GetUser, GetFreelancerAndOutsourcerIfExists} from '@/lib';
  import axios from 'axios'

  export default {
    components: { Multiselect },
    data(){
      return {
        importantValues: [],
        workTypes: [],
        selectedStatus:'',
        selectedLocation:'',
        selectedWork:'',
        selectedValues: '',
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
              work_type: this.selectedWork,
              values: this.selectedValues
            };

             axios.post("/api/goodfriendsform/", formData)
              .then(() => {
                this.$router.push('/my-profile')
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
  h1{
    padding-top: 1rem;
 
  }
  .multi {
    min-width: 280px;
    border-width: 1px;
    border-color: -internal-light-dark(rgb(118, 118, 118), rgb(133, 133, 133));
    border-image: initial;
    border-radius: 10px;
    margin-top: 0.6rem;
    margin-bottom: 0.6rem;

  }
  
  form {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    width: 350px;
    padding: 10px; 
    height: 500px;
    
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
      margin-top: auto;
    }
  }
  .container {
    background: #F5EAE7;
    position: absolute;
    display: flex;
    top: 42%;
    left: 50%;
    transform: translate(-50%, -35%);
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
  .option select {
    border-radius: 10px;
  }
  
</style>

