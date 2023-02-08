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
          <label for="work">Choose your Work type:</label>
          <select v-model="selectedWork">
            <option disabled value="" id="work">Please select one</option>

            <option v-for="work_type in this.workTypes" v-bind:key="work_type">
              {{ work_type }}
            </option>

          </select><br>
        </div>

        <div class="option">
          <label for="value">Choose your most important values:</label>
          <multiselect max="5" class='multi' v-model="this.selectedValues" :options="this.importantValues" :multiple="true" :close-on-select="false" placeholder="Choose your values">
          </multiselect>
        </div>
        
        <button @click="submitForm">Submit</button>
      </form>
    </div>
  </template>
  
  <script>
  import Multiselect from 'vue-multiselect';
  import {GetUser, fixLocation} from '@/lib';
  import axios from 'axios'

  export default {
    components: { Multiselect },
    data(){
      return {
        importantValues: ['Feminism', 'Homelessness', 'LGBTQIA & Rights', 'Mental Health', 'Poverty eradication', 'Racial Justice', 'Refugee Rights'],
        workTypes: ['Admin Support', 'Animator', 'Education', 'Illustrator', 'Graphic', 'Photography', 'PR', 'Social Media Manager', 'Brand Specialist',
                     'Logo Design', 'SEO Professional', 'UX/UI Design', 'Web Design', 'Front End Developer', 'Videography', 'Video Editing', 'Visual', 'Mixed Media Art',
                    'Writing', 'Copywriting', 'Blogging'],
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
            if (localStorage.getItem("email")){
              email = localStorage.getItem("email")
            }

            const formData = {
              email: email,
              employmentStatus: this.selectedStatus,
              location: this.selectedLocation,
              workType: this.selectedWork,
              values: this.selectedValues
            };

             axios.post("/api/goodfriendsform/", formData)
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
            this.user_email = localStorage.getItem("email");
            GetUser(this.user_email).then(response => {
                let user = response;
                this.selectedLocation = fixLocation(user.location);
                let regex_pattern = /\[|\]|'/g;
                this.selectedValues = user.values.replaceAll(regex_pattern, '').split(", ");
            })
        },
    },
    created(){
      this.getInfoData();
      this.loadUser();
    }
  }
  </script>

  <style src="vue-multiselect/dist/vue-multiselect.css"></style>
  <style scoped>
  h1{
    padding-top: 3rem;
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
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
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

