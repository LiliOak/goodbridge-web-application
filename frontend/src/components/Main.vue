<template>
  <body class="main">
  <div class="container-one">
      <h1 class="bolded">Connecting mission-driven professionals for the modern world of work.</h1>
      <div class="button-container">
        <button  class="my-button-Login"><router-link to='./Login'>Login</router-link></button>
      </div>
      <div class="button-container">
        <button class="my-button-SignUp"><router-link to='./Sign-Up'>Sign-Up</router-link></button>
      </div>
  </div>
  <div class="container">
    <h1 class="bolded">GoodBridge is more than Dating.</h1>
    <div class="row">
  <div class="column">
    <img src="../assets/Pictures/1.jpg" alt="" style="width:100%">
  </div>
  <div class="column">
    <img src="../assets/Pictures/2.jpg" alt="" style="width:100%">
  </div>

</div>

  </div>

  <div class="container">

  </div>

  </body>
</template>

<script>
export default {
  name: 'main',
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
  margin-top: 0;
  font-weight: bold;
  font-size:3vw;
}
.container-one{
  height: 30vw;
  width: 70%;
  margin-right: 10%;
  margin-left: 10%;
  margin-top: 30px;
  padding: 30px;

  display:flex;
  flex-direction: column;


  background: #F5EAE7;
  align-items: center;
}
.container{
  height: 40vw;
  width: 70%;
  margin-right: 10%;
  margin-left: 10%;
  margin-top: 30px;
  padding: 30px;

  display:flex;
  flex-direction: column;


  background: #F5EAE7;
  align-items: center;
}
.button-container{
  display: flex;
  align-content: center;
  justify-content: center;
}
.my-button-Login{
  text-align: center;
  margin-top: 1rem;
    border-radius: 5px;
    border: 1px solid #000;
    padding: 10px 20px;
    background: #F9680A;
    font-size: 1.5vw;
    cursor: pointer;
    width: 20vw;
    height: 4vw;
}
.my-button-SignUp{
    margin-bottom: 2rem;
    margin-top: 1rem;
    border-radius: 5px;
    border: 1px solid #000;
    padding: 10px 20px;
    background: #F9680A;
    font-size: 1.5vw;
    cursor: pointer;
    width: 20vw;
    height: 4vw;
}

body {
  margin: 0px;
  padding: 0px;
}
.main{
  display: flex;
  flex-direction: column;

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

/*Second div*/
.row {
  display: flex;
}

.column {
  flex: 33.33%;
  padding: 5px;
}
@media screen and (max-width: 500px) {
  .column {
    width: 100%;
  }
}


</style>
