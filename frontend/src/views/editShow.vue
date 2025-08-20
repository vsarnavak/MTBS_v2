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
                    <h4 class="text-center">Edit Show</h4>
                </div>
                <div class="card-body">
                    <form @submit="onSubmit" method="POST">
                        <label>Name:</label>
                        <input type="text" v-model="name" placeholder='Enter name' required>

                        <label>Tags:</label>
                        <input type="text" v-model="tags" placeholder='Enter place' required>

                        <label>Date:</label>
                        <input type="date" v-model="date" placeholder='Enter date' required>

                        <label>Time:</label>
                        <input type="text" v-model="time" placeholder='Enter time' required>

                        <label>Price:</label>
                        <input type="number" v-model="price" placeholder='Enter price' required>

                        <label>Description:</label>
                        <input type="text" v-model="desc" placeholder='Enter description' required>

                        <label>Seats:</label>
                        <input type="number" v-model="seats" placeholder='Enter seats' required>

                        <label>Rating:</label>
                        <input type="number" v-model="rating" placeholder='Enter rating' required>

                        <label>Image:</label>
                        <input type="file" @change="imgf">

                        
                        <br>
                        <div class="justify">
                        <button type="submit" class = "btn btn-dark">
                        Confirm
                        </button>
                        </div>
                        <form @submit="deleteShow" id="form2" style="padding: 0px;padding-top: 15px;border-radius: 0px;" method="POST"> 
                        <a onclick="return confirm('Do you want to delete the show?');" title="Delete Show">
                        <button type="submit"  class = "btn btn-danger">
                        Delete
                        </button>
                        </a>
                    </form>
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
            tags: '',
            time: '',
            price: '',
            desc: '',
            seats: '',
            rating: '',
            img : null
        }
    },
    methods: {
        async onSubmit(e) {
            e.preventDefault()
            const x = new FormData();
            x.append('name', this.name);
            x.append('tags', this.tags);
            x.append('time', this.time);
            x.append('date', this.date);
            x.append('price', this.price);
            x.append('desc', this.desc);
            x.append('seats', this.seats);
            x.append('rating', this.rating);
            x.append('img', this.img);
            
            console.log(x)
            const show_id = this.$route.params.show_id
            const url = `http://127.0.0.1:5000/edit_show/${show_id}`
            axios.post(url, x, {headers:{"Content-Type" : "multipart/form-data", Authorization: localStorage.getItem('admin_token')}}).then(response => { console.log(response);this.$router.push('/admin')})
            .catch(e => {console.log(e)})
    },
    imgf(e) {
      this.img = e.target.files[0];
    },
    async deleteShow(e) {
                e.preventDefault()
                const show_id = this.$route.params.show_id
                const url = `http://127.0.0.1:5000/delete_show/${show_id}`
                console.log('hi')
                let x = JSON.stringify({"msg" : "hi"});
                axios.post(url, x, {headers:{"Content-Type" : "application/json", Authorization: localStorage.getItem('admin_token')}}).then(response => { console.log(response);this.$router.push('/admin')})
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
  