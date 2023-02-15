<template>
    <div class="hello">
      <h1>Hey {{ received_user.firstname }}!</h1>
      <h1>Where would you like to start your Journey?</h1>
      <br>
    </div>

    <div class="buttons">
        <button type="button" @click="redirectGoodfriends" class="button-slide1" >
          GoodFriends Matches
        </button>

        <button type="button" @click="redirectOutsourcer" class="button-slide2">
          Outsourcer Matches
        </button>

        <button type="button" @click="redirectFreelancer" class="button-slide2">
          Freelancers Matches
        </button>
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

  flex-direction: column;

  bottom: 0.5em;
  top: 220px;
  left: 200px;
  right: 200px;
  display: flex;
  justify-content:space-around;
  padding: 0 1em;
}
button{
  padding: 1.5em 4em;
  border-radius: 10px;
  background-color: #F9680A;;
  color: white;
  font-size: 1.5em;
  border: none;
  outline: none;
  cursor: pointer;

}

@media screen and (max-width: 1200px) {

.buttons{
  top:30%;
  left: 10%;
  right: 10%;
  width: 40%;
  margin: auto;
}
button {
  border-radius: 5px;
  font-size: 0.8em;
  padding: 1.5em 3.5em;

}


}

@media screen and (max-width: 765px) {

  .buttons{
    top:30%;
    left: 10%;
    right: 10%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 1.5em 3em;
    
  }

 
}

@media screen and (max-width: 500px) {
 
  .buttons{
    top:40%;
    left: 10%;
    right: 10%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 1.5em 3em;
    
  }

 
}

  </style>

<script>
  import {GetUser, GetFreelancerAndOutsourcerIfExists} from '@/lib'
  export default {
    data() {
          return {
              user_email: '',
              received_user: '',
              is_freelancer: false,
              is_outsourcer: false,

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
      },
      async getFreelancerAndOutsourcer(){
        if (this.user_email !== ''){
          GetFreelancerAndOutsourcerIfExists(this.user_email).then(response => {
            this.is_freelancer = response.isFreelancer
            this.is_outsourcer = response.isOutsourcer            
          });
        }
      },
      async redirectGoodfriends(){
        this.$router.push('/goodfriends_form');
      },
      async redirectFreelancer(){
        this.is_freelancer ? this.$router.push('/freelancer_matches') : this.$router.push('/freelancer_form');
      },
      async redirectOutsourcer(){
        this.is_outsourcer ? this.$router.push('/outsourcer_matches') : this.$router.push('/outsourcer_form');

      },

    },
    
    created(){
      this.forceRerender()
      this.getUser();
      this.getFreelancerAndOutsourcer();

    },
  }
</script>
