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
            <li class="nav-item">
              <a class="nav-link" href="/profile">Profile</a>
            </li>
          </ul>
          <ul class="navbar-nav ml-auto">
            <input type="text" style="float: right;padding: 6px;border: none;margin-right: 16px;font-size: 17px;" v-model="search" placeholder='Search here...'>
            <button @click="searchf" style="margin-right:20px" class = "btn btn-light">Search</button>
            <a class="nav-link" style="color: rgb(54, 98, 221)" href="/login">Login</a>
          </ul>
        </div>
      </nav>
  
      <h1>'{{ this.$route.params.search_value }}' in Shows</h1>

  <div v-for="venue in venues" class = "card" style="margin-top: 15px;margin-left: 15px;margin-right: 15px;margin-bottom: 15px;">
      <div class="card-header text-center" style="padding: 25px 25px 25px 25px;">
          <h4 class="text-center">{{ venue.name }}</h4>
      </div>
      <div class="card-body" style="display: flex;flex-wrap: wrap;width:100%;">
              <h4 v-if="!shows" class="text-center">No Shows created</h4>
          <template v-for="show in shows">
              <div v-if="show.name.includes(this.$route.params.search_value) && show.venue_id == venue.id" class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
              <div class="card-header text-center">
                  <h4>{{ show.name }}</h4>
              </div>
              <div class="card-body">
                  <div class="d-flex gap-2">
                    <img class="w-100" :src="getimg(show.img_dest)" alt="">
                  </div>
                  <div class="text-center" style="margin-top:30px;">
                    <div v-if="show.available_seats == 0">
                        <p>House full!</p>
                        </div>
                    <div v-else>
                      <router-link :to="`/book_show/${show.id}`">
                          <button type="submit" class = "btn btn-dark">
                              Book now
                          </button>
                      </router-link>
                      </div>
                  </div>
              </div>
          </div>
          </template>
  
      </div>
          
  
  </div>

  <h1>'{{ this.$route.params.search_value }}' in Tags</h1>

  <div v-for="venue in venues" class = "card" style="margin-top: 15px;margin-left: 15px;margin-right: 15px;margin-bottom: 15px;">
      <div class="card-header text-center" style="padding: 25px 25px 25px 25px;">
          <h4 class="text-center">{{ venue.name }}</h4>
      </div>
      <div class="card-body" style="display: flex;flex-wrap: wrap;width:100%;">
              <h4 v-if="!shows" class="text-center">No Shows created</h4>
          <template v-for="show in shows">
              <div v-if="show.tags.includes(this.$route.params.search_value) && show.venue_id == venue.id" class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
              <div class="card-header text-center">
                  <h4>{{ show.name }}</h4>
              </div>
              <div class="card-body">
                  <div class="d-flex gap-2">
                    <img class="w-100" :src="getimg(show.img_dest)" alt="">
                  </div>
                  <div class="text-center" style="margin-top:30px;">
                    <div v-if="show.available_seats == 0">
                        <p>House full!</p>
                        </div>
                    <div v-else>
                      <router-link :to="`/book_show/${show.id}`">
                          <button type="submit" class = "btn btn-dark">
                              Book now
                          </button>
                      </router-link>
                      </div>
                  </div>
              </div>
          </div>
          </template>
  
      </div>
          
  
  </div>

  <h1>'{{ this.$route.params.search_value }}' in Ratings</h1>

  <div v-for="venue in venues" class = "card" style="margin-top: 15px;margin-left: 15px;margin-right: 15px;margin-bottom: 15px;">
      <div class="card-header text-center" style="padding: 25px 25px 25px 25px;">
          <h4 class="text-center">{{ venue.name }}</h4>
      </div>
      <div class="card-body" style="display: flex;flex-wrap: wrap;width:100%;">
              <h4 v-if="!shows" class="text-center">No Shows created</h4>
          <template v-for="show in shows">
              <div v-if="show.rating == this.$route.params.search_value && show.venue_id == venue.id" class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
              <div class="card-header text-center">
                  <h4>{{ show.name }}</h4>
              </div>
              <div class="card-body">
                  <div class="d-flex gap-2">
                    <img class="w-100" :src="getimg(show.img_dest)" alt="">
                  </div>
                  <div class="text-center" style="margin-top:30px;">
                    <div v-if="show.available_seats == 0">
                        <p>House full!</p>
                        </div>
                    <div v-else>
                      <router-link :to="`/book_show/${show.id}`">
                          <button type="submit" class = "btn btn-dark">
                              Book now
                          </button>
                      </router-link>
                      </div>
                  </div>
              </div>
          </div>
          </template>
  
      </div>
          
  
  </div>


  <h1>'{{ this.$route.params.search_value }}' in Venues</h1>

  <div v-for="venue in venues" class = "card" style="margin-top: 15px;margin-left: 15px;margin-right: 15px;margin-bottom: 15px;">
      <div class="card-header text-center" style="padding: 25px 25px 25px 25px;">
          <h4 class="text-center">{{ venue.name }}</h4>
      </div>
      <div v-if="venue.name.includes(this.$route.params.search_value)" class="card-body" style="display: flex;flex-wrap: wrap;width:100%;">
          <template v-for="show in shows">
              <div v-if="show.venue_id == venue.id" class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
              <div class="card-header text-center">
                  <h4>{{ show.name }}</h4>
              </div>
              <div class="card-body">
                  <div class="d-flex gap-2">
                    <img class="w-100" :src="getimg(show.img_dest)" alt="">
                  </div>
                  <div class="text-center" style="margin-top:30px;">
                    <div v-if="show.available_seats == 0">
                        <p>House full!</p>
                        </div>
                    <div v-else>
                      <router-link :to="`/book_show/${show.id}`">
                          <button type="submit" class = "btn btn-dark">
                              Book now
                          </button>
                      </router-link>
                      </div>
                  </div>
              </div>
          </div>
          </template>
  
      </div>
          
  
  </div>

  <h1>'{{ this.$route.params.search_value }}' in Locations</h1>

  <div v-for="venue in venues" class = "card" style="margin-top: 15px;margin-left: 15px;margin-right: 15px;margin-bottom: 15px;">
      <div class="card-header text-center" style="padding: 25px 25px 25px 25px;">
          <h4 class="text-center">{{ venue.name }}</h4>
      </div>
      <div v-if="venue.place.includes(this.$route.params.search_value)" class="card-body" style="display: flex;flex-wrap: wrap;width:100%;">
          <template v-for="show in shows">
              <div v-if="show.venue_id == venue.id" class="card" style="width:32.5%;margin-top: 5px;margin-left: 5px;margin-right: 5px;margin-bottom: 5px;">
              <div class="card-header text-center">
                  <h4>{{ show.name }}</h4>
              </div>
              <div class="card-body">
                  <div class="d-flex gap-2">
                    <img class="w-100" :src="getimg(show.img_dest)" alt="">
                  </div>
                  <div class="text-center" style="margin-top:30px;">
                    <div v-if="show.available_seats == 0">
                        <p>House full!</p>
                        </div>
                    <div v-else>
                      <router-link :to="`/book_show/${show.id}`">
                          <button type="submit" class = "btn btn-dark">
                              Book now
                          </button>
                      </router-link>
                      </div>
                  </div>
              </div>
          </div>
          </template>
  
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
        search: '',
      };
    },
    mounted() {
      this.getData();
    },
    methods: {
      getData() {
        axios
          .get("http://127.0.0.1:5000/venues", { headers: {Authorization: localStorage.getItem('token')} })
          .then((response) => {
            this.venues = response.data;
          })
          .catch((er) => {
            console.log(er.response.data);
          });
  
        axios
          .get("http://127.0.0.1:5000/shows", { headers: {Authorization: localStorage.getItem('token')} })
          .then((response) => {
            this.shows = response.data;
          })
          .catch((er) => {
            console.log(er.response.data);
          });
          this.search_value = this.$route.params.search_value
          console.log(this.search_value)
          console.log(this.$route.params.search_value)
      },
      getimg(i) {
        return `data:image/png;base64,${i}`
      },
      searchf() {
          const data = this.search
          const url = `/search/${data}`
          this.$router.push(url)
      }
    },
  };
  </script>
  
  <style></style>