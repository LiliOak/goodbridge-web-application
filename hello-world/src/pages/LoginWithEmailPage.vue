<template>
  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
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

            <input type="submit" value="Login">
          </form>
          
        </div>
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
  name: 'LogIn',
  data() {
    return {
      email: '',
      password: ''
    }
  },
  methods: {
    async submitForm() {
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
            this.$store.commit('setAuth', true)

            axios.defaults.headers.common['Authorization'] = "JWT " + access
            localStorage.setItem("access", access)
            localStorage.setItem("refresh", refresh)
            localStorage.setItem("email", this.email)

            this.$router.push("/landing_page")
          })
          .catch(() => {
            console.log("Just an error")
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
  width: 500px;
  height: 250px;
  background: #F9680A;
  border-radius: 10px;
  margin-top: 20px;
  justify-content: left;
}

.image {
  width: 30px;
  height: 100%;
  display: flex;
  align-items: center;
  margin: 0 15px;

}

img {
max-width: 100%;
max-height: 100%;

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
  padding-top: 15px;
}

label {
  font-weight: bold;
  margin-right: 10px;
}

input[type="email"],
input[type="password"] {
  padding: 10px;
  margin-bottom: 20px;
  width: 150px;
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
