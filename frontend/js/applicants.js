const applicantsContainer = document.getElementById("applicantsContainer");

const token = localStorage.getItem("companyToken");

// Change this later to get the job ID dynamically
const jobId = 1;

getApplicants();

async function getApplicants() {

    const response = await fetch(`http://127.0.0.1:5000/company/applicants/${jobId}`, {

        headers: {
            "Authorization": `Bearer ${token}`
        }

    });

    const applicants = await response.json();

    applicants.forEach(applicant => {

        const card = document.createElement("div");
        card.className = "job-card";

        const name = document.createElement("h2");
        name.textContent = applicant.name;

        const email = document.createElement("p");
        email.textContent = "Email : " + applicant.email;

        const status = document.createElement("p");
        status.textContent = "Status : " + applicant.status;

        card.appendChild(name);
        card.appendChild(email);
        card.appendChild(status);

        applicantsContainer.appendChild(card);

    });

}