const jobForm = document.getElementById("jobForm");
const jobsContainer = document.getElementById("jobsContainer");

let editingJobId = null;

jobForm.addEventListener("submit", createJob);

getCompanyJobs();

async function createJob(event) {

    event.preventDefault();

    const title = document.getElementById("title").value;
    const description = document.getElementById("description").value;
    const location = document.getElementById("location").value;
    const salary = document.getElementById("salary").value;

    const token = localStorage.getItem("companyToken");

    const url = editingJobId
        ? `http://127.0.0.1:5000/jobs/${editingJobId}`
        : "http://127.0.0.1:5000/jobs";

    const method = editingJobId ? "PUT" : "POST";

    const response = await fetch(url, {

        method: method,

        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },

        body: JSON.stringify({
            title,
            description,
            location,
            salary
        })

    });

    const data = await response.json();

    alert(data.message);

    editingJobId = null;

    jobForm.reset();

    getCompanyJobs();

}

async function getCompanyJobs() {

    jobsContainer.innerHTML = "";

    const token = localStorage.getItem("companyToken");

    const response = await fetch("http://127.0.0.1:5000/company/jobs", {

        headers: {
            "Authorization": `Bearer ${token}`
        }

    });

    const jobs = await response.json();

    jobs.forEach(job => {

        const card = document.createElement("div");
        card.className = "job-card";

        const title = document.createElement("h2");
        title.textContent = job.title;

        const description = document.createElement("p");
        description.textContent = job.description;

        const location = document.createElement("p");
        location.textContent = "Location : " + job.location;

        const salary = document.createElement("p");
        salary.textContent = "Salary : ₹" + job.salary;

        const edit = document.createElement("button");
        edit.textContent = "Edit";

        edit.addEventListener("click", () => {

            document.getElementById("title").value = job.title;
            document.getElementById("description").value = job.description;
            document.getElementById("location").value = job.location;
            document.getElementById("salary").value = job.salary;

            editingJobId = job.id;

        });

        const del = document.createElement("button");
        del.textContent = "Delete";

        del.addEventListener("click", () => {

            deleteJob(job.id);

        });

        const applicants = document.createElement("button");
        applicants.textContent = "Applicants";

        applicants.addEventListener("click", () => {

            window.location.href = `applicants.html?jobId=${job.id}`;

        });

        card.appendChild(title);
        card.appendChild(description);
        card.appendChild(location);
        card.appendChild(salary);
        card.appendChild(edit);
        card.appendChild(del);
        card.appendChild(applicants);

        jobsContainer.appendChild(card);

    });

}

async function deleteJob(jobId) {

    const token = localStorage.getItem("companyToken");

    const response = await fetch(`http://127.0.0.1:5000/jobs/${jobId}`, {

        method: "DELETE",

        headers: {
            "Authorization": `Bearer ${token}`
        }

    });

    const data = await response.json();

    alert(data.message);

    getCompanyJobs();

}