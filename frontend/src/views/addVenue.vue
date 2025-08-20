<template>
    <html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Login</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"
          integrity="sha384-ggOyR0iXCbMQv3Xipma34MD+dH/1fQ784/j6cY/iJTQUOhcWr7x9JvoRxT2MZw1T" crossorigin="anonymous">
</head>
<body>

<div class="container-fluid">

    <div class="vh-100 row h-100 justify-content-center align-items-center">
        <div class="col-6 col-md-4 col-sm-8 my-auto">
            <div class="card justify-content-center">
                <div class="card-header">
                    <h4 class="text-center">Add Venue</h4>
                </div>
                <div class="card-body">
                    <form @submit="onSubmit" method="POST" action="/add_venue">
                        <label>Name:</label>
                        <input type="text" v-model="name" placeholder='Enter name' required>

                        <label>Place:</label>
                        <input type="text" v-model="place" placeholder='Enter place' required>

                        <label>Location:</label>
                        <input type="text" v-model="location" placeholder='Enter location' required>

                        <label>Capacity:</label>
                        <input type="number" v-model="capacity" placeholder='Enter capacity' required>
                        <br>
                        <div class="justify">
                        <button type="submit" class = "btn btn-dark">
                        Add
                        </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>

</div>


</body>
</html>
</template>
  
  <script>
  import axios from 'axios'
  export default {
  
    data() {
        return {
            name: '',
            place: '',
            location: '',
            capacity: ''
        }
    },
    methods: {
        async onSubmit(e) {
            e.preventDefault()
            let x = JSON.stringify({"name" : this.name, "place" : this.place, "location" : this.location, "capacity" : this.capacity});
            console.log(x)
            axios.post('http://127.0.0.1:5000/add_venue', x, {headers:{"Content-Type" : "application/json", Authorization: localStorage.getItem('admin_token')}}).then(response => { console.log(response);this.$router.push('/admin')})
            .catch(e => {console.log(e)})
    }
  }
}
  </script>
  
  <style>
  form {
    max-width: 420px;
    background: white;
    text-align: left;
    padding: 40px;
    border-radius: 10px;
  }
  label {
    color: #414141;
    display: inline-block;
    font-size: 0.6em;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: bold;
  }
  input {
    display: block;
    padding: 10px 6px;
    width: 100%;
    box-sizing: border-box;
    border: none;
    border-bottom: 1px solid #ddd;
    color: #555;
  }
  </style>
  