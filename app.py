from flask import Flask,render_template,request,redirect,flash
from projects_data import projects

app=Flask(__name__)
app.secret_key='random123'

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/projects")
def projects_page():
    return render_template("projects.html",projects=projects)

@app.route("/contact",methods=["GET","POST"])
def contact():
    if request.method=="POST":
        name=request.form.get("name")
        email=request.form.get("email")
        message=request.form.get("message")

        flash("Message sent successfully!","success")
        return redirect("/contact")
    return render_template("contact.html")