<template lang="html">
  <div class="box">
    <button @click="goBack">
      <font-awesome-icon class='icon' icon="fa-solid fa-arrow-left" />
    </button>
  </div>
</template>

<script>
  export default {
    methods: {
      goBack() {
        this.$router.go(-1)
      }
    }
  }
</script>

<style scoped>
    .box {
        padding: 2px;
        background: #2EAD84;
        width: 50px;
        height: 50px;
        margin-top: 30px;
        margin-left: 30px;
    }

    .icon {
        font-size: 40px;
        position: relative;
        top: 4px;
        color: white;
    }
</style>