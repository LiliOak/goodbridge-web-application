<template>

  <body class="main">
    <div class="container" >
      <h1 class="bolded">Welcome to GoodBridge</h1>
      <div id="slideshow-container">
        <img v-bind:src="currentImage"/>
        <div class="slideshow-text"><strong>{{ currentText }}</strong></div>
        <router-link to='/login'>
          <button class="button" id="login-button">
            Login
          </button>
        </router-link>
        <router-link to='/signup'>
          <button class="button" id="signup-button">
            Sign-Up
          </button>
        </router-link>
      </div>
     </div>

    <div class="container">
      <div id="who-are-we-container">
        <div id="text">
          <h1>Who are we...?</h1>
          <p>GoodBridge is a social platform that connect professionals based on shared values so that people feel less isolated and more valued in the modern world of work. </p>
          <p>GoodBridge offers two modes of matching - </p>
          <p>1. GoodWorks: Connecting socially-conscious brands with like-minded freelancers through an ethical matching platform. </p>
          <p>2. GoodFriends: Networking for purpose-driven people who are seeking companionship with like-minded colleagues, mentors and collaboration partners. </p>






          
          </div>
      </div>
    </div>

    <div class="buttons">
      <router-link to='/login'>
        <button class="button-slide1">
          Login
        </button>
      </router-link>


      <router-link to='/signup'>
        <button class="button-slide2">
          Sign-Up
        </button>
      </router-link>
    </div>
  </div>

  <div class="container-one">
    <h1>Who we are...</h1>
    <p class="paragraph">GoodBridge connects professionals who are driven by a sense of
      purpose or mission, to the dynamic and evolving world of work.
      Our platform provides a means for individuals to find job opportunities that
      align with their values and aspirations, and helps to bring people
      together who share a common purpose. We also connects individuals who are looking for
      meaningful work and for organizations that want to attract and retain
      employees who are passionate about making a positive impact.</p>
    <p class="paragraph">GoodFriends is a networking platform designed
      for people who are driven by a sense of purpose and are seeking
      companionship with like-minded colleagues, mentors, and collaboration partners.
      This platform aims to bring together individuals who share common values and
      aspirations, providing a space for them to connect, build relationships,
      and collaborate. It serves as a hub for purpose-driven individuals to
      find new opportunities for growth, both professionally and personally,
      through meaningful connections with others who share similar interests and goals.
      GoodFriends can provide its members with a supportive community, access to mentorship
      and guidance, as well as the potential for new partnerships and projects.
      By creating an environment where individuals can network and connect
      with others who share their values, GoodFriends helps to foster a sense of
      community and purpose in the modern world of work.</p>

  </div>
  </body>
</template>

<script>
export default {
  name: 'MainPage',
  props: ['forceRerender'],
  data(){
        return{
            images: [
            require('@/assets/Pictures/clear1.jpg'),
            require('@/assets/Pictures/2.jpg'),
            require('@/assets/Pictures/clear2.jpg')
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
        this.forceRerender()
    }
  }

}
</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>

.container #slideshow-container{
  position: relative;
  height: 50%;
  width: 80%;
  margin-right: auto;
  margin-left: auto;
}
.container #who-are-we-container{
  position: relative;
  height: 50%;
  width: 80%;
  margin: 3rem auto 5rem;
  padding: 2rem 0;
  background-color: #F5EAE7;
  font-size: 2rem;
  border-radius: 20px;
  text-align: center;
}
#text{
  width: 90%;
  margin-right: auto;
  margin-left: auto;
  font-size: 2.5vh;
}
.button{
  position: absolute;
  width: 25%;
  height: 10%;
  top: 50%;
  cursor: pointer;
  border-radius: 10px;
  background-color: #F9680A;;
  color: white;
  border: none;
  outline: none;
  font-size: 3vh;
}
#login-button{
  left: 22%;
}
#signup-button{
  right: 22%;
}
.bolded {
  padding-top: 3rem;
  margin-top: 0;
  font-weight: bold;
  font-size: 3vw;
}
img{
  object-fit: cover;
  width: 100%;
  height: 100%;
  border-radius: 20px;
  opacity: 60%;
}

.container{
  position: relative;
}
p{
  font-size: 2.5vh;
}

h1{
  font-weight: normal;
}

.slideshow-text {
  position: absolute;
  top: 20%;
  width: 80%;
  height: 20%;
  text-align: center;
  left: 10%;
  font-size: 3rem;
  color: black;
}
@media screen and (max-width: 1400px){
  .buttons{
    top:65%;
    left: 33%;
    right: 33%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 1.5em 3em;
    
  }
  .slideshow-text {
    top: 20%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 33px;
  }

  #login-button{
    top: 55%;
    font-size: large;
  }
  #signup-button{
    top: 55%;
    font-size: large;
  }

 

}


@media screen and (max-width: 1200px) {
  .column {
    width: 100%;
  }
  .slideshow-container{
    width: 100%;
    margin: 0 auto;
  }
  .buttons{
    top:65%;
    left: 30%;
    right: 30%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 1.5em 2em;
    
  }
  .slideshow-text {
    top: 15%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 30px;
  }
  #login-button{
    top: 65%;
    font-size: large;
  }
  #signup-button{
    top: 65%;
    font-size: large;
  }

}

@media screen and (max-width: 750px) {
  .bolded{
    font-size: 150%;
  }
  .column {
    width: 100%;
  }
  .slideshow-container{
    width: 100%;
    margin: 0 auto;
  }
  .buttons{
    top:72%;
    left: 28%;
    right: 28%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 1em 2em;
    
  }
  .slideshow-text {
    top: 5%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 25px;
  }

  #login-button{
    top: 75%;
    font-size: small;
  }
  #signup-button{
    top: 75%;
    font-size: small;
  }
}
 


 


@media screen and (max-width: 500px){
  .bolded{
    font-size: 120%;
  }
  .buttons{
    top:85%;
    left: 23%;
    right: 23%;
  }
  button {
  
    border-radius: 5px;
    font-size: 0.8em;
    padding: 0.5em 1em;

  }
  .slideshow-text {
    top: 10%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 20px;
  }
  #login-button{
    top: 80%;
    font-size: small;
  }
  #signup-button{
    top: 80%;
    font-size: small;
  }

}
</style>
