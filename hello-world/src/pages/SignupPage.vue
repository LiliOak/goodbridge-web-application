<template>

  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
    <div class="row">
      <div class="container">
        <div class="row text-row">
          <h3>Are you here to meet like minded people (GoodFriends) or to find work (GoodWorks)?</h3>
        </div>
        <div class="row buttons-row">
          <div class="button">
            <p>GoodFriends</p>
          </div>
          <div class="button">
            <p>GoodWorks</p>
          </div>
          <div class="button">
            <p>Both</p>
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
</style>
