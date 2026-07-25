const applicationsContainer = document.getElementById("applicationsContainer");

getApplications();

async function getApplications(){

    const token = localStorage.getItem("token");

    const response = await fetch("http://127.0.0.1:5000/my-applications",{

        headers:{
            "Authorization":`Bearer ${token}`
        }

    });

    const applications = await response.json();

    console.log(applications);

    applications.forEach(application=>{

        const card=document.createElement("div");
        card.className="job-card";

        const title=document.createElement("h2");
        title.textContent=application.title;

        const location=document.createElement("p");
        location.textContent="Location : "+application.location;

        const salary=document.createElement("p");
        salary.textContent="Salary : ₹"+application.salary;

        const status=document.createElement("p");
        status.textContent="Status : "+application.status;

        card.appendChild(title);
        card.appendChild(location);
        card.appendChild(salary);
        card.appendChild(status);

        applicationsContainer.appendChild(card);

    });

}