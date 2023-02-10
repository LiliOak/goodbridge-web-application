<template>
  <h1>GoodFriends Form</h1>
    <div class="container">  
      <form>
        
        <div>
          <label for="currentEmployment">Choose your Employment Status:</label>
          <select v-model="selectedStatus">
            <option disabled value="" id="currentEmployment">Please select one</option>
            <option>Freelance</option>
            <option>Self Employed</option>
            <option>Working for a Company</option>
            <option>Unemployed</option>
          </select><br>
        </div>

        <div>
          <label for="location">Choose your Location:</label>
          <select v-model="selectedLocation">
            <option disabled value="" id="location">Please select one</option>
            <option>Europe</option>
            <option>Asia</option>
            <option>Africa</option>
            <option>North America</option>
            <option>South America</option>
            <option>Australia</option>
            <option>Oceania</option>
          </select><br>
        </div>
        <div>
          <label for="work">Choose your Work type:</label>
          <select v-model="selectedWork">
            <option disabled value="" id="work">Please select one</option>
            <option>Admin Support</option>
            <option>Animation</option>
            <option>Education</option>
            <option>Illustrator</option>
            <option>Graphic</option>
            <option>Photography</option>
            <option>PR</option>
            <option>Social Media Manager</option>
            <option>Brand Specialist</option>
            <option>Logo Design</option>
            <option>SEO Professional</option>
            <option>UX/UI Design</option>
            <option>Web Design</option>
            <option>Front End Developer</option>
            <option>Videography</option>
            <option>Video Editing</option>
            <option>Visual</option>
            <option>Mixed Media Art</option>
            <option>Writting</option>
            <option>Copywriting</option>
            <option>Blogging</option>
          </select><br>
        </div>
        <div>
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
  import axios from 'axios'

  export default {
    components: { Multiselect },
    data(){
      return {
        importantValues: ['Feminism', 'Homelessness', 'LGBTQIA & Rights', 'Mental Health', 'Poverty eradication', 'Racial Justice', 'Refugee Rights'],
        selectedStatus:'',
        selectedLocation:'',
        selectedWork:'',
        selectedValues: ''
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
    border-style: solid;
    border-color: -internal-light-dark(rgb(118, 118, 118), rgb(133, 133, 133));
    border-image: initial;
    border-radius: 0px;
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

  
</style>

