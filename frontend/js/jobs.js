const jobsContainer = document.getElementById("jobsContainer");

async function getJobs() {

    const response = await fetch("http://127.0.0.1:5000/jobs");

    const jobs = await response.json();

    jobs.forEach(job => {

    const card = document.createElement("div");

    card.className = "job-card";

    jobsContainer.appendChild(card);


    const title = document.createElement("h2");

    title.textContent = job.title;

    card.appendChild(title);


    const location = document.createElement("p");

    location.textContent = "Location: " + job.location;

    card.appendChild(location);
    const salary = document.createElement("p");

    salary.textContent = "Salary: ₹" + job.salary;

    card.appendChild(salary);


    const description = document.createElement("p");

    description.textContent = job.description;

    card.appendChild(description);


    const applyButton = document.createElement("button");

    applyButton.textContent = "Apply";

    applyButton.addEventListener("click", () => {

    applyJob(job.id);

    });

    card.appendChild(applyButton);

});

}

getJobs();


async function applyJob(jobId){

    const token = localStorage.getItem("token");

    console.log("Token from LocalStorage:", token);

    const response = await fetch(`http://127.0.0.1:5000/apply/${jobId}`, {

        method: "POST",

        headers: {
            "Authorization": `Bearer ${token}`
        }

    });

    console.log("Response Status:", response.status);

    const data = await response.json();

    if(response.ok){

    alert(data.message);

    window.location.href = "applications.html";

    }else{

    alert(data.message);

}

}