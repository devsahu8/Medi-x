from flask import render_template,url_for,redirect,flash,request
from app import app,db
from app.forms import indexForm,RegistrationForm,InfoForm,LoginForm,RetriveForm
from flask_login import current_user,login_user,logout_user,login_required
import sqlalchemy as sa
from app.models import User,Info
from urllib.parse import urlsplit

@app.route("/",methods=["GET","POST"])
@app.route("/index",methods=["GET","POST"])
def index():
    form=indexForm()
    if form.validate_on_submit():
        choice=form.choice.data
        if choice=="1":
             return redirect(url_for("new"))
        if choice=="2":
             return redirect(url_for("old_r"))
        if choice=="3":
             return redirect(url_for("login"))
        
    return render_template("index.html",form=form)


@app.route("/new",methods=["GET","POST"])
def new():
    #if current_user.is_authenticated:
        #return redirect(url_for("index"))
    form=RegistrationForm()
    if form.validate_on_submit():
        user=User(username=form.username.data,email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("You have been registered.")
        return redirect(url_for("index"))
    return render_template('new.html', form=form)

@app.route("/old_r",methods=["GET","POST"])
def old_r():
    form=RetriveForm()
    if form.validate_on_submit():
        inf=db.session.scalar(sa.select(Info.info).where(Info.code==form.code.data))
        if inf is None:
            flash("Code does'nt exist.")
            return redirect(url_for("index"))
        return render_template("retrived_info.html",info=inf)
    return render_template("old_r.html",form=form)
     

@app.route("/login",methods=["GET","POST"])
def login():
    #if current_user.is_authenticated:
        #return redirect(url_for("old_u"))
    form=LoginForm()
    if form.validate_on_submit():
        user=db.session.scalar(sa.select(User).where(User.username==form.username.data))
        if user is None or not user.check_password(form.password.data):
            flash("invalid username or password.")
            return redirect(url_for("login"))
        else:
            login_user(user)
            return redirect(url_for("old_u"))        
    return render_template("login.html",form=form)

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


@app.route("/old_u",methods=["GET","POST"])
@login_required
def old_u():
     form=InfoForm()
     if form.validate_on_submit():
         if current_user.info:
             current_user.info.name = form.name.data
             current_user.info.age = form.age.data
             current_user.info.emergency_number=form.emergency_number.data
             current_user.info.info = form.about.data
             current_user.info.code=form.code.data
             db.session.commit()
             flash("your data has been updated the database.")
         else:
            user=Info(name=form.name.data,age=form.age.data,emergency_number=form.emergency_number.data,info=form.about.data,code=form.code.data,user=current_user)
            db.session.add(user)
            db.session.commit()
            flash("your data has been saved to the database.")
         return redirect(url_for("index"))
     return render_template("old_u.html",form=form)
