<template>
      <div class="row top-row">
        <GoBackButton />
      </div>
    <body>
    </body>
    <CreateUsers />
    <GetUsers />
</template>

<script setup>
import GetUsers from '@/components/GetUsers';
import CreateUsers from "@/components/CreateUsers";
import GoBackButton from '@/components/GoBackButton';
</script>

<style scoped>
  body {
    margin: 0px;
    padding: 0px;
  }
  .hello{
    display: flex;
    height: 1200px;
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
  </style>
