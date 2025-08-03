from flask_mongoengine import MongoEngine

db = MongoEngine()

class Book(db.Document):
    title = db.StringField(required=True)
    author = db.StringField(required=True)
    year = db.IntField()
