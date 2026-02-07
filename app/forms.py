from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,PasswordField,RadioField,TextAreaField,IntegerField
from wtforms.validators import DataRequired,EqualTo,Email,ValidationError,Length
from app.models import User,Info
from app import db
import sqlalchemy as sa

class indexForm(FlaskForm):
    choice=RadioField("Please select",choices=[("1","First Time User and wants to to upload data."),("2","Older user and wants to retrieve medic data."),("3","Older user and wants to upload medic data.")],validators=[DataRequired()])
    submit=SubmitField("Submit")

class RegistrationForm(FlaskForm):
    username=StringField("Enter your Username",validators=[DataRequired()])
    email=StringField("Email",validators=[DataRequired(),Email(message="Invalid email address. Please check the format.")])
    password=PasswordField("Password",validators=[DataRequired()])
    repeat_password=PasswordField("Repeat Password",validators=[DataRequired(),EqualTo("password")])
    submit=SubmitField("Submit")

    def validate_username(self,username):
        user=db.session.scalar(sa.select(User).where(User.username==username.data))
        if user is not None:
            raise ValidationError("Please use a diffrent username.")
        
    def validate_email(self,email):
        user=db.session.scalar(sa.select(User).where(User.email==email.data))
        if user is not None:
            raise ValidationError("Please use a diffrent email.")

class LoginForm(FlaskForm):
    username=StringField("Enter your Username",validators=[DataRequired()])
    password=PasswordField("Password",validators=[DataRequired()])
    submit=SubmitField("Submit")

class InfoForm(FlaskForm):
    name=StringField("Name",validators=[DataRequired()])
    age=IntegerField("Age",validators=[DataRequired()])
    emergency_number=IntegerField("Emergency Mobile Number",validators=[DataRequired()])
    about=TextAreaField("About yourself.")
    code=StringField("Enter code at least 5 characters.",validators=[DataRequired(),Length(min=5)])
    submit=SubmitField("Submit")

    def validate_code(self,code):
        c=db.session.scalar(sa.select(Info).where(Info.code==code.data))
        if c is not None:
            raise ValidationError("Please use a diffrent code.")   
        
class RetriveForm(FlaskForm):
    code=StringField("Enter your code.",validators=[DataRequired(),Length(min=5)])
    submit=SubmitField("Submit")