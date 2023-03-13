<template>
    <div>
      <div class="slideshow-container">
        <img v-bind:src="currentImage"/>
        <router-link to='/newsletter'>
          <button>Sign-up to our Newsletter</button>
        </router-link>
      </div>
    </div>
    <div class="about-us">    
      <h1>About Us</h1>
      <p >GoodBridge connects professionals who are driven by a sense of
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
  </template>


  <script>
  export default{
    data(){
        return{
            images: [
            require('@/assets/template_pictures/4.jpg'),
            require('@/assets/template_pictures/2.jpg'),
            require('@/assets/template_pictures/6.jpg')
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
 /*  button {
    position: absolute;
    width: 50%;
    height: 8%;
    top: 47%;
    left: 25%;
    padding: 10px;
    background-color: #F9680A;
    border: none;
    color: #fff;
    cursor: pointer;
    border-radius: 10px;
  }
  button{
    font-size: 3vh;
  } */

  button {
  position: absolute;
  width: 50%;
  height: 8%;
  top: 47%;
  left: 25%;
  padding: 10px;
  background-color: #F9680A;
  border: none;
  color: #fff;
  cursor: pointer;
  border-radius: 10px;
  font-size: 3vh;
}
  .about-us h1{
    margin-bottom: 2rem;
    font-weight: normal;
  }
  .about-us p{
    font-size: 2.5vh;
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
    width: 80%;
    margin-right: auto;
    margin-left: auto;
    margin-bottom: 5rem;
    text-align: center;
    height: 100%;
    padding: 2.5rem;
    border-radius: 20px;
  }
  .slideshow-container{
    position: relative;
    padding: 2rem 0;
    height: 50%;
    width: 80%;
    margin-left: auto;
    margin-right: auto;
  }
  @media screen and (max-width: 830px){
    .slideshow-container button {
      
      font-size: large;
    }
    button {
    font-size: large;
  }

  }

  @media screen and (max-width: 560px){
    .slideshow-container button {
      
      font-size: small;
    }
    button {
    font-size: small;
    width: 60%;
    left: 20%;

    display: flex;
    justify-content: center;
    align-items: center;
  }

  }
 
  
</style>