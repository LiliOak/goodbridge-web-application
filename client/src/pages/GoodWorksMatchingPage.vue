<template>
  <body class="main">
    <h1>Goodworks Matching</h1>
    <OutsourcerCard :job_context_dict="job_context_dict" :outsourcer_link="'outsourcer_link'"/>
    <FreelancerCard :freelancer_context_dict="freelancer_context_dict" :freelancer_link="''"/>
  </body>
</template>

<script>
import {GetWorkMatches, fixLocation, MaybeWorkMatch, GetUserPicture} from "@/lib";
import OutsourcerCard from "@/components/OutsourcerCard";
import FreelancerCard from "@/components/FreelancerCard";
export default {
  components: {FreelancerCard, OutsourcerCard},
  data() {
    return {
      job_context_dict: '',
      freelancer_context_dict: '',
      outsourcer_link: '',
    }
  },
  methods: {
    async getData() {
      this.user_email = sessionStorage.getItem("email");
      await GetWorkMatches(this.user_email, 'freelancer').then(response => {
        this.job_context_dict = response;
        if (this.job_context_dict.outsourcer) {
          this.outsourcer_link = this.job_context_dict.outsourcer.replace(/ /g, "_").concat("_").concat(this.job_context_dict.outsourcer_id);
          this.job_context_dict.location = fixLocation(this.job_context_dict.location);
        }
      })

      GetWorkMatches(this.user_email, 'outsourcer').then(response => {
        this.freelancer_context_dict = response;
        if (this.freelancer_context_dict.freelancer) {
          this.freelancer_context_dict.location = fixLocation(this.freelancer_context_dict.location);
        }
        GetUserPicture(this.freelancer_context_dict.freelancer_email).then(response => {
          this.freelancer_context_dict.freelancer_picture = response;
        })
      })
    },
    async maybeMatch() {
      await MaybeWorkMatch(this.job_context_dict.user_id, this.job_context_dict.job_id).then(window.location.reload())
    }
  },
  created(){
    this.getData();
  }
}
</script>

