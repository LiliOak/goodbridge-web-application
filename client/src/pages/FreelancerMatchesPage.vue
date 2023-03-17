<template>
    <div class="container">
        <h1>Freelancer confirmed matches</h1>

        <div v-if="job_posts === 'no matches'">
          <h4> There are no matches</h4>
        </div>

        <div v-else class="jobs"  v-for="job_post in this.job_posts" v-bind:key="job_post">
          <div class="box">

            <h3> {{job_post.title}}</h3>

            <img class="profile_picture" v-bind:src="job_post.outsourcer_picture">
            <br/><br/>

            <table class="center">

                <tr>
                  <td class="label">Company</td>
                  <td> {{ job_post.outsourcer.company }}</td>
                </tr>

                <tr>
                  <td class="label">Contact Email</td>
                  <td><a href="" @click="sendMail(job_post.outsourcer_email, job_post.title)"> {{ job_post.outsourcer_email }}</a></td>
                </tr>

                <tr>
                  <td class="label">Location</td>
                  <td> {{ job_post.location }}</td>
                </tr>

                <tr>
                  <td class="label">Hourly Rate</td>
                  <td> {{ job_post.hourly_rate }}</td>
                </tr>

                <tr>
                  <td class="label">Time Diff Tolerance</td>
                  <td> {{ job_post.time_diff_tolerance }}</td>
                </tr>

                <tr>
                  <td class="label">Job Types</td>
                  <td v-for="job_type in job_post.job_types" v-bind:key="job_type"> {{ job_type }}</td>
                </tr>

                <tr>
                  <td class="label">Company Values</td>
                  <td> {{ job_post.social_values }}</td>
                </tr>

                <tr>
                  <td class="label">Description</td>
                  <td> {{ job_post.description }}</td>
                </tr>
                <br>

          </table>
          <div>
            <button type="button" class="button_for_buttoning" @click="unmatch(this.user_email, job_post.outsourcer_email, job_post.title)">unmatch</button>
          </div>

        </div>
      </div>
    </div>
    <button type="button" class="button_for_buttoning" @click="this.$router.push('/matching-goodworks')">Go Back To Matching</button>
    <div class="pushdown"></div>
</template>

<style scoped>
  .center {
    margin-left: auto;
    margin-right: auto;
  }

  .pushdown{
    height:200px;
  }

  /* Centering text horizontally */
  td {
    text-align: center;
  }

  /* Centering text vertically */
  td {
    vertical-align: middle;
  }
</style>

<script>
import {GetAcceptedMatches, fixLocation, SendMail, GetUserPicture, Unmatch} from "@/lib";
export default {
  data() {
    return {
      user_email: '',
      job_posts: {},

    }
  },
  methods: {

    async getMatches(){
      await GetAcceptedMatches(this.user_email, 'freelancer').then(response => {
        this.job_posts = response;
        if (this.job_posts !== 'no matches'){
          Object.keys(this.job_posts).forEach(id => {
            this.job_posts[id].location = fixLocation(this.job_posts[id].location);
            this.job_posts[id].time_diff_tolerance = this.job_posts[id].time_diff_tolerance.slice(0, -3);
            this.job_posts[id].social_values = this.job_posts[id].social_values.join(", ");
            this.displayImage(id, this.job_posts[id].outsourcer_email);
          })
        }

        
      });
    },
    async displayImage(id, email) {
      GetUserPicture(email).then(response => {
        this.job_posts[id].outsourcer_picture = response;
      }
      )
    },
    async sendMail(to, subject) {
      SendMail(to, subject);
    },
    unmatch(freelancer_email, outsourcer_email, job_title){
      Unmatch(freelancer_email, outsourcer_email, job_title).then(window.location.reload());
    },
  },
  created(){
    this.user_email = sessionStorage.getItem("email");
    this.getMatches();
  }
}
</script>

