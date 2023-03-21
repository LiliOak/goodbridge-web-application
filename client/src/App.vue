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
    document.title = 'Goodbridge';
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
h1, h2 {
  font-weight: normal;
}
#time_diff_label {
  font-size: 0.85em;
}

.profile_picture {
  border-radius: 50%;
  border: 2px solid rgb(0, 0, 0);
  height: 250px;
  width: 250px;
}

.profile_picture_mini {
  border-radius: 50%;
  border: 2px solid rgb(0, 0, 0);
  height: 200px;
  width: 200px;
  align-self: center;
}

.container_for_content {
  height: 100%;
  margin: auto;
  margin-top: 30px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  background: #F5EAE7;
  border-radius: 10px;
  width: 50%;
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

#accept_button, #reject_button, #maybe_button{
  width: 25%;
  margin: 10px;
}

form {
  display: flex;
  flex-direction: column;
  align-items: self-start;
  align-self: center;
  width:100%;
  max-width:500px;}
form .multi, select {
  border-width: 1px;
  border-color: -internal-light-dark(rgb(118, 118, 118), rgb(133, 133, 133));
  border-image: initial;
  margin-top: 0.6rem;
  margin-bottom: 0.6rem;
  border-radius: 10px;
  color: dimgrey;
  margin-bottom: 30px;
}
form .multi input{
  min-width: 0px;
}
form select, input, textarea {
  border-radius: 5px;
  border: 1px solid lightgrey;
  width: 100%;
  margin-bottom: 30px;
  padding: 12px 10px;
  box-sizing: border-box;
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

@media only screen and (max-width: 1000px) {
  .container_for_content {
    width: 70%;
  }
}
@media only screen and (max-width: 600px) {
  .container_for_content {
    width: 80%;
  }
}

</style>

