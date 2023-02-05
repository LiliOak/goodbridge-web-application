<template>

  <body class="main">
    <div class="container" >
      <h1 class="bolded">Welcome to GoodBridge.</h1>
      <div class="slideshow-container">
        <img v-bind:src="currentImage"/>
        <div class="slideshow-text">{{ currentText }} </div>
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
      <p>GoodBridge connects professionals who are driven by a sense of 
        purpose or mission, to the dynamic and evolving world of work. 
        Our platform provides a means for individuals to find job opportunities that 
        align with their values and aspirations, and helps to bring people 
        together who share a common purpose. We also connects individuals who are looking for 
        meaningful work and for organizations that want to attract and retain 
        employees who are passionate about making a positive impact.</p>
      <p>GoodFriends is a networking platform designed 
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
            'We are connecting mission-driven professionals for the modern world of work.',
            'Be the first to make a move by clicking below',
            'Connecting mission-driven professionals for the modern world of work.'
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
            if (this.currentIndex===this.images.length -1){
                this.currentIndex=0
            }else{
                this.currentIndex++
            }
        },
        nextText(){
            if (this.currentImageIndex===this.texts.length -1){
                this.currentImageIndex=0
            }else{
                this.currentImageIndex++
            }
        },

    },
    created(){
        setInterval(()=>{
            this.nextImage()
        },4000)
        setInterval(()=>{
            this.nextText()
        },4000)


        this.forceRerender()
    }

  }
</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>
.paragraph{
  font-size: large;
  font-weight: lighter;
}

.slideshow-container{
    padding-top: 1rem;
    height: 50%;
    width: 100%;
    
  }
.bolded {
  padding-top: 3rem;
  margin-top: 0;
  font-weight: bold;
  font-size: 3vw;
}
img{
    object-fit: cover;
    width: 80%;
    height: 100%;
    border-radius: 20px;
    opacity: .6;
  }

.container-one {
  margin-right: 10%;
  margin-left: 10%;
  margin-top: 30px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  border-radius: 20px;
  background: #F5EAE7;
  align-items: center;
  margin-bottom: 5rem;
}

.container{
  position: relative;
}
.buttons{
  position: absolute;
  bottom: 1em;
  top: 650px;
  left: 450px;
  right: 450px;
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

.button-container {
  display: flex;
  align-content: center;
  justify-content: center;
}

.my-button-Login {
  text-align: center;
  margin-top: 1rem;
  border-radius: 10px;
  border: none;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 20vw;
  height: 4vw;
  color: white;
}

.my-button-SignUp {
  margin-bottom: 2rem;
  margin-top: 1rem;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 20vw;
  height: 4vw;
  border-radius: 10px;
  border: none;
  color: white;
}

body {
  margin: 0px;
  padding: 0px;
}

.main {
  display: flex;
  flex-direction: column;

}

.container-one h1{
  margin-bottom: 2rem;
  font-size: 3.5vh;
}
.container-one p{
  font-size: 2.5vh;
}
h2 {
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
  text-decoration: none;
}

/*Second div*/
.row {
  display: flex;
}

.column {
  flex: 33.33%;
  padding: 5px;
}
.slideshow-text {
  width: 70vw;
  height: 50vh;
  position: absolute;
  top: 450px;
  left: 250px;
  color: black;
  font-size: 3em;
  font-weight: bolder;
  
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
    top: 40%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 30px;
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
    top: 40%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 24px;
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
    top: 35%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 25px;
  }


 
}

@media screen and (max-width: 500px){
  .bolded{
    font-size: 120%;
  }
  .buttons{
    top:75%;
    left: 23%;
    right: 23%;
  }
  button {
    border-radius: 5px;
    font-size: 0.8em;
    padding: 0.5em 1em;
    
  }
  .slideshow-text {
    top: 33%;
    left: 25%;
    width: 50%;
    height: 50%;
    font-size: 20px;
  }

}
</style>
