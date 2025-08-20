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
            <a class="nav-link" style="color: rgb(54, 98, 221);" href="/logout">Logout</a>
        </ul>
        </div>
      </nav>
  
<main v-for="booking in bookings" class="container mt-5" style="max-width: 500px;">
    <div v-for="show in shows" class="container text-white d-flex justify-content-center align-items-center gap-5 flex-wrap flex-column">
                <div v-if="booking.show_id == show.id" class="mb-5 bg-info text-dark p-5 rounded">
                    <h1 class="display-4">{{show.name}} </h1>
                    <div class="d-flex gap-2">
                        <img class="w-100" :src="getimg(show.img_dest)" alt="">
                    </div>
                    <p class="text-white bg-dark link-dark fw-bolder p-2 border border-dark" target="_blank" href="#">
                        {{show.desc}}</p>
                    <p>Venue             : {{booking.venue_name}}</p>    
                    <p>Timing            : {{show.time}}</p>
                    <p>Number of tickets : {{booking.number_of_tickets}}</p>
                    <p>Total cost        : {{booking.price}}</p>
                </div>
    </div>



</main>
  
  </body>
  
  </template>
  <script>
  import axios from "axios";
  
  export default {
    data() {
      return {
        bookings: [],
        shows: [],
      };
    },
    mounted() {
      this.getData();
    },
    methods: {
        getData() {
            axios
            .get("http://127.0.0.1:5000/profile", { headers: {Authorization: localStorage.getItem('token')} })
            .then((response) => {
                this.bookings = response.data;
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
      },
      getimg(i) {
        return `data:image/png;base64,${i}`
      }
    },
  };
  </script>
  
  <style></style>