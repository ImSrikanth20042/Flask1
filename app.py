from flask import Flask, redirect, url_for, render_template, request, session, flash
from datetime import timedelta

app = Flask(__name__)
app.secret_key = "AbracaDabra"
app.permanent_session_lifetime = timedelta(minutes=5)

@app.route("/")
def home():
    return render_template("index.html")
# @app.route("/test")
# def test():
#     return render_template("new.html")
@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        # session.permanent = True 
        user = request.form["nm"]
        session["user"] = user  # Store the user in the session
        flash("Login Successful!")
        return redirect(url_for("user"))  # Redirect to the /user route
    else:
        if "user" in session:
            flash("Already Logged In!")
            return redirect(url_for("user"))
        return render_template("login.html")

# @app.route("/<usr>")
# def user(usr):
#     return f"<h1>{usr}<h1>"

@app.route("/user", methods=["POST", "GET"])
def user():
    email = None
    if "user" in session:     
        user = session["user"]

        if request.method == "POST":
            email = request.form["email"]
            session["email"] = email
            flash("Email is saved!!")
        else:
            if "email" in session:
                email = session["email"]    
        return render_template("user.html", user= user)
    else:
        flash("You are not logged in!")
        return redirect(url_for("login")) # Redirect to the /login route


@app.route("/logout")
def logout():

    flash("You've been logged out!!", "info")
    session.pop("user", None)
    
    return redirect(url_for("login")) # Redirect to the /login route

if __name__ == "__main__":
    app.run(debug=True)
