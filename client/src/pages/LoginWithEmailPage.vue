<template>
  <div class="container_for_content">
    <h1>Login</h1>

    <form @submit.prevent="submitForm">
      <label for="email">Email:</label>
      <input type="email" id="email" name="email" v-model="email">

      <label for="password1">Password:</label>
      <input type="password" id="password1" name="password1" v-model="password">

      <button>Login</button>
      <br><br>
      <div id="errors">
        <li v-for="error in errors" v-bind:key="error">
          {{ error }}
        </li>
      </div>
    </form>        
  </div>

</template>


<script>
import axios from "axios";
import {Login, EmptyFieldsAlert} from "@/lib";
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
        if (formData.email === '' || formData.password === ''){
          EmptyFieldsAlert();
        }

      var isFilledUserInfo = await CheckUserInformation(this.email)
      this.errors = [await Login(formData, '/landing', isFilledUserInfo)]
    }
  }
}
</script>

<style scoped>
  #errors {
    display: inline-block;
    text-align: left;
  }
</style>
