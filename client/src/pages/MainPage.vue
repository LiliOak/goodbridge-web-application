<template>

  <body class="main">
    <div class="container-one">
      <h1 class="bolded">Connecting mission-driven professionals for the modern world of work.</h1>
      <div class="button-container">
        <router-link to='/login'>
          <button class="my-button-Login">
            Login
          </button>
        </router-link>
      </div>
      <div class="button-container">
        <router-link to='/signup'>
          <button class="my-button-SignUp">
            Sign-Up
          </button>
        </router-link>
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
  name: 'MainPage',
  props: ['forceRerender'],
  created() {
    this.forceRerender()
  }
};
</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>
.bolded {
  margin-top: 0;
  font-weight: bold;
  font-size: 3vw;
}

.container-one {
  height: 30vw;
  width: 70%;
  margin-right: 10%;
  margin-left: 10%;
  margin-top: 30px;
  padding: 30px;

  display: flex;
  flex-direction: column;


  background: #F5EAE7;
  align-items: center;
}

.container {
  height: 40vw;
  width: 70%;
  margin-right: 10%;
  margin-left: 10%;
  margin-top: 30px;
  padding: 30px;

  display: flex;
  flex-direction: column;


  background: #F5EAE7;
  align-items: center;
}

.button-container {
  display: flex;
  align-content: center;
  justify-content: center;
}

.my-button-Login {
  text-align: center;
  margin-top: 1rem;
  border-radius: 10px;
  border: none;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 20vw;
  height: 4vw;
  color: white;
}

.my-button-SignUp {
  margin-bottom: 2rem;
  margin-top: 1rem;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 20vw;
  height: 4vw;
  border-radius: 10px;
  border: none;
  color: white;
}

body {
  margin: 0px;
  padding: 0px;
}

.main {
  display: flex;
  flex-direction: column;

}

h1,
h2 {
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
  text-decoration: none;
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
