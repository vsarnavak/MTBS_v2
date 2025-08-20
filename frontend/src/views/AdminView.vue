<template>
  <head>
    <meta charset="UTF-8" />
    <title>W-Cinemas</title>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <link
      rel="stylesheet"
      href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"
      integrity="sha384-ggOyR0iXCbMQv3Xipma34MD+dH/1fQ784/j6cY/iJTQUOhcWr7x9JvoRxT2MZw1T"
      crossorigin="anonymous"
    />
  </head>
  <body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
      <a class="navbar-brand" href="#">W-Cinemas</a>
      <button
        class="navbar-toggler"
        type="button"
        data-toggle="collapse"
        data-target="#navbarNav"
        aria-controls="navbarNav"
        aria-expanded="false"
        aria-label="Toggle navigation"
      >
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav">
          <li class="nav-item">
            <a class="nav-link" href="/">Home</a>
          </li>
        </ul>
        <ul class="navbar-nav ml-auto">
          <button @click="logout" class="btn btn-dark">Logout</button>
        </ul>
      </div>
    </nav>

<div v-for="venue in venues" class = "card" style="margin-top: 15px;margin-left: 15px;margin-right: 15px;margin-bottom: 15px;">
    <div class="card-header text-center" style="padding: 25px 25px 25px 25px;">
        <h4 class="text-center">{{ venue.name }}</h4>
        <router-link :to="`/edit_venue/${venue.id}`">
            <button type="submit" class = "btn btn-dark" style="margin-left: 15px;margin-right: 15px;">
                Actions
            </button>
        </router-link>
            <button @click="export_csv(venue.id);" type="submit" class = "btn btn-dark" style="margin-left: 15px;margin-right: 15px;">
                Export
            </button>

    </div>
    <div class="card-body" style="display: flex;flex-wrap: wrap;width:100%;">
            <h4 v-if="!shows" class="text-center">No Shows created</h4>
        <template v-for="show in shows">
            <div v-if="show.venue_id == venue.id" class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
            <div class="card-header text-center">
                <h4>{{ show.name }}</h4>
            </div>
            <div class="card-body">
                <div class="d-flex gap-2">
                    <img class="w-100" :src="getimg(show.img_dest)" alt="">
                </div>
                <div class="text-center" style="margin-top:10px">
                    <router-link :to="`/edit_show/${show.id}`">
                        <button type="submit" class = "btn btn-dark">
                            Actions
                        </button>
                    </router-link>
                </div>
            </div>
        </div>
        </template>   
        <div class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
            <div class="card-body text-center">
                <router-link :to="`/add_show/${venue.id}`">
                    <img style="width:4rem; border-radius:100px;" class="card-img-top img-fluid" src="../assets/plus.png">
                </router-link>
            </div>
        </div>

    </div>
        

</div>

<div class="container-fluid">
    <div class="vh-100 row h-100 justify-content-center">
        <div class="col-8 col-md-1 col-sm-20">
                <div class="d-flex align-items-center" style="height:200px;">
                    <div class="text-center">
                        <router-link :to="`/add_venue`">
                            <img style="width:4rem; border-radius:100px;" class="card-img-top img-fluid" src="../assets/plus.png">
                        </router-link>
                    </div>
                </div>
        </div>
    </div>
</div>


</body>

</template>
<script>
import axios from "axios";

export default {
  data() {
    return {
      venues: [],
      shows: [],
      venue_id: '',
    };
  },
  mounted() {
    this.getData();
  },
  methods: {
    getData() {
      if (localStorage.getItem('admin_token')){
      axios
        .get("http://127.0.0.1:5000/venues", { headers: {Authorization: localStorage.getItem('admin_token')} })
        .then((response) => {
          this.venues = response.data;
        })
        .catch((er) => {
          console.log(er);
        });

      axios
        .get("http://127.0.0.1:5000/shows", { headers: {Authorization: localStorage.getItem('admin_token')} })
        .then((response) => {
          this.shows = response.data;
        })
        .catch((er) => {
          console.log(er);
        });}
        else {this.$router.push('/login')}
    },
    refreshComponent() {
      this.$router.go(0);
    },
    export_csv(id) {
      const venue_id = id
      const url = `http://127.0.0.1:5000/export_csv/${venue_id}`
      let x = JSON.stringify({"msg" : "hi"});
      axios.post(url, x, {headers:{"Content-Type" : "application/json", Authorization: localStorage.getItem('admin_token')}}).then(response => { console.log(response);this.$router.push('/admin')})
      .catch(e => {console.log(e)})
    },
    getimg(i) {
        return `data:image/png;base64,${i}`
    },
    update_id(id){
        this.venue_id = id
    },

    logout() {
      localStorage.removeItem('admin_token')
      this.$router.go(0)
    }
  },
};
</script>

<style></style>
