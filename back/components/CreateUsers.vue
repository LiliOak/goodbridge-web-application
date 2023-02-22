<template>
  <section class="vh-100 gradient-custom">
    <div class="container py-5 h-100">
      <div class="row justify-content-center align-items-center h-100">
        <div class="col-12 col-lg-9 col-xl-7">
          <div class="card shadow-2-strong card-registration" style="border-radius: 15px;">
            <div class="card-body p-4 p-md-5">
              <h3 class="mb-4 pb-2 pb-md-0 mb-md-5">Registration Form</h3>
              <form v-on:submit.prevent="submitForm">

                <div class="row">
                  <div class="col-md-6 mb-4">

                    <div class="form-outline">
                      <input v-model="firstName" type="text" id="firstName" class="form-control form-control-lg" />
                      <label class="form-label" for="firstName">First Name</label>
                    </div>

                  </div>
                  <div class="col-md-6 mb-4">

                    <div class="form-outline">
                      <input v-model="lastName" type="text" id="lastName" class="form-control form-control-lg" />
                      <label class="form-label" for="lastName">Last Name</label>
                    </div>

                  </div>
                </div>

                <div class="row">
                  <div class="col-md-6 mb-4 pb-2">

                    <div class="form-outline">
                      <input v-model="email" type="email" id="emailAddress" class="form-control form-control-lg" />
                      <label class="form-label" for="emailAddress">Email</label>
                    </div>

                  </div>
                  <div class="col-md-6 mb-4 pb-2">
                    <div class="form-outline">
                      <input v-model="timeDiffTolerance" type="tel" id="phoneNumber" class="form-control form-control-lg" />
                      <label class="form-label" for="phoneNumber">Time Difference</label>
                    </div>
                  </div>
                </div>

                <div class="mt-4 pt-2">
                  <input class="btn btn-primary btn-lg" type="submit" value="Submit" />
                </div>

              </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>


<script>
  import axios from 'axios'
  export default {
    data() {
            return {
                users: ['']
            }
        },
    methods: {
            async submitForm() {
                try {
                  // Send a POST request to the API
                  const response = await axios.post('http://localhost:8000/api/users/', {
                      firstname: this.firstName,
                      surname: this.lastName,
                      email: this.email,
                      time_diff_tolerance: this.timeDiffTolerance,
                      location: "Europe",
                  });
                  this.users.push(response.data);
                  this.firstName = '';
                  this.lastName = '';
                  this.email = '';
                  this.timeDiffTolerance = '';
              } catch (error) {
                  console.log(error);
              }
            },
        },
  }
</script>