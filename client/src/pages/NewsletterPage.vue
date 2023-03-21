<template>
    <div class="container_for_content">
      <h1>Our Latest Newsletter</h1>
      <form @submit.prevent="submitForm" id="newsletter_form">
        <h2>{{ title }}</h2>
        <VueDatePicker v-if="is_admin === true" v-model="date" :enable-time-picker="false"></VueDatePicker>
        <p v-else-if="is_admin === false">{{ date }}</p>
        <textarea class="nl-content" v-if="is_admin === true" type="text" v-model="this.content"/>
        <p v-else-if="is_admin === false">{{ content }}</p>
        <button v-if="is_admin === true">Submit</button>
      </form>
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

<script setup>
import VueDatePicker from '@vuepic/vue-datepicker'
import '@vuepic/vue-datepicker/dist/main.css'
</script>


<script>
import axios from "axios";
export default {
  data() {
    return{
      title: 'Welcome to GoodBridge Newsletter',
      date: '',
      content: '',
      is_admin: false,
    };
  },
  methods: {
    async checkAdmin() {
      const email = sessionStorage.getItem("email")
      if (email) {
        await axios.post('/api/isadmin/', {'email':email})
            .then(response => {
                if (response.data["admin"] === true) {
                  this.is_admin = true
                }
            }).catch(error => {
              if (error.data["detail"]) {
                return 0
              }
              else{
                console.log(error)
              }
            })
      }
    },
    async getNewsletterContent() {
      await axios.get("/api/update_newsletter/")
          .then(response => {
            this.date = response.data["date"]
            this.content = response.data["content"]
          })
    },
    async submitForm() {
      const formData = {
        'date': this.date,
        'content': this.content
      }
      if (this.is_admin) {
        await axios.post("/api/update_newsletter/", formData)
            .catch(errors => {
              console.log(errors)
            })
      }
    }
  },
  created() {
    this.checkAdmin()
    this.getNewsletterContent()
  }

};
</script>

<style>
.dp__pointer{
  margin-bottom: 0;
}
.nl-content{
  margin-top: 30px;
  height: 150px;
}
#newsletter_form{
  align-items: center;
}
</style>
