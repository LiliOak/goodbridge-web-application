<template>
    <div>
      <div class="slideshow-container">
        <img v-bind:src="currentImage"/>
      </div>

    <button @click="submitForm">Sign-up to our Newsletter</button>
   </div> 
    <div class="about-us">    
      <h1>About Us</h1>
      <p>GoodBridge is a social platform that connect professionals based on shared values so that people feel less isolated and more valued in the modern world of work. </p>
      <p>GoodBridge offers two modes of matching - </p>
      <p>1. GoodWorks: Connecting socially-conscious brands with like-minded freelancers through an ethical matching platform. </p>
      <p>2. GoodFriends: Networking for purpose-driven people who are seeking companionship with like-minded colleagues, mentors and collaboration partners. </p>
    </div>
  </template>


  <script>
  export default{
    data(){
        return{
            images: [
            require('@/assets/Pictures/4.jpg'),
            require('@/assets/Pictures/2.jpg'),
            require('@/assets/Pictures/6.jpg')
          ],
          currentIndex:0

        }
    },
    computed:{
        currentImage(){
            return this.images[this.currentIndex]
        }

    },
    methods:{
        nextImage(){
            if (this.currentIndex===this.images.length -1){
                this.currentIndex=0
            }else{
                this.currentIndex++
            }
        },

    },
    created(){
        setInterval(()=>{
            this.nextImage()
        },3000)
    }

  }

</script>
  
<style scoped>
  .fade-enter-active,
  .fade-leave-active {
    transition: opacity 0.5s ease;
  }

  .fade-enter-from,
  .fade-leave-to {
    opacity: 0;
  }

  button {
    position: absolute;
    width: 40vw;
    padding: 10px;
    background-color: #F9680A;
    border: none;
    color: #fff;
    font-size: 2vm;
    cursor: pointer;
    top: 280px;
    left: 210px;
  }
  h1{
    margin-bottom: 2rem;
    font-size: xx-large;
  }
  img{
    object-fit: cover;
    width: 100%;
    height: 100%;
    border-radius: 20px;
  }
  .about-us{
    position: relative;
    background-color: #F5EAE7;
    width: 100%;
    text-align: center;
    height: 100%;
    padding: 2.5rem;
    border-radius: 20px;
  }
  .slideshow-container{
    padding-top: 2rem;
    height: 50%;
    width: 100%;
  }
   
    @media(min-width: 5rem){
        .about-us{
            width: 70%;
            margin-left: auto;
            margin-right: auto;
            margin-top: 2%;
            font-size: 1vm;
        }
        .slideshow-container{
            width: 75%;
            margin: 0 auto;
        }
        button {
          width: 40%;
          position: absolute;
          height: 10%;
          top: 450px;
          left: 460px;
          font-size: 2vh;
          border-radius: 20px;
         

        }
    }
   
  </style>