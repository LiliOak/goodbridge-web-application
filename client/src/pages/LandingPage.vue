<template>
    <div class="hello">
      <h1>Hello {{ received_user.firstname }}, you are logged in!</h1> 
      <br>
      <div class="button"><h2><Router-Link to="/login/email/Goodfriend">GoodFriends Form</Router-Link></h2></div>
      <br>
      <div class="button"><h2><Router-Link to="/login/email/Goodwork">GoodWork Form</Router-Link></h2></div>
      <br>
      <div class="button"><h2><Router-Link to="/login/email/GoodworkGoodfriend">GoodWork & GoodFriends</Router-Link></h2></div>
    </div>

</template>


  <style scoped>
  body {
    margin: 0px;
    padding: 0px;
  }
  .hello{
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
  .button
{
  display: flex;
  margin: 0 auto;
  background:#F9680A;
  border-radius: 10px;
  width: 350px;
  height: 50px;
  padding:0.5em;
  text-align: center;
  position:relative;
}
    h2 {
      font-weight: bold;
      vertical-align: center;
      text-align: center;
      margin-top: auto;
      margin-bottom: auto;
      margin-left: auto;
      margin-right: auto;
    }
  </style>

<script>
  import {GetUser} from '@/lib'
  export default {
    data() {
          return {
              user_email: '',
              received_user: ''
          }
      },
    props: ['forceRerender'],
    methods: {
      async getUser(){
        const isAuthenticated = localStorage.getItem("isAuthenticated")
        if (isAuthenticated) {
          try {
            this.user_email = localStorage.getItem("email")
            GetUser(this.user_email).then(response => {
              this.received_user = response
            })
          } catch(error){
            console.log(error);
          }
        }
      }
    },
    created(){
      this.forceRerender()
      this.getUser();
    },
  }
</script>
