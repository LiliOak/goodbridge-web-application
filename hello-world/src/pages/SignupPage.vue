<template>

  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h3>Sign Up</h3>
        </div>
        <form>
          <label for="email">Email:</label>
          <input type="email" id="email" name="email"><br><br>
          
          <label for="password1">Password:</label>
          <input type="password" id="password1" name="password1"><br><br>

          <label for="password2">Confirm Password:</label>
          <input type="password" id="password2" name="password2"><br><br>

          <input type="submit" value="Sign Up">
        </form>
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
  width: 200px;
  height: 50px;
  background: #F9680A;
  border-radius: 10px;
  margin-top: 25px;
  justify-content: center;
}

.button:first-child {
  margin-top: 50px;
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
  padding: 15px 20px;
}

label {
  font-weight: bold;
  margin-right: 10px;
}

input[type="email"],
input[type="password"] {
  padding: 10px;
  margin-bottom: 20px;
  width: 200px;
  border-radius: 5px;
  border: 1px solid gray;
}

input[type="submit"] {
  background-color: blue;
  color: white;
  padding: 10px 20px;
  border-radius: 5px;
  border: none;
  cursor: pointer;
}
</style>
