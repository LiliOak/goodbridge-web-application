<template>
  <AppHeader :key="headerKey"></AppHeader>
  <router-view :forceRerender="forceRerender" />
  <AppFooter></AppFooter>
  <br> <br> <br> <br> <br>
</template>

<script>

import AppHeader from './components/AppHeader';
import AppFooter from './components/AppFooter';
import axios from "axios";

export default {
  name: 'App',
  data() {
    return {
      headerKey: 0,
    }
  },
  components: {
    AppHeader,
    AppFooter,
  },
  beforeCreate() {
    this.$store.commit("initializeStore")
    const access = this.$store.state.access
    if (access) {
      axios.defaults.headers.common['Authorization'] = "JWT " + access
    }
    else {
      axios.defaults.headers.common['Authorization'] = ''
    }
  },
  mounted() {
    setInterval(() => {
      this.getAccess()
    }, 50000)
  },
  methods: {
    getAccess() {
      if (!sessionStorage.getItem("access")) return;

      const accessData = {
        refresh: this.$store.state.refresh
      }
      axios.post("/api/login/refresh/", accessData)
          .then(response => {
            const access = response.data.access
            sessionStorage.setItem("access", access)
            this.$store.commit('setAccess', access)
          })
          .catch(error => {
            console.log(error)
          })
    },
    forceRerender() {
      this.headerKey += 1;
    }
  },
};
</script>

<style>

body {
  margin: 0px;
  padding: 0px;
  min-height: 100%;
  background-color: #BAE4F3;
  font-family: 'Avenir', Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
}

a:visited {
  text-decoration: none;
}

router-link {
  text-decoration: none;
}

.profile_picture {
  border-radius: 50%;
  border: 2px solid rgb(0, 0, 0);
  height: 250px;
  width: 250px;
}

.container_for_content {
  height: 100%;
  width: 50%;
  margin: auto;
  margin-top: 30px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  background: #F5EAE7;
  border-radius: 10px;
}
.container_for_content td{
  padding-bottom: 15px;
}
.container_for_content .label{
  font-weight: bold;
  padding-right: 1em;
}
.container_for_content img {align-self: center;}
.container_for_content button {align-self: center;}
.container_for_content .mini_box{
  border-radius: 10px;
  padding: 20px 20px;
  border: 2px solid gray;
  align-self: center;
}


h1, h2 {
  font-weight: normal;
}

input[type="email"],
input[type="password"],
input[type="submit"] {
  padding: 10px;
  margin-bottom: 20px;
  width: 40%;
  border-radius: 5px;
  border: 1px solid gray;
}

input[type="submit"] {
  background: #F9680A;
  font-size: 1.5rem;
  color: white;
}

button {
  margin-top: 1.5rem;
  margin-bottom: 1.5rem;
  width: 260px;
  padding: 13px;
  background-color: #F9680A;
  border: none;
  color: #fff;
  font-size: 16px;
  cursor: pointer;
  border-radius: 10px;
}

form .multi {
  min-width: 60%;
  border-width: 1px;
  border-color: -internal-light-dark(rgb(118, 118, 118), rgb(133, 133, 133));
  border-image: initial;
  margin-top: 0.6rem;
  margin-bottom: 0.6rem;
  border-radius: 10px;
}
form {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  align-self: center;
  width: 70%;
  align-self: center;
}

form input {
  margin: 5px 0;
  min-width: 60%;
  padding: 10px;
  border: 1px solid lightgrey;
  box-sizing: border-box;
  border-radius: 5px;
}

form input[type="submit"] {
  margin-top: 1.5rem;
  margin-bottom: 1.5rem;
  width: 260px;
  padding: 13px;
  background-color: #F9680A;
  border: none;
  color: #fff;
  font-size: 16px;
  cursor: pointer;
  border-radius: 10px;
}

form textarea{
  border-radius: 5px;
  border: 1px solid lightgrey;
  min-width: 60%;
  height: 100%;
  margin-bottom: 15px;
  margin-top: 10px;
  padding: 12px 10px;
  box-sizing: border-box;
  align-self: center;
}

form select {
  padding: 10px;
  margin-bottom: 20px;
  min-width: 60%;
  border-radius: 5px;
  border: 1px solid lightgrey;
  color: dimgrey;
}



td{
  padding-bottom: 15px;
}
.label{
  font-weight: bold;
  padding-right: 1em;
}

.slideshow-container img{
  object-fit: cover;
  width: 100%;
  height: 100%;
  border-radius: 20px;
}

.slideshow-container{
  position: relative;
  padding: 2rem 0;
  height: 50%;
  width: 80%;
  margin-left: auto;
  margin-right: auto;
  align-content: center;
}

@media (max-width: 1000px) {
  form {
    width: 100%;
  }
  .container_for_content {
    width: 70%;
  }
}
.option{
  text-align: center;
  margin: 1rem;
  width: 100%;
}

</style>

