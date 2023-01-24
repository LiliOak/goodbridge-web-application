<template>
  <body>
    <div class="row top-row">
      <GoBackButton />
    </div>
    <div class="container mt-5 d-flex justify-content-center">
              <div class="card p-3">
                <ul>
                  <li v-for="user in users" :key="user.id">
                    <div class="ml-3 w-100">
                       <h4 class="mb-0 mt-0">{{ user.firstname }} {{ user.surname }}</h4>

                       <div class="p-2 mt-2 bg-primary d-flex justify-content-between rounded text-white stats">
                        <div class="d-flex flex-column">
                            <span class="articles">Email: </span>
                            <span class="number1">{{ user.email }}</span>
                        </div>
                        <div class="d-flex flex-column">
                            <span class="followers">Tollerance: </span>
                            <span class="number2">{{ user.time_diff_tolerance }}</span>
                        </div>
                        <div class="d-flex flex-column">
                            <span class="rating">Timezone</span>
                            <span class="number3">{{ user.timezone }}</span>
                        </div>
                         <div class="d-flex flex-column">
                            <span class="followers">Location: </span>
                            <span class="number2">{{ user.location['location'] }}</span>
                        </div>
                       </div>
                    </div>
                  </li>
                </ul>
              </div>
      </div>
  </body>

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
            async getData() {
                try {
                    const response = await axios.get('http://localhost:8000/api/users/');
                    this.users = response.data;
                } catch (error) {
                    console.log(error);
                }
            },
        },
        created() {
            //fetch users on page load
            this.getData();
        }
    }
</script>