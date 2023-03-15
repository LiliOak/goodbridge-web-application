<template>

    <h1 >Welcome to GoodBridge</h1>

    <div id="slideshow-container">
      <img v-bind:src="currentImage"/>
      <div class="slideshow-text"><strong>{{ currentText }}</strong></div>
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

#slideshow-container{
  position: relative;
  height: 50%;
  width: 80%;
  height: 100%;
  width: 70%;
  margin: auto;
  margin-top: 30px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  background: #F5EAE7;
  border-radius: 10px;
}
#text{
  width: 90%;
  margin-right: auto;
  margin-left: auto;
  font-size: 2.5vh;
}

img{
  object-fit: cover;
  width: 100%;
  height: 100%;
  border-radius: 10px;
  opacity: 60%;
}


h1{
  font-weight: normal;
}
.slideshow-text {
  position: absolute;
  top: 20%;
  height: 20%;
  text-align: center;
}

@media screen and (min-width: 500px){
  #login-button{
    left: 22%;
  }
  #signup-button{
    right: 22%;
  }
  button{
    position: absolute;
    width: 25%;
    height: 10%;
    top: 50%;
    cursor: pointer;
  }
  .slideshow-text {
    width: 90%;
    font-size: 33px;
  }

  #login-button, #signup-button{
    top: 70%;
    font-size: large;
  }
}
@media screen and (max-width: 500px){

  .slideshow-text {
    width: 80%;
    font-size: 23px;
  }
  #signup-button{
    margin: 0px;
  }
}
</style>
