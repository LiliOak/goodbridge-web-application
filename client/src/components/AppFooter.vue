<template>
    <footer>
            <div class="copyright">
                <div class="container" :style="{ bottom: footerVisible ? '0' : '-100px',backgroundColor:'#F9680A' }">
                    <div class="footer-content">
                    <p>
                      <RouterLink to="/newsletter">
                        <a href="">Our Newsletter</a>
                      </RouterLink>
                    </p>
                    <p class="copy">
                        &copy;GoodBridgeApp LTD <span>2022</span>
                    </p>
                    <p>All Rights Reserved</p>
                </div>
                </div>
            </div>
        </footer>
</template>

<style scoped>
footer{
    position: fixed;
    bottom: 0;
    width: 100%;
    height: 3rem;
    padding-top: 1rem;
    text-decoration: none;
}
.footer-content{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-left: 10px;
    margin-right: 10px;
}

.copyright {

    padding: 0;
    background-color: #F9680A;
    color: white;
    font-weight: normal;
}

.copyright .container {
    position: fixed;

    bottom: 0;
    left: 0;
    right: 0;
    transition: bottom 0.5s;

}

.copyright .copy {
    color: white;
}

.copyright a {
    color: white;
    font-weight: normal;
}


</style>

<script scoped>
export default {
  data() {
    return {
      footerVisible: false
    };
  },
  mounted() {
    window.addEventListener('scroll', this.handleScroll);
  },
  beforeUnmount() {
    window.removeEventListener('scroll', this.handleScroll);
  },
  methods: {
    handleScroll() {
      const scrollPosition = window.pageYOffset;
      this.footerVisible = scrollPosition > 10 ;
    }
  }
};
</script>

