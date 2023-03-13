<template>
  <body>
    <!-- <div class="row top-row">
      <GoBackButton />
    </div> -->
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h1>Sign Up</h1>
        </div>
        <form @submit.prevent="submitForm">
          <label for="email">Email:</label>
          <input type="email" id="email" name="email" v-model="email"><br><br>
          
          <label for="password1">Password:</label>
          <input type="password" id="password1" name="password1" v-model="password"><br><br>

          <label for="password2">Confirm Password:</label>
          <input type="password" id="password2" name="password2" v-model="password2"><br><br>

          <div id="errors">
              <li v-for="error in errors" v-bind:key="error">
                {{ error }}
              </li>
          </div>

          <input type="submit" value="Sign Up">
        </form>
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
  export default {
    name: 'SignUp',
    data() {
      return {
        email: '',
        password: '',
        password2: '',
        errors: {},
      }
    },
    watch: {
      email: {
        handler() {
          sessionStorage.setItem('email',this.email)
        },
        deep: true
      }
    },
    methods: {
      async submitForm() {
        axios.defaults.headers.common['Authorization'] = ''
        sessionStorage.removeItem("access")
        sessionStorage.removeItem("refresh")
        const formData = {
          email: this.email,
          password: this.password,
          password2: this.password2,
        }
        axios.post("/api/register/", formData)
            .then(() => {
              this.logIn()
            })
            .catch(error => {
              this.errors = error.response.data.email ? error.response.data.email : error.response.data.non_field_errors;
              Object.keys(this.errors).forEach(key => {
                let value = this.errors[key];
                value = value ? value[0].toUpperCase() + value.slice(1) : "";
                this.errors[key] = value;
              })
              this.clear()
            })
      },
      clear() {
        this.email = ''
        this.password = ''
        this.password2 = ''
      },
      async logIn() {
        axios.defaults.headers.common['Authorization'] = ''
        sessionStorage.removeItem("access")

        const formData = {
            email: this.email,
            password: this.password,
          }

        await Login(formData, '/info', false)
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
#errors{
  display: inline-block;
  text-align: left;
}
.button>p {
  font-size: 20px;
  position: relative;
  bottom: 7px;
  margin-left: 5px;
  color: white;
}

.top-row {
  margin-bottom: 70px;
}

/*
 .container {
  position: relative;
  height: 60%;
  width: 40%;
  margin: 3rem auto 5rem;
  padding: 3rem 0;
  background-color: #F5EAE7;
  font-size: 1rem;
  border-radius: 20px;
  text-align: center;
} 

*/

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
  }

  input[type="email"],
  input[type="password"],
  input[type="submit"] {
    width: 80%;
    margin-bottom: 2rem;
  }
  input[type="submit"]{
    width: 40%;
    height: 3.5vw;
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
  font-size: 1.5vw;
  cursor: pointer;
  width: 50%;
  height: 3.5vw;
  border-radius: 10px;
  border: none;
  color: white;
}

</style>
