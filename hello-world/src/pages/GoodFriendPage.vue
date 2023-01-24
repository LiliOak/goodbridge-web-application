<template>
  <h1>GoodFriends Form</h1>
    <div class="container">  
      <form>
        <div>
          <label for="name">First Name:</label>
          <input type="text" v-model="firstname" placeholder="Firstname" />
        </div>
        <div>
          <label for="name">Surname:</label>
          <input type="text" v-model="surname" placeholder="Surname" />
        </div>
        <div>
          <label for="email">E-mail Address:</label>
          <input type="email" v-model="email" placeholder="Email" />
        </div>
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
          <label for="value">Choose your most important value:</label>
          <select v-model="selectedValue">
            <option disabled value="" id="value">Please select one</option>
            <option>Feminism</option>
            <option>Homelessness</option>
            <option>LGBTQIA & Rights</option>
            <option>Mental Health</option>
            <option>Poverty eradication</option>
            <option>Racial Justice</option>
            <option>Refugee Rights</option>
          </select><br>
        </div>
        
        <button @click="submitForm">Submit</button>
      </form>
    </div>
  </template>
  
  <script>
  export default {
    data(){
      return {
        firstname: '',
        surname:'',
        email: '',
        selectedStatus:'',
        selectedLocation:'',
        selectedWork:'',
        selectedValue: ''
      }
    },
    methods: {
      submitForm() {
        // do something here
      }
    }
  }
  </script>
  <style scoped>
  form {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    width: 350px;
    padding: 10px;
    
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
    width: 20vw;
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

