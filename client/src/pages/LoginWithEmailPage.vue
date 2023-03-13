<template>
  <body>
    <!-- <div class="row top-row">
      <GoBackButton />
    </div> -->
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h1>Login</h1>
        </div>
        <div class="row buttons-row">
          <form @submit.prevent="submitForm">
            <label for="email">Email:</label>
            <input type="email" id="email" name="email" v-model="email"><br><br>
            
            <label for="password1">Password:</label>
            <input type="password" id="password1" name="password1" v-model="password"><br><br>

            <div id="errors">
              <li v-for="error in errors" v-bind:key="error">
                {{ error }}
              </li>
            </div>

            <input type="submit" value="Login">
          </form>
          
        </div>
      </div>
    </div>
  </body>
</template>

<!-- <script setup>
import GoBackButton from '@/components/GoBackButton';
</script> -->
<script>
import axios from "axios";
import {Login} from "@/lib";
import {CheckUserInformation} from "@/lib";

export default {
  name: 'LogIn',
  data() {
    return {
      email: '',
      password: '',
      errors: {}
    }
  },
  methods: {
    async submitForm() {
      axios.defaults.headers.common['Authorization'] = ''
      sessionStorage.removeItem("access")
      sessionStorage.setItem("isAuthenticated", JSON.parse('false'))

      const formData = {
          email: this.email,
          password: this.password,
        }

      var isFilledUserInfo = await CheckUserInformation(this.email)
      this.errors = [await Login(formData, '/landing', isFilledUserInfo)]
    }
  }
}
</script>

<style scoped>
h2 {
  margin-top: 20px;
}
label{
  display: inline-block;
  float: left;
  clear: left;
  width: 250px;
  text-align: center;
}
input{
  display: inline-block;
  
}
#errors {
  display: inline-block;
  text-align: left;
}
img {
max-width: 100%;
max-height: 100%;

}
label {
  font-weight: bold;
  margin-right: 10px;
}



.container {
  position: relative;
  height: 60%;
  width: 43%;
  margin: 3rem auto;
  padding: 3rem 0;
  background-color: #F5EAE7;
  font-size: 1rem;
  border-radius: 20px;
  text-align: center;
  margin-top: 8rem;
  
}

@media screen and (max-width: 768px) {
  .container {
    width: 70%;
    margin: 3rem auto;
    margin-top: 8rem;
  }

  input[type="email"],
  input[type="password"] {
    width: 80%;
    margin-bottom: 2rem;
  }
  input[type="submit"] {
    width: 80%; 
    font-size: 2vw; 
    height: 5.5vh;
    padding-bottom: 1.5rem;
    
    
  }

}
@media screen and (max-width: 480px) {
  input[type="submit"] {
    font-size: 1.5vw; 

    
  }
  .container{
    margin-top: 8rem;
  }
}


label {
  font-weight: bold;
  margin-right: 10px;
}

input[type="email"],
input[type="password"] {
  padding: 10px;
  margin-bottom: 20px;
  width: 40%;
  border-radius: 5px;
  border: 1px solid gray;
}

input[type="submit"] {
  margin-bottom: 2rem;
  margin-top: 1rem;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 2vw; /* use vw units to make the font size responsive */
  cursor: pointer;
  width: 50%; /* set the initial width of the button */
  height: 3.5vw;
  border-radius: 10px;
  border: none;
  color: white;
}
</style>
