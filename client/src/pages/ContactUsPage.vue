<template>
    <div class="container_for_content">
      <h1>Contact us</h1> 
      <br>
      <p>If you have any issues or suggestions on how we can make our service better, let us know at:</p>
      <br>
      <p class="email"><a href="" @click="sendMail('emma@goodbridge.work', 'Suggestions and Improvements')">emma@goodbridge.work</a></p>
      <br>
    </div>
  <br><br><br><br><br><br><br><br><br>
</template>


<style scoped>

</style>

<script>
import {SendMail} from "@/lib";
export default {
  methods: {
    async sendMail(to, subject){
        await SendMail(to, subject);
    }
  }
}
</script>
