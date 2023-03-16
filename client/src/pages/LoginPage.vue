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

          <button>
            <img class='image' src="../assets/icons/email.png" />
            <router-link to="/login/email" class="login" style="bottom: 4px;">Email!</router-link>
          </button>
        </div>
</template>

<style scoped>


button {
  display: flex;
  margin: auto;
  width: 290px;
  height: 50px;
  background: #F9680A;
  border-radius: 10px;
  margin-top: 20px;
  justify-content: center;
}


.image {
  width: 25px;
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
