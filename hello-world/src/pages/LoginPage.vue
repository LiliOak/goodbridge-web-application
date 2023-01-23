<template>
  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h2>Login</h2>
          <h3>Or sign up <a href="/signup">here</a></h3>
        </div>
        <div class="row buttons-row">
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/google.png" />
            </div>
            <p>Login using Google!</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/apple.png" />
            </div>
            <p>Login using Apple!</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/facebook.png" />
            </div>
            <p>Login using Facebook!</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/email.png" />
            </div>
            <p><router-link to="/login/email">Login with Email</router-link></p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/email.png" />
            </div>
            <p><router-link to="/users">Users</router-link></p>
          </div>
        </div>
      </div>
    </div>
  </body>
</template>

<script setup>
import GoBackButton from '@/components/GoBackButton';
</script>


<style scoped>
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
  width: 330px;
  margin: 0 auto;
  border-radius: 10px;
  padding-top: 15px;
}
</style>
