from app import db,login
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from flask_login import UserMixin
from werkzeug.security import check_password_hash,generate_password_hash

@login.user_loader
def load_user(id):
    return db.session.get(User,int(id))

class User(UserMixin,db.Model):
    id: so.Mapped[int]=so.mapped_column(primary_key=True)
    username: so.Mapped[str]=so.mapped_column(sa.String(60),unique=True,index=True)
    email: so.Mapped[str]=so.mapped_column(sa.String(60),unique=True,index=True)
    password_hash: so.Mapped[Optional[str]]=so.mapped_column(sa.String(300))
    info: so.Mapped["Info"]=so.relationship(back_populates="user",uselist=False)

    def set_password(self,password):
        self.password_hash=generate_password_hash(password)
    def check_password(self,password):
        return check_password_hash(self.password_hash, password)
    def __repr__(self):
        return '<User {}>'.format(self.username)
    
    

class Info(db.Model):
    id: so.Mapped[int]=so.mapped_column(primary_key=True)
    name: so.Mapped[str]=so.mapped_column(sa.String(60))
    age: so.Mapped[int]=so.mapped_column(sa.Integer())
    info: so.Mapped[str]=so.mapped_column(sa.String(200))
    emergency_number: so.Mapped[int]=so.mapped_column(sa.Integer())
    code: so.Mapped[str]=so.mapped_column(sa.String(20))
    user_id: so.Mapped[int]=so.mapped_column(sa.ForeignKey(User.id),index=True)
    user: so.Mapped[User]=so.relationship(back_populates="info")

    def __repr__(self):
        return '<Info {}>'.format(self.info)