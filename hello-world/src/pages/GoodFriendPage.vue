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
          <select v-model="selectedStatus" class="selection-tab1">
            <option disabled value="" id="currentEmployment">Please select one</option>
            <option>Freelance</option>
            <option>Self Employed</option>
            <option>Working for a Company</option>
            <option>Unemployed</option>
          </select><br>
        </div>
        
        <input type="tel" v-model="phone" placeholder="Phone" />
        <input type="text" v-model="name" placeholder="Name" />
        <input type="email" v-model="email" placeholder="Email" />
        <input type="tel" v-model="phone" placeholder="Phone" />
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
        phone: ''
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
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 100%;
    max-width: 400px;
  }
  .selection-tab1{
    height: 1rem;
    
  }
  
</style>

