<template>
  <AppHeader></AppHeader>
  <router-view />
  <AppFooter></AppFooter>
</template>

<script>

import AppHeader from './components/AppHeader';
import AppFooter from './components/AppFooter';

export default {
  name: 'App',
  components: {
    AppHeader,
    AppFooter,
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
</style>

