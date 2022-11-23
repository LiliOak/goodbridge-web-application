<template>
  <body class="hello">
  <div class="container">
      <h1 class="bolded">Connecting mission-driven professionals for the modern world of work.</h1>
      <button class="my-button-Login">Login</button>
      <button class="my-button-SignUp">Sign-Up</button>
  </div>
</body>
</template>

<script>
export default {
  name: 'HelloWorld',
  data() {
    return {
      msg: 'Welcome to Your Vue.js App',
    };
  },
};
</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>
.bolded{
  font-weight: bolder;
  font-size:xxx-large;
}
.container{
  height: 450px;
  border-width: 2px;
  width: 100%;
  display: flex;
  flex-direction: column;
  max-width: 1400px;
  margin: 100px auto;
  background: #F5EAE7;
  border-radius: 10px;
  align-items: center;
}
.my-button-Login{
  margin-top: 2rem;
    border-radius: 5px;
    border: 1px solid #000;
    padding: 10px 20px;
    background: #F9680A;
    font-size: 2em;
    cursor: pointer;
    width: 200px;
    height: 60px;
}
.my-button-SignUp{
    margin-bottom: 4rem;
    margin-top: 2rem;
    border-radius: 5px;
    border: 1px solid #000;
    padding: 10px 20px;
    background: #F9680A;
    font-size: 2em;
    cursor: pointer;
    width: 200px;
    height: 60px;
}

body {
  margin: 0px;
  padding: 0px;
}
.hello{
  display: flex;
  height: 1200px;
}
h1, h2 {
  font-weight: normal;
}
ul {
  list-style-type: none;
  padding: 0;
}
li {
  display: inline-block;
  margin: 0 10px;
}
a {
  color: #42b983;
}
</style>
