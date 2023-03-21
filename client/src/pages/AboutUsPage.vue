<template>
  <div class="container_for_content">
    <h1>About Us</h1>
    <div class="slideshow-container">
      <img v-bind:src="currentImage"/>
    </div>
    <p>GoodBridge connects professionals who are driven by a sense of
          purpose or mission. Our platform works in 2 ways:</p>
    <p>1) to connect like-minded professionals for the purpose of networking, mentorship and collaboration (GoodFriends)</p>
    <p>2) to help people post and find ethical meaningful opportunities (GoodWorks)</p>
    <button @click="$router.push('/newsletter')">
      Sign-up to our Newsletter
    </button>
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

  
</style>