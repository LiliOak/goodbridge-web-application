<template>
    <header>
              <nav class="navbar">

                  <img style="width:80px;border-radius:50%;" src="../assets/Logo.png">

                  <ul class="nav-menu">
                      <li class="nav-item custom-header-li">
                          <a href="">
                              <i class="fas fa-home"></i><router-link to="/">Home</router-link>
                          </a>
                      </li>
                      <li class="nav-item custom-header-li">
                          <a href="/about-us">
                              <i class="fas fa-home"></i><router-link to="/About-Us">About-Us</router-link>
                          </a>
                      </li>
                      <li class="nav-item custom-header-li">
                          <a href="/How it Works">
                              <i class="fas fa-home"></i><router-link to="/How-It_Works">How-It-Works</router-link>
                          </a>
                      </li>

                      <li class="nav-item custom-header-li">
                          <a href="/contact Us">
                              <i class="fas fa-home"></i><router-link to="/Contact-Us">Contact-Us</router-link>
                          </a>
                      </li>
                  </ul>
                  <div class="hamburger">
                      <span class="bar"></span>
                      <span class="bar"></span>
                      <span class="bar"></span>
                      <span class="bar"></span>
                  </div>
              </nav>
          </header>
</template>

<script>
export default {
  setup() {
    window.addEventListener('click', () => {
      const hamburger = document.querySelector('.hamburger');
      const navMenu = document.querySelector('.nav-menu');

      hamburger.classList.toggle('active');
      navMenu.classList.toggle('active');
    });
  },
};


</script>

<style scoped>

* {
padding: 0;
margin: 0;
box-sizing: border-box;
}

header {

  position: -webkit-sticky;
 position:sticky;
 top: -1px;
 background-color:#2EAD84;

}

.custom-header-li {
list-style: none;
}

a:-webkit-any-link{
color: white;
text-decoration: none;
font-size: larger;
}

.navbar {

min-height: 70px;
display: flex;
justify-content: space-between;
align-items: center;
padding-left: 1rem;
padding-right: 1rem;

}

.nav-menu {
display: flex;
justify-content: space-between;
align-items: center;
gap: 60px;
}

.nav-branding {
text-align: center;
}

.nav-link {
transition: 0.7s ease;
}

.nav-link:hover {
border-bottom: 3px solid #080808;
font-size: 20px;
transition: 0.5s;
color: #080808;
}


.hamburger {
display: none;
cursor: pointer;
}

.bar {
display: block;
width: 25px;
height: 3px;
margin: 5px auto;
-webkit-transition: all 0.3s ease-in-out;
transition: all 0.3s ease-in-out;
background-color: #080808;
}

@media(max-width:767px) {
.hamburger {
  display: block;
}

.hamburger.active .bar:nth-child(2) {
  opacity: 0;
}

.hamburger.active .bar:nth-child(1) {
  transform: translateY(8px) rotate(45deg);
}

.hamburger.active .bar:nth-child(3) {
  transform: translateY(-8px) rotate(-45deg);
}

.nav-menu {
  position: fixed;
  display: none;
  top: 70px;
  width: 50%;
  flex-direction: column;
  background-color: #2EAD84;
  text-align: left;
  transition: 0.3s;
  right: 0px;
}

.nav-item {
  margin: 20px;
}

.nav-menu.active {
  display: block;
}
}


</style>
