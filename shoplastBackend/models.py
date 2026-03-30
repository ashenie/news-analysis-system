from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class NewsContent(db.Model):
    __tablename__ = 'news_info'
    newsid = db.Column(db.String, primary_key=True)
    category = db.Column(db.String)
    topic = db.Column(db.String)
    headline = db.Column(db.String)
    newsbody = db.Column(db.Text)
    

class NewsClick(db.Model):
    __tablename__ = 'news_click_log'
    logid = db.Column(db.Integer, primary_key=True)
    userid = db.Column(db.String)
    newsid = db.Column(db.String, db.ForeignKey('news_info.NewsID'))
    clicktime = db.Column(db.DateTime)
    dwelltime = db.Column(db.Integer)
    feedback = db.Column(db.String)