<template>

  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h2>Login</h2>
          <h3>Or sign up here</h3>
        </div>
        <div class="row buttons-row">
          <div id="login" class="button">
            <div class='image'>
              <img src="../assets/icons/email.png" />
            </div>
            <p>Login with Email</p>
          </div>
          <div id="test" style="display: none">
            <div class="button-container">
              <form>
                <div class="mb-3 input-form">
                  <input type="email" class="form-control" id="exampleInputEmail1" aria-describedby="emailHelp" placeholder="Email address">
                </div>
                <div class="mb-3 input-form">
                  <input type="password" class="form-control" id="exampleInputPassword1" placeholder="Password">
                </div>
                <button type="submit" class="btn btn-primary" id="submit-button">Submit</button>
              </form>
            </div>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/google.png" />
            </div>
            <p>Login using Google</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/apple.png" />
            </div>
            <p>Login using Apple</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/facebook.png" />
            </div>
            <p>Login using Facebook</p>
          </div>
        </div>
      </div>
    </div>
  </body>
</template>

<script setup>
import GoBackButton from '@/components/GoBackButton';
import $ from "jquery";
$(document).ready(function() {
  $("#login").click(function () {
    $("#test").slideToggle();
  });
});
</script>


<style scoped>
.input-form{
  margin: 20px;
}

.button-container{
  display: flex;
  margin: 0 auto;
  width: 80%;
  height: 100%;
  background: lightblue;
  border-radius: 10px;
  margin-top: 20px;
  justify-content: center;
}

input {
  border-radius: 10px;
  width: 250px;
  height: 30px;
  text-align: center;
}

#submit-button{
  justify-content: center;
  padding-top: 5px;
  display: flex;
  margin: auto;
  margin-bottom: 20px;
  width: 80px;
  height: 30px;
  background: #F9680A;
  border-radius: 10px;
  border: none;
  color: white;
}

h2 {
  margin-top: 20px;
}

.button {
  display: flex;
  margin: 0 auto;
  width: 290px;
  height: 50px;
  background: #F9680A;
  border-radius: 10px;
  margin-top: 20px;
  justify-content: left;
}

.image {
  width: 30px;
  height: 100%;
  display: flex;
  align-items: center;
  margin: 0 15px;

}

img {
max-width: 100%;
max-height: 100%;

}
.button>p {
  font-size: 20px;
  position: relative;
  bottom: 7px;
  margin-left: 5px;
  color: white;
}

.top-row {
  margin-bottom: 70px;
}

.container {
  background: #F5EAE7;
  height: 500px;
  width: 40%;
  margin: 0 auto;
  border-radius: 10px;
  padding-top: 15px;
}
</style>
