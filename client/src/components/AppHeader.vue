<template>
    <header>
              <nav class="navbar">
                  <router-link to="/">
                  <img style="width:80px;border-radius:50%;" src="../assets/logo.png">
                </router-link>
                  <ul class="nav-menu">
                      <li class="nav-item custom-header-li">
                          <a href="">
                            <router-link to="/" active-class="active" exact-active-class="active">
                              <font-awesome-icon class='icon' icon="fa-solid fa-house" />
                              <span class="menu-text">Home</span>
                            </router-link>
                          </a>
                      </li>
                      <li class="nav-item custom-header-li">
                          <a href="">
                            <router-link to="/about-Us" active-class="active" exact-active-class="active">
                              <font-awesome-icon class='icon' icon="fa-solid fa-circle-info" />
                              <span class="menu-text">About-Us</span>
                            </router-link>
                          </a>
                      </li>
                      <li class="nav-item custom-header-li">
                          <a href="">
                            <router-link to="/howItWorks" active-class="active" exact-active-class="active">
                              <font-awesome-icon class='icon' icon="fa-solid fa-question" />
                              <span class="menu-text">How-It-Works</span>
                            </router-link>
                          </a>
                      </li>

                      <li class="nav-item custom-header-li">
                          <a href="">
                            <router-link to="/contact_us" active-class="active" exact-active-class="active">
                              <font-awesome-icon class='icon' icon="fa-solid fa-envelope" />
                              <span class="menu-text">Contact-Us</span>
                            </router-link>
                          </a>
                      </li>
                      <li class="nav-item custom-header-li" v-if="isAuthenticated">
                        <a href="">
                          <router-link to="/matching_goodworks" active-class="active" exact-active-class="active">
                            <font-awesome-icon class='icon' icon="fa-solid fa-briefcase" />
                            <span class="menu-text">Find GoodWorks</span>
                          </router-link>

                        </a>
                      </li>
                    <li class="nav-item custom-header-li" v-if="isAuthenticated">
                      <a href="">
                        <router-link to="/matching_goodfriends" active-class="active" exact-active-class="active">
                          <font-awesome-icon class='icon' icon="fa-solid fa-handshake" />
                          <span class="menu-text">Find GoodFriends</span>
                        </router-link>

                      </a>
                    </li>
                      <li class="nav-item custom-header-li" v-if="isAuthenticated">
                        <a href="">
                          <router-link to="/" @click="Logout" active-class="active" exact-active-class="active">
                            <font-awesome-icon class='icon' icon="fa-solid fa-sign-out" />
                            <span class="menu-text">Log Out</span>
                          </router-link>
                        </a>
                      </li>
                      <li class="nav-item custom-header-li" v-if="isAuthenticated">
                        <a href="">
                          <router-link to="/my_profile" active-class="active" exact-active-class="active">
                            <font-awesome-icon class='icon' icon="fa-solid fa-user" />
                            <span class="menu-text">Profile</span>
                          </router-link>
                            
                        </a>
                      </li>
                  </ul>
                  <div v-on:click="toggleMenu" class="hamburger">
                      <span class="bar"></span>
                      <span class="bar"></span>
                      <span class="bar"></span>
                  </div>
              </nav>
          </header>
</template>

<script>
import {Logout} from "@/lib";

export default {
  data() {
    return {
      isAuthenticated: sessionStorage.getItem("isAuthenticated"),
    }
  },
  methods: {
    toggleMenu() {
      const hamburger = document.querySelector('.hamburger');
      const navMenu = document.querySelector('.nav-menu');

      hamburger.classList.toggle('active');
      navMenu.classList.toggle('active');

      const menuLinks = document.querySelectorAll('.nav-menu a');
      menuLinks.forEach(link => {
      link.addEventListener('click', () => {
      hamburger.classList.remove('active');
      navMenu.classList.remove('active'); 


    });
  });

  window.addEventListener('click', (event) => {
    if (!navMenu.contains(event.target) && !hamburger.contains(event.target)) {
      hamburger.classList.remove('active');
      navMenu.classList.remove('active');
    }
  });

    },
    Logout() {
      Logout()
    }
  },
};


</script>

<style scoped>

* {
padding: 0;
margin: 0;
box-sizing: border-box;
}
.nav-item a.active{
  color: #F9680A;
  
}
/*
.menu-text {
  display: none;
}
.icon:hover + .menu-text {
  display: inline-block;
}

*/
header {
 position:sticky;
 top: 0px;
 background-color:#2EAD84;
 z-index:10;
}

.icon {
  margin-right: 3px;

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
display: none;
justify-content: space-between;
align-items: center;
gap: 150px;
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
display: block;
cursor: pointer;
}

.bar {
display: block;
width: 30px;
height: 3px;
margin: 5px;
-webkit-transition: all 0.3s ease-in-out;
transition: all 0.3s ease-in-out;
background-color: #F5EAE7;
}


@media(max-width:900px) {


.nav-menu {
  position: fixed;
  width: 40%;
  
}



}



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
  width: 25%;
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






</style>
