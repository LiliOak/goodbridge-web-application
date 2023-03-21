<template >
  <div class="container_for_content">
    <h1>Edit Profile</h1>

    <div>
      <img id="here_goes_the_image" alt="Profile Picture" @mouseover="showChangePfpOverlay" @mouseleave="hideChangePfpOverlay" @click="showFileInput">
      <input style="display: none" type="file" ref="fileInput" @change="uploadImage" accept=".png,.jpg,.gif,.jpeg">
      <label class="profile-pic-upload" @mouseover="showChangePfpOverlay" @mouseleave="hideChangePfpOverlay" @click="showFileInput">Click to change</label>
    </div>

    <form @submit.prevent="submitForm">
      <label for="firstname">First name:</label>
      <input type="text" id="firstname" name="firstname" v-model="firstname">

      <label for="surname">Surname:</label>
      <input type="text" id="surname" name="surname" v-model="surname">

      <label for="location">Choose your location:</label>
      <select v-model="selectedLocation">
        <option disabled value="" id="location">Please select one</option>
        <option v-for="loc in this.locations" v-bind:key="loc">
          {{ loc }}
        </option>
      </select>

      <label for="timezone">Choose your timezone:</label>
      <select v-model="timezone">
        <option disabled value="" id="timezone">Please select one</option>
        <option v-for="tz in timezones" v-bind:key="tz">
          {{ tz }}
        </option>
      </select>

      <label for="value">What sort of work do you do?</label>
      <multiselect class='multi'  v-model="this.selectedWorkType" :options="this.workTypes" :multiple="false" :close-on-select="true" placeholder="Choose your work of interest" :allow-empty="false">
      </multiselect>

      <label>Choose your values:</label>
      <multiselect class="multi" v-model="this.values" min="2" max="6" :options=this.values_available :multiple="true" :close-on-select="false" placeholder="Choose your values">
      </multiselect>

      <button>Save Changes</button>
    </form>
  </div>
</template>


<script>
  import axios from 'axios'
  import {GetUser, fixLocation, GetUserPicture, EmptyFieldsAlert, InvalidValuesAlert} from '@/lib'
  import Multiselect from 'vue-multiselect';
  export default {
      components: { Multiselect },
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
              workTypes: '',
              selectedWorkType: '',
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
              image: this.image,
              work_of_interest: this.selectedWorkType,
            }
            if (formData.firstname === '' || formData.surname === '' || formData.location === '' || formData.timezone === '' || formData.work_of_interest === '' || formData.values.length === 0){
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
              if (this.user.work_of_interest !== 'None') {
                this.selectedWorkType = this.user.work_of_interest;
              }
              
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
        },
        async getUserJobs(){
          await axios.get("api/get_user_jobs/").then(response => {
            this.workTypes = response.data;
          });
        },
      },
      created() {
          this.getInfoData();
          this.getUserJobs();
          this.loadUser();
          this.displayImage();
      }
  }
</script>

<style src="vue-multiselect/dist/vue-multiselect.css"></style>
<style scoped>

.profile-pic-upload {
  position: absolute;
  top: 53%;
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
