<template>
      <div class="container_for_content">
          <h2>Login</h2>
          <h3>Or sign up <a href="/signup" style="text-decoration: none;">here</a></h3>

          <button>
            <img class='image' src="../assets/icons/google.png" />
            <p class="login">Google!</p>
          </button>

          <button>
            <img class='image' src="../assets/icons/apple.png" />
            <p class="login">Apple!</p>
          </button>

          <button>
            <img class='image' src="../assets/icons/facebook.png" />
            <p class="login">Facebook!</p>
          </button>

          <router-link to="/login/email" class="center" style="bottom: 4px;">
            <button to="/login/email">
              <img class='image' src="../assets/icons/email.png" />
              Email!
            </button>
          </router-link>
        </div>
</template>

<style scoped>
.center{
  align-self:center;
  text-decoration: none;
}

button {
  display: flex;
  margin: auto;
  height: 50px;
  background: #F9680A;
  border-radius: 10px;
  margin-top: 20px;
}


.image {
  width: 25px;
  height: 100%;
  display: flex;
  align-items: center;
  margin: 0 15px;
}



.login {
  margin: auto;
  margin-left: 5px;
  font-size: 20px;
  position: relative;
  color: white;
  text-decoration: none;
}

@media screen and (max-width: 768px) {


  .image {
    margin: 0 10px;
  }

  .login {
    font-size: 16px;
    bottom: 4px;
  }
}
</style>
