<template>
  <AppHeader :key="headerKey"></AppHeader>
  <router-view :forceRerender="forceRerender" />
  <AppFooter></AppFooter>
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
      if (!localStorage.getItem("access")) return;

      const accessData = {
        refresh: this.$store.state.refresh
      }
      axios.post("/api/login/refresh/", accessData)
          .then(response => {
            const access = response.data.access
            localStorage.setItem("access", access)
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
  height: 100%;
  background-color: #BAE4F3;
  font-family: 'Avenir', Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 0px;
}

a:visited {
  text-decoration: none;
}


router-link {
  text-decoration: none;
}

.container_for_content {
  height: 100%;
  width: 70%;
  margin-right: 10%;
  margin-left: 10%;
  margin-top: 30px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  background: #F5EAE7;
  border-radius: 10px;
}

.button_for_buttoning {
  text-align: center;
  margin: 1vw;
  border-radius: 10px;
  border: none;
  padding: 10px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 20vw;
  height: 4vw;
  color: white;
}
</style>

