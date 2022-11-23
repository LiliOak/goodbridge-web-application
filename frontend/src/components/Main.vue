<template>
  <body class="main">
  <div class="container">
      <h1 class="bolded">Connecting mission-driven professionals for the modern world of work.</h1>
      <button class="my-button-Login">Login</button>
      <button class="my-button-SignUp">Sign-Up</button>
    </div>
</body>
</template>

<script>
export default {
  name: 'Main',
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
  height: 430px;
  width: 70%;
  margin-right: 15%;
  margin-left: 15%;
  margin-top: 30px;
  padding: 30px;

  display:flex;
  flex-direction: column;

  background: #F5EAE7;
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
.main{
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
