<template>
    <div>
      <h1>Our Latest Newsletter</h1>
      <h2>{{ title }}</h2>
      <p>{{ date }}</p>
      <p>{{ content }}</p>
    </div>

    <div>
    <section>
      <h1>Latest from Twitter</h1>
      <ul v-if="tweets">
        <li v-for="tweet in tweets" :key="tweet.id">{{ tweet.text }}</li>
      </ul>
      <p v-else>Loading...</p>
    </section>
  </div>

    <div class="container">
    <header>
      <h1>Subscribe to our Newsletter</h1>
      <p>Stay up to date with our latest news and promotions</p>
    </header>
    <form>
      <label for="email"><p>Please Enter Your Email:</p></label>
      <input type="email" id="email" required />
      <button type="submit">Subscribe</button>
    </form>
  </div>
  

  </template>

<script>
import axios from 'axios';

export default {
  data() {
    return{
      tweets: null,
      title: 'Welcome to GoodBridge Newsletter',
      date: 'February 12, 2023',
      content: 'In this edition of our newsletter, we would like to share some exciting updates and news with you. Our team has been working hard to bring you new features and improvements to our platform. Stay tuned for more updates in the coming months. If you have any questions or feedback, please don t hesitate to reach out to us. Thank you for being a part of our community!'
    };
  },

  mounted() {
    axios
      .get('https://api.twitter.com/1.1/statuses/user_timeline.json', {
          params: {
          screen_name: 'your_twitter_handle',
          count: 5
        }
      })
      .then(response => {
        this.tweets = response.data;
      })
      .catch(error => {
        console.error(error);
      });
  }

};
</script>
  
  
  
  <style scoped>




  h1 {
    text-align: center;
    font-size: 2rem;
  }
  
  h2 {
    font-weight: bold;
    margin-bottom: 1rem;
    font-size: 1.5rem;
  }
  
  p {
    line-height: 1.5;
    margin-bottom: 1rem;
    font-size: 2.5vh;
  }


  .container {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 2rem;
  }

  header {
    margin-bottom: 2rem;
  }

  form {
    width: 60%;
    display: flex;
    flex-direction: column;
    align-items: center;
  }

  label,
  input,
  button {
    margin: 1rem 0rem;
    padding: 0.5rem;
    width: 50%;
    text-align: center;
  }

  button {
    background-color: #F9680A;
    color: white;
    border: none;
    cursor: pointer;
  }

  section {
    margin-top: 2rem;
    width: 100%;
  }

  li {
    list-style: none;
    margin-bottom: 1rem;
  }

  @media (max-width: 768px) {
    section {
      width: 100%;
    }
  }

 

  @media (max-width: 768px) {
    form {
      width: 80%;
    }
  }
  
  @media (max-width: 767px) {
    h1 {
      font-size: 1.5rem;
      
    }
  
    h2 {
      font-size: 1.25rem;
      
    }
  
    p {
      font-size: 0.875rem;
    }
  }
  </style>
  