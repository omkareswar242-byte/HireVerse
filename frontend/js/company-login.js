const form = document.getElementById("companyLoginForm");

form.addEventListener("submit", companyLogin);

async function companyLogin(event){

    event.preventDefault();

    const email = document.getElementById("email").value;

    const password = document.getElementById("password").value;

    const response = await fetch("http://127.0.0.1:5000/company/login",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            email,
            password
        })

    });

    const data = await response.json();

    if(response.ok){

        localStorage.setItem("companyToken",data.token);

        alert(data.message);

        window.location.href="company-dashboard.html";

    }else{

        alert(data.message);

    }

}