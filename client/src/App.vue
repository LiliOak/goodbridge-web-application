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
            console.log(response)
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
  }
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
</style>

