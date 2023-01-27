<template>
  <body class="main">
  #TODO add profile picture
    <div class="container">
      <h3> {{job_context_dict.title}} </h3>
      {{job_context_dict.worktype}}
      {{job_context_dict.description}}
      {{job_context_dict.hourly_rate}}
      {{job_context_dict.location}}
      Job post uploaded by {{job_context_dict.outsourcer}} #link to profile
      <ul>
        {% for value in job_context_dict.outsourcer_social_values.social_value_id %}
        <li>{{value}}</li>
        {% endfor %}
      </ul>
    </div>
  </body>
</template>

<style scoped>
</style>

<script>
</script>

