<template>
    <div class="container_for_content">
      <h1>Hey {{ received_user.firstname }}!</h1>
      <h2>Where would you like to start your Journey?</h2>
      <br>

      <button  @click="$router.push('/goodfriends-form')">
        Find Friends
      </button>

      <button @click="$router.push('/outsourcer-form')">
        Find Freelancers
      </button>

      <button @click="$router.push('/freelancer-form')">
        Find Work
      </button>
    </div>


</template>


<style scoped>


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
        const isAuthenticated = sessionStorage.getItem("isAuthenticated")
        if (isAuthenticated) {
          try {
            this.user_email = sessionStorage.getItem("email")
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
    },
    
    created(){
      this.forceRerender()
      this.getUser();
      this.getFreelancerAndOutsourcer();

    },
  }
</script>
