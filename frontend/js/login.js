const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", loginUser);

async function loginUser(event){

    event.preventDefault();

    const email = document.getElementById("email").value;

    const password = document.getElementById("password").value;

    const response = await fetch("http://127.0.0.1:5000/login",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            email:email,

            password:password

        })

    });

    const data = await response.json();

    if(response.ok){

    localStorage.setItem("token", data.token);

    alert(data.message);

    window.location.href = "jobs.html";

}
else{

    alert(data.message);

}

}