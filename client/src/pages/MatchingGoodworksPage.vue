<template>
  <body class="main">
  #TODO add profile picture
    <div class="container">
      <h3> {{jobpost.title}} </h3>
      {{jobpost.worktype}}
      {{jobpost.description}}
      {{jobpost.hourlyrate}}
      {{jobpost.location}}
      Job post uploaded by {{jobpost.outsourcer}} #link to profile
      <ul>
        {% for value in outsourcer_social_values.social_value_id %} #TODO what the fuck Elisabet?????!!!!! Make labels custom? look into this :)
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

