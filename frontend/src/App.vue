<template>
  <div id="app">
    <App-Header></App-Header>
    <router-view/>

    <App-Footer></App-Footer>
  </div>
</template>

<script>

import AppHeader from './components/AppHeader';
import AppFooter from './components/AppFooter';

export default {
  components: {
    AppHeader,
    AppFooter,
    name: 'App',
  },

};
</script>

<style>
#app {
  background-color: #BAE4F3;
  font-family: 'Avenir', Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 0px;
}
body {
  margin: 0px;
  padding: 0px;
}
</style>
