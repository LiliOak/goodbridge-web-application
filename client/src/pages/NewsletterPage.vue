<template>
    <div class="container_for_content">
      <h1>Our Latest Newsletter</h1>
      <p>{{ date }}</p>
      <p>{{ content }}</p>
    </div>

    <div class="container_for_content">
    <header>
      <h1>Subscribe to our Newsletter</h1>
      <p>Sign up to receive bi-weekly updates about building the business, our mission-driven community, workplace news and more!</p>
    </header>
    <form>
      <label for="email"><p>Please Enter Your Email:</p></label>
      <input type="email" id="email" required />
      <button type="submit">Subscribe</button>
    </form>
  </div>

  </template>

<script>


export default {
  data() {
    return{
      title: 'Welcome to GoodBridge Newsletter',
      date: 'February 12, 2023',
      content: 'In this edition of our newsletter, we would like to share some exciting updates and news with you. Our team has been working hard to bring you new features and improvements to our platform. Stay tuned for more updates in the coming months. If you have any questions or feedback, please don t hesitate to reach out to us. Thank you for being a part of our community!'
    };
  },

};
</script>

<style scoped>



</style>
