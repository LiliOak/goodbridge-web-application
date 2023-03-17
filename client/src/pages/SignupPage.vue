<template>
  <div class="container_for_content">
    <h1>Sign Up</h1>

    <form @submit.prevent="submitForm" >
      <label for="email">Email:</label>
      <input type="email" id="email" name="email" v-model="email">

      <label for="password1">Password:</label>
      <input type="password" id="password1" name="password1" v-model="password">

      <label for="password2">Confirm Password:</label>
      <input type="password" id="password2" name="password2" v-model="password2">

      <button>Sign Up</button>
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
  import Swal from 'sweetalert2';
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
        if (formData.email === '' || formData.password === '' || formData.password2 === '') {
          EmptyFieldsAlert();
        } else if (formData.password !== formData.password2){
          await Swal.fire({
            title: 'The passwords do not match',
            showCancelButton: false,
            confirmButtonColor: '#2EAD84',
            confirmButtonText: 'Go back!'
          })
        } else{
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
        }


        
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
  #errors{
    display: inline-block;
    text-align: left;
  }

</style>
