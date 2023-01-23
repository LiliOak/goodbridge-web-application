<template>
  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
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

          <div>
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

<script setup>
import GoBackButton from '@/components/GoBackButton';
</script>

<script>
  import axios from "axios";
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
          localStorage.setItem('email',this.email)
        },
        deep: true
      }
    },
    methods: {
      async submitForm() {
        axios.defaults.headers.common['Authorization'] = ''
        localStorage.removeItem("access")
        localStorage.removeItem("refresh")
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
              this.errors = error.response.data.non_field_errors
              this.clear()
              console.log(this.errors)
            })
      },
      clear() {
        this.email = ''
        this.password = ''
        this.password2 = ''
      },
      async logIn() {
        axios.defaults.headers.common['Authorization'] = ''
        localStorage.removeItem("access")
        localStorage.setItem("isAuthenticated", JSON.parse('false'))

        const formData = {
            email: this.email,
            password: this.password,
          }

        await axios.post("api/login/", formData)
            .then(response => {
              const access = response.data.access
              const refresh = response.data.refresh
              if (access !== '') {
                localStorage.setItem("isAuthenticated", JSON.parse('true'))
              }

              this.$store.commit('setAccess', access)
              this.$store.commit('setRefresh', refresh)

              axios.defaults.headers.common['Authorization'] = "JWT " + access
              localStorage.setItem("access", access)
              localStorage.setItem("refresh", refresh)

              this.$router.push("/info")
            })
            .catch(error => {
              console.log(error)
            })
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


.button {
  display: flex;
  margin: 0 auto;
  width: 200px;
  height: 50px;
  background: #F9680A;
  border-radius: 10px;
  margin-top: 25px;
  justify-content: center;
}

.button:first-child {
  margin-top: 50px;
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

.container {
  background: #F5EAE7;
  height: 500px;
  width: 500px;
  margin: 0 auto;
  border-radius: 10px;
  padding: 15px 20px;
}

label {
  font-weight: bold;
  margin-right: 10px;
}

input[type="email"],
input[type="password"] {
  padding: 10px;
  margin-bottom: 20px;
  width: 200px;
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
  width: 15vw;
  height: 3.5vw;
  border-radius: 10px;
  border: none;
  color: white;
}
</style>
