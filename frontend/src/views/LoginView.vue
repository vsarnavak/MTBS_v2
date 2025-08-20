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
                    <h4 class="text-center">Login</h4>
                </div>
                <div class="card-body">
                    <form @submit="onSubmit" action="/login">
                        <label>Username:</label>
                        <input type="username" v-model="username" placeholder='Enter username' required>

                        <label>Password:</label>
                        <input type="password" v-model="password" placeholder='Enter password' required>
                        <br>
                        <div class="justify">
                        <button type="submit" class = "btn btn-dark">
                        Login
                        </button>
                        </div>
                        <br>
                        <router-link to="/signup">
                            Don't have an account? Register now!
                        </router-link>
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
  import axios from 'axios';

  export default {
  
    data() {
        return {
            username: '',
            password: ''
        }
    },
    methods: {
 
    async onSubmit(e) {
        e.preventDefault();
        let x = JSON.stringify({ username: this.username, password: this.password });
        console.log(x);

        try {
        const data = await axios.post('http://127.0.0.1:5000/login', x, {headers:{"Content-Type" : "application/json"}}) 

        console.log(data.data.token)
        if (data.data.msg) {
          alert('Wrong username/password! Please try again')
          return
        }
        
        localStorage.setItem('token', data.data.token)

        console.log(data.token)
        this.$router.push('/')
      } catch (e) {
        console.log(e)
      }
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
  