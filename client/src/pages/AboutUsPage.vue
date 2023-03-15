<template>
  <div class="container_for_content">
    <h1>About Us</h1>
    <div class="slideshow-container">
      <img v-bind:src="currentImage"/>
    </div>
    <p >GoodBridge connects professionals who are driven by a sense of
          purpose or mission, to the dynamic and evolving world of work.
          Our platform provides a means for individuals to find job opportunities that
          align with their values and aspirations, and helps to bring people
          together who share a common purpose. We also connects individuals who are looking for
          meaningful work and for organizations that want to attract and retain
          employees who are passionate about making a positive impact.</p>
    <router-link to='/newsletter'>
      <button>Sign-up to our Newsletter</button>
    </router-link>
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

  img{
    object-fit: cover;
    width: 100%;
    height: 100%;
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

  
</style>