<template>
  <div class="container_for_content">
    <form @submit.prevent="submitForm" >
      <h1>Sign Up</h1>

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
</template>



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


</style>
