<template >
    <div class="container_for_content">
      <div class="row">
          <div class="row text-row">
            <h1>Edit Profile</h1>

            <div>
              <img id="here_goes_the_image" alt="Profile Picture" @mouseover="showChangePfpOverlay" @mouseleave="hideChangePfpOverlay" @click="showFileInput">
              <input style="display: none" type="file" ref="fileInput" @change="uploadImage" accept=".png,.jpg,.gif,.jpeg">
              <label class="profile-pic-upload" @mouseover="showChangePfpOverlay" @mouseleave="hideChangePfpOverlay" @click="showFileInput">Click to change</label>
            </div>
            <p></p>


            <form @submit.prevent="submitForm">
              <label for="firstname">First name:</label>
              <input type="text" id="firstname" name="firstname" v-model="firstname">
              <br>

              <label for="surname">Surname:</label>
              <input type="text" id="surname" name="surname" v-model="surname">
              <br>

              <div class="option" id="location">
                <label for="location">Choose your location:</label>
                <multiselect class='multi' v-model="selectedLocation" :options="this.locations" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Specify a location"></multiselect>
              </div>

              <div class="option" id="timezone">
                <label for="timezone">Choose your timezone:</label>
                <multiselect class='multi' v-model="timezone" :options="this.timezones" :searchable="false" :close-on-select="true" :show-labels="false" placeholder="Specify a location"></multiselect>
              </div>

              <div class="option">
                <label>Choose your values:</label>
                <multiselect class='multi' v-model="this.values" min="2" max="6" :options=this.values_available :multiple="true" :close-on-select="false" placeholder="Choose your values">
                </multiselect>
              </div>

              <br>
              <input class="button_for_buttoning" type="submit" value="Edit Profile">
            </form>
          </div>
      </div>
    </div>
</template>

<script>
  import axios from 'axios'
  import {GetUser, fixLocation, GetUserPicture, EmptyFieldsAlert, InvalidValuesAlert} from '@/lib'
  import Multiselect from 'vue-multiselect';
  export default {
    components: {Multiselect},
      data() {
          return {
              timezones: [''],
              locations: ['Europe', 'Asia', 'North America',
                          'South America', 'Australia', 'Africa', 'Oceania'],
              firstname: '',
              surname: '',
              selectedLocation: '',
              timezone: '',
              values: [],
              user: '',
              values_available: [],
              image: '',
          }
      },
      methods: {
        async getInfoData() {
              try {
                const response = await axios.get('/api/infodata/');
                let responseValues = JSON.parse(response.data.values);

                Object.keys(responseValues).forEach(key => {
                  this.values_available.push(responseValues[key]['fields']['social_value_name'])
                })

                this.timezones = response.data.timezones;
                this.timezones = this.timezones.replace(/[["\]]/g, '').split(',');
              } catch (error) {
                  console.log(error);
              }
          },
          async submitForm() {
            let email = null
            if (sessionStorage.getItem("email")){
              email = sessionStorage.getItem("email")
            }

            const formData = {
              firstname: this.firstname,
              surname: this.surname,
              location: this.selectedLocation,
              timezone: this.timezone,
              email: email,
              values: this.values,
              image: this.image
            }
            if (formData.firstname === '' || formData.surname === '' || formData.location === '' || formData.timezone === '' || formData.values.length === 0){
              EmptyFieldsAlert();
            } else if (formData.values.length < 2 || formData.values.length > 6){
              InvalidValuesAlert();
            } else{
              axios.post("/api/update_user/", formData)
                .then(() => {
                  this.$router.push('/my-profile')
                })
                .catch(error => {
                  console.log(error)
                })
            }
             
          },
          async loadUser(){
            this.user_email = sessionStorage.getItem("email");
            GetUser(this.user_email).then(response => {
              this.user = response;
              this.firstname = this.user.firstname;
              this.surname = this.user.surname;
              this.user.location = fixLocation(this.user.location);
              this.selectedLocation = this.user.location;
              this.timezone = this.user.timezone;
              this.values = this.user.values;
              console.log(this.values)
              let regex_pattern = /\[|\]|'/g;
              this.values = this.values.replaceAll(regex_pattern, '').split(", ");
          })
        },
        async displayImage() {
            GetUserPicture(this.user_email).then(response => {
                  document.getElementById("here_goes_the_image").src = response;
                }
            )
          },
        showChangePfpOverlay() {
          document.getElementById("here_goes_the_image").style = "filter: brightness(50%)";
          document.getElementsByClassName("profile-pic-upload")[0].style = "visibility: visible";
        },
        hideChangePfpOverlay() {
          document.getElementById("here_goes_the_image").style = "filter: brightness(100%)";
          document.getElementsByClassName("profile-pic-upload")[0].style = "visibility: hidden";
        },
        showFileInput() {
          if (!this.shouldShowConfirmationDialog) {
            this.$refs.fileInput.click();
          }
        },
        uploadImage(event) {
          const file = event.target.files[0];
          const reader = new FileReader();
          reader.readAsDataURL(file);
          reader.onload = () => {
            this.image = reader.result;
            document.getElementById("here_goes_the_image").src = this.image;
          }
        }
      },
      created() {
          this.getInfoData();
          this.loadUser();
          this.displayImage();
      }
  }
</script>

<style src="vue-multiselect/dist/vue-multiselect.css"></style>
<style scoped>

.profile-pic-upload {
  position: absolute;
  top: 53%; /*the perceived centre*/
  left: 50%;
  transform: translate(-50%, -50%);
  color: white;
  visibility: hidden;
}

.container_for_content img{
  border-radius: 50%;
  border: 2px solid rgb(0, 0, 0);
  height: 250px;
  width: 250px;
}

label{
  width: 250px;
  text-align: center;
  font-weight: bold;
  margin-right: 10px;
}


input[type="text"],

input[type="number"], select {
  padding: 10px;
  margin-bottom: 20px;
  width: 200px;
  border-radius: 5px;
  border: 1px solid gray;
}

input[type="submit"] {
  margin-bottom: 2rem;
  margin-top: 1rem;
  padding: 10px 20px;
  background: #F9680A;
  font-size: 1.5vw;
  cursor: pointer;
  width: 15vw;
  height: 3.5vw;
  border-radius: 10px;
  border: none;
  color: white;
}

.multi {
  width: 50%;
  margin-left: auto;
  margin-right: auto;
  margin-top: 10px;
}
.option {
  margin-top: 10px;
}
</style>
