<template>
  <body>
    <!-- <div class="row top-row">
      <GoBackButton />
    </div> -->
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h2>Login</h2>
          <h3>Or sign up <a href="/signup" style="text-decoration: none;">here</a></h3>
        </div>
        <div class="row buttons-row">
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/google.png" />
            </div>
            <p class="login">Login using Google!</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/apple.png" />
            </div>
            <p class="login">Login using Apple!</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/facebook.png" />
            </div>
            <p class="login">Login using Facebook!</p>
          </div>
          <div class="button">
            <div class='image'>
              <img src="../assets/icons/email.png" />
            </div>
            <p><router-link to="/login/email" class="login" style="bottom: 4px;">Login with Email!</router-link></p>
          </div>
        </div>
      </div>
    </div>
  </body>
</template>

<!-- <script setup>
import GoBackButton from '@/components/GoBackButton';
</script> -->


<style scoped>

.container {
  background: #F5EAE7;
  max-width: 40%;
  margin: 8rem auto 0;
  border-radius: 10px;
  padding: 15px;
  padding-bottom: 8rem;
  margin-top: 10rem;
}

h2 {
  font-size: 28px;
  margin-top: 20px;
}

h3 {
  font-size: 20px;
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

.login {
  font-size: 20px;
  position: relative;
  bottom: 7px;
  margin-left: 5px;
  color: white;
  text-decoration: none;
}

@media screen and (max-width: 768px) {
  .container {
    max-width: 80%;
    margin-top: 8rem;
  }

  h2 {
    font-size: 24px;
  }

  h3 {
    font-size: 18px;
  }

  .button {
    width: 100%;
    margin-top: 10px;
  }

  .image {
    margin: 0 10px;
  }

  .login {
    font-size: 16px;
    bottom: 4px;
  }
}



/* h2 {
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

.login{
  font-size: 20px;
  position: relative;
  bottom: 7px;
  margin-left: 5px;
  color: white;
  text-decoration: none;
}

.top-row {
  margin-bottom: 70px;
}

.container {

  background: #F5EAE7;
  height: 550px;
  width: 330px;
  margin: 0 auto;
  border-radius: 10px;
  padding-top: 15px;
  margin-top: 5rem;
} */
</style>
