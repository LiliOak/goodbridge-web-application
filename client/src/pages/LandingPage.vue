<template>
    <div class="hello">
      <h1>Hello {{ received_user.firstname }}, you are logged in!</h1> 
      <h1>Where would you like to start your Journey?</h1>
      <br>
    </div>

    <div class="buttons">
        <router-link to='/goodfriends_form'>
          <button class="button-slide1">
            GoodFriends Matches
          </button>
        </router-link>
   
    
        <router-link to='/matching_goodworks'>
          <button class="button-slide2">
            GoodWorks Matches
          </button>
        </router-link>

        <router-link to='goodworksfreelancer_form'>
          <button class="button-slide2">
            Freelancers Matches
          </button>
        </router-link>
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
  .buttons{
  position: absolute;
  bottom: 1em;
  top: 320px;
  left: 200px;
  right: 200px;
  display: flex;
  justify-content: space-between;
  padding: 0 1em;
}
button{
  padding: 1.5em 7em;
  border-radius: 10px;
  background-color: #F9680A;;
  color: white;
  font-size: 1em;
  border: none;
  outline: none;
  cursor: pointer;
}

@media screen and (max-width: 765px) {

  .buttons{
    top:40%;
    left: 10%;
    right: 10%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 1em 2em;
    
  }

 
}

@media screen and (max-width: 500px) {
 
  .buttons{
    top:40%;
    left: 5%;
    right: 5%;
  }
  button {
    border-radius: 5px;
    font-size: 0.4em;
    padding: 0.5em 1em;
    
  }

 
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
