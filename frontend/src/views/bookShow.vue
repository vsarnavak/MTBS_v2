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

    <div class="container-fluid">
        <div class="col-6 col-md-4 col-sm-8 my-auto align-items-center">
            <div v-for="s in show" class="card" style="margin-top: 20px">
                <div class="card-header">
                    <h4 class="text-center">Details</h4>
                </div>
                <div v-for="v in venue" class="card-body" style="margin-top: 20px;margin-left: 30px;margin-right: 20px;">
                    <p>Movie                       : {{s.name}}</p>
                    <p>Description                 : {{s.desc}}</p>
                    <p>Venue                       : {{v.name}}</p>
                    <p>Date                        : {{s.date}}</p>
                    <p>Timing                      : {{s.time}}</p>
                    <p>Number of tickets available : {{s.available_seats}}</p>
                    <p>Cost of one ticket          : {{s.price}}</p>
                </div>
            </div>
        </div>
    </div>
  
    <div class="container-fluid">
    <div class="col-6 col-md-4 col-sm-8 my-auto">
        <div class="card" style="margin-top: 20px">
            <div class="card-header">
                <h4 class="text-center">Select number of tickets</h4>
            </div>
            <div v-for="s in show" class="card-body" style="">
                <form @submit="onSubmit">
                    <label>Tickets:</label>
                    <input type="number" v-model="tickets" @input="() => { if (tickets > s.available_seats || tickets < 0) { tickets = s.available_seats }}" placeholder='Enter number of tickets' required>

                    <br>
                    <div class="justify">
                    <button type="submit" class = "btn btn-dark">
                    Book
                    </button>
                    </div>
                </form>
            </div>
    </div>
</div>
</div>
<div v-if="check" class="container-fluid r">
    <div v-for="s in show" class="col-6 col-md-4 col-sm-8 my-auto align-items-center">
        <div v-for="v in venue" class="card" style="margin-top: 20px;">
            <div class="card-header">
                <h4 class="text-center">{{s.name}}</h4>
            </div>
            <div :tickets = tickets :cost = cost class="card-body" style="margin-top: 20px;margin-left: 30px;margin-right: 20px;">
                <p>Movie                       : {{s.name}}</p>
                <p>Venue                       : {{v.name}}</p>
                <p>Date                        : {{s.date}}</p>
                <p>Timing                      : {{s.time}}</p>
                <p>Number of tickets : {{tickets}}</p>
                <p>Total cost        : {{cost}}</p>
                <form @submit = 'bookTicket'>
                    <button type="submit" class = "btn btn-dark">
                        Confirm Booking
                    </button>
                </form>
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
        tickets: '',
        check: '',
        cost: '',
        venue: [],
        show: [],
      };
    },
    mounted() {
      this.getData();
    },
    methods: {
        async bookTicket(e) {
            e.preventDefault()
            const show_id = this.$route.params.show_id
            const cost = this.cost
            const tickets = this.tickets
            let x = JSON.stringify({"t" : this.tickets});
            const url = `http://127.0.0.1:5000/book/${show_id}/${tickets}/${cost}`
            axios.post(url, x, {headers:{Authorization: localStorage.getItem('token')}}).then(response => { console.log(response);})
            .catch(e => {console.log(e)})
            await this.$router.push('/')
            
        },
        onSubmit(e) {
            e.preventDefault()
            console.log(this.tickets)
            this.check = 1
            this.cost = this.tickets*this.show[0].price
            console.log(this.cost)
        },
        getData() {
            const show_id = this.$route.params.show_id
            const url = `http://127.0.0.1:5000/venue/${show_id}`
            axios
            .get(url, { headers: {Authorization: localStorage.getItem('token')} })
            .then((response) => {
                this.venue = response.data;
            })
            .catch((er) => {
                console.log(er.response.data);
            });
            
            const url2 =  `http://127.0.0.1:5000/show/${show_id}`
            axios
            .get(url2, { headers: {Authorization: localStorage.getItem('token')} })
            .then((response) => {
                this.show = response.data;
            })
            .catch((er) => {
                console.log(er.response.data);
            });
      }
    },
  };
  </script>
  
  <style></style>