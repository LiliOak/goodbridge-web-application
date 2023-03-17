<template>
    <div  class="container_for_content">
      <h1 >Welcome to GoodBridge</h1>

      <div class="slideshow-container">
        <img v-bind:src="currentImage"/>

        <div class="slideshow-text"><strong>{{ currentText }}</strong></div>

      </div>

      <div class="button_container">
      <router-link to='/login'>
        <button  id="login-button">
          Login
        </button>
      </router-link>

      <router-link to='/signup'>
        <button  id="signup-button">
          Sign Up
        </button>
      </router-link>
      </div>

    </div>

    <div class="container_for_content">
      <div id="text">
        <h1>Who are we...?</h1>
        <p>GoodBridge is a social platform that connect professionals based on shared values so that people feel less isolated and more valued in the modern world of work. </p>
        <p>GoodBridge offers two modes of matching - </p>
        <p>1. GoodWorks: Connecting socially-conscious brands with like-minded freelancers through an ethical matching platform. </p>
        <p>2. GoodFriends: Networking for purpose-driven people who are seeking companionship with like-minded colleagues, mentors and collaboration partners. </p>
      </div>
    </div>

</template>

<script>
export default {
  name: 'MainPage',
  props: ['forceRerender'],
  data(){
        return{
            images: [
            require('@/assets/template_pictures/clear1.jpg'),
            require('@/assets/template_pictures/2.jpg'),
            require('@/assets/template_pictures/clear2.jpg')
          ],
          texts: [
            'We are connecting mission-driven professionals for the modern world of work',
            'Be the first to make a move by clicking below',
            'Connecting mission-driven professionals for the modern world of work'
          ],
          currentIndex:0,
          currentImageIndex:0,
        }
    },
    computed:{
        currentImage(){
            return this.images[this.currentIndex]
        },
        currentText() {
            return this.texts[this.currentImageIndex]
        }
    },
    methods:{
        nextImage(){
            if (this.currentIndex === this.images.length-1){
                this.currentIndex = 0
            }else{
                this.currentIndex++
            }
        },
        nextText(){
            if (this.currentImageIndex === this.texts.length-1){
                this.currentImageIndex = 0
            }else{
                this.currentImageIndex++
            }
        },
    },
    created(){
        setInterval(()=>{
            this.nextImage()
            this.nextText()
        },4000)
        /*
        this.forceRerender()
        */
    }
  }


</script>

<style scoped>

.slideshow-text {
  position: absolute;
  top: 20%;
  left: 5%;
  text-align: center;
}
.button_container {
  align-self: center;
}

button {
  margin: 10px;
}


@media screen and (min-width: 500px){

  .slideshow-text {
    font-size: 23px;
  }

}
</style>
