<template>
  <body class="main">
    <OutsourcerCard :job_context_dict="job_context_dict" :outsourcer_link="'outsourcer_link'"/>
  </body>
</template>

<script>
import {GetWorkMatches, fixLocation} from "@/lib";
import OutsourcerCard from "@/components/OutsourcerCard";
export default {
  components: {OutsourcerCard},
  data() {
    return {
      job_context_dict: '',
      outsourcer_link: '',
    }
  },
  methods: {
    async getData() {
      this.user_email = sessionStorage.getItem("email");
      GetWorkMatches(this.user_email, 'freelancer').then(response => {
        this.job_context_dict = response;
        if (this.job_context_dict.outsourcer) {
          this.outsourcer_link = this.job_context_dict.outsourcer.replace(/ /g, "_").concat("_").concat(this.job_context_dict.outsourcer_id);
          this.job_context_dict.location = fixLocation(this.job_context_dict.location);
        }
      })
    },
  },
  created(){
    this.getData();
  }
}
</script>

