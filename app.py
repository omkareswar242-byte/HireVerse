from flask_cors import CORS
import bcrypt
import jwt
from flask import Flask , request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
CORS(app)
app.config["SECRET_KEY"] = "mysecretkey123"

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:Eswar%4009@localhost/hireverse"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    
class Company(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    company_name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    password = db.Column(db.String(100), nullable=False)

    location = db.Column(db.String(100), nullable=False)

class Job(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(100), nullable=False)

    description = db.Column(db.Text, nullable=False)

    location = db.Column(db.String(100), nullable=False)

    salary = db.Column(db.Integer, nullable=False)

    company_id = db.Column(db.Integer, nullable=False)

class Application(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, nullable=False)

    job_id = db.Column(db.Integer, nullable=False)

    status = db.Column(db.String(50), default="Applied")

@app.route("/")
def home():
    return "Flask Connected to MySQL Successfully!"

@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()
    
    alread_exists = User.query.filter_by(email = data["email"]).first()
    
    if alread_exists :
        return {
            "message" : "Email alreay exists"
        },409
   

    user = User(
    name=data["name"],
    email=data["email"],
    password=bcrypt.hashpw(
        data["password"].encode("utf-8"),
        bcrypt.gensalt()).decode("utf-8")
        )

    db.session.add(user)
    db.session.commit()

    return {
        "message": "User Registered Successfully"
    }, 201
    
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    user = User.query.filter_by(email =data["email"]).first()
    
    if not user:
        return{
            "message" :"User not found"
        }, 404
        
    if not bcrypt.checkpw(
    data["password"].encode("utf-8"),
    user.password.encode("utf-8")):
        return {
        "message": "Invalid Password"
            }, 401
    
    token = jwt.encode(
    {
        "user_id": user.id,
        "email": user.email
    },
    app.config["SECRET_KEY"],
    algorithm="HS256"
)

    return {
    "message": "Login Successful",
    "token": token
    }, 200

@app.route("/profile", methods=["GET"])
def profile():

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {
            "message": "Token is missing"
        }, 401

    token = auth_header.split(" ")[1]

    try:
        data = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        return {
            "message": "Access Granted",
            "user": data
        }, 200

    except jwt.ExpiredSignatureError:
        return {
            "message": "Token Expired"
        }, 401

    except jwt.InvalidTokenError:
        return {
            "message": "Invalid Token"
        }, 401

@app.route("/users", methods=["GET"])
def get_users():

    users = User.query.all()

    result = []

    for user in users:
        result.append({
            "id": user.id,
            "name": user.name,
            "email": user.email
        })

    return result

@app.route("/company/register", methods=["POST"])
def company_register():

    data = request.get_json()

    company = Company.query.filter_by(email=data["email"]).first()

    if company:
        return {
            "message": "Company already exists"
        }, 409

    hashed_password = bcrypt.hashpw(
        data["password"].encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    company = Company(
        company_name=data["company_name"],
        email=data["email"],
        password=hashed_password,
        location=data["location"]
    )

    db.session.add(company)
    db.session.commit()

    return {
        "message": "Company Registered Successfully"
    }, 201
@app.route("/company/login", methods=["POST"])
def company_login():

    data = request.get_json()

    company = Company.query.filter_by(email=data["email"]).first()

    if not company:
        return {
            "message": "Company not found"
        }, 404

    if not bcrypt.checkpw(
        data["password"].encode("utf-8"),
        company.password.encode("utf-8")
    ):
        return {
            "message": "Invalid Password"
        }, 401

    token = jwt.encode(
        {
            "company_id": company.id,
            "email": company.email
        },
        app.config["SECRET_KEY"],
        algorithm="HS256"
    )

    return {
        "message": "Login Successful",
        "token": token
    }, 200

@app.route("/jobs", methods=["POST"])
def create_job():

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {
            "message": "Token Missing"
        }, 401

    token = auth_header.split(" ")[1]

    try:

        company = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        data = request.get_json()

        job = Job(
            title=data["title"],
            description=data["description"],
            location=data["location"],
            salary=data["salary"],
            company_id=company["company_id"]
        )

        db.session.add(job)
        db.session.commit()

        return {
            "message": "Job Created Successfully"
        }, 201

    except jwt.InvalidTokenError:
        return {
            "message": "Invalid Token"
        }, 401

@app.route("/jobs", methods=["GET"])
def get_jobs():

    jobs = Job.query.all()

    result = []

    for job in jobs:
        result.append({
            "id": job.id,
            "title": job.title,
            "description": job.description,
            "location": job.location,
            "salary": job.salary,
            "company_id": job.company_id
        })

    return result
@app.route("/jobs/<int:id>", methods=["PUT"])
def update_job(id):

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {"message": "Token Missing"}, 401

    token = auth_header.split(" ")[1]

    try:
        company = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        job = Job.query.get(id)

        if not job:
            return {"message": "Job Not Found"}, 404

        if job.company_id != company["company_id"]:
            return {"message": "Access Denied"}, 403

        data = request.get_json()

        job.title = data["title"]
        job.description = data["description"]
        job.location = data["location"]
        job.salary = data["salary"]

        db.session.commit()

        return {"message": "Job Updated Successfully"}

    except jwt.InvalidTokenError:
        return {"message": "Invalid Token"}, 401

@app.route("/jobs/<int:id>", methods=["DELETE"])
def delete_job(id):

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {"message": "Token Missing"}, 401

    token = auth_header.split(" ")[1]

    try:
        company = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        job = Job.query.get(id)

        if not job:
            return {"message": "Job Not Found"}, 404

        if job.company_id != company["company_id"]:
            return {"message": "Access Denied"}, 403

        db.session.delete(job)
        db.session.commit()

        return {"message": "Job Deleted Successfully"}

    except jwt.InvalidTokenError:
        return {"message": "Invalid Token"}, 401

@app.route("/apply/<int:job_id>", methods=["POST"])
def apply_job(job_id):

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {"message": "Token Missing"}, 401

    token = auth_header.split(" ")[1]

    try:
        user = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        job = Job.query.get(job_id)

        if not job:
            return {"message": "Job Not Found"}, 404

        existing = Application.query.filter_by(
            user_id=user["user_id"],
            job_id=job_id
        ).first()

        if existing:
            return {"message": "Already Applied"}, 409

        application = Application(
            user_id=user["user_id"],
            job_id=job_id
        )

        db.session.add(application)
        db.session.commit()

        return {"message": "Applied Successfully"}, 201

    except jwt.InvalidTokenError:
        return {"message": "Invalid Token"}, 401

@app.route("/my-applications", methods=["GET"])
def my_applications():

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {"message": "Token Missing"}, 401

    token = auth_header.split(" ")[1]

    try:
        user = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        applications = Application.query.filter_by(
            user_id=user["user_id"]
        ).all()

        result = []

        for application in applications:

            job = Job.query.get(application.job_id)

            result.append({
                "application_id": application.id,
                "job_id": job.id,
                "title": job.title,
                "location": job.location,
                "salary": job.salary,
                "status": application.status
            })

        return result

    except jwt.InvalidTokenError:
        return {"message": "Invalid Token"}, 401
@app.route("/company/applicants/<int:job_id>", methods=["GET"])
def company_applicants(job_id):

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {"message": "Token Missing"}, 401

    token = auth_header.split(" ")[1]

    try:
        company = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        job = Job.query.get(job_id)

        if not job:
            return {"message": "Job Not Found"}, 404

        if job.company_id != company["company_id"]:
            return {"message": "Access Denied"}, 403

        applications = Application.query.filter_by(job_id=job_id).all()

        result = []

        for application in applications:

            user = User.query.get(application.user_id)

            result.append({
                "user_id": user.id,
                "name": user.name,
                "email": user.email,
                "status": application.status
            })

        return result

    except jwt.InvalidTokenError:
        return {"message": "Invalid Token"}, 401

@app.route("/company/jobs", methods=["GET"])
def company_jobs():

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return {"message": "Token Missing"}, 401

    token = auth_header.split(" ")[1]

    try:

        company = jwt.decode(
            token,
            app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        jobs = Job.query.filter_by(
            company_id=company["company_id"]
        ).all()

        result = []

        for job in jobs:

            result.append({
                "id": job.id,
                "title": job.title,
                "description": job.description,
                "location": job.location,
                "salary": job.salary
            })

        return result, 200

    except jwt.InvalidTokenError:
        return {"message": "Invalid Token"}, 401
    
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)