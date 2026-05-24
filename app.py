import os
from flask import Flask, render_template, request, url_for, redirect
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import func

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'sundarkand.db3')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# --------- Database Chapter Model ---------
class Chapter(db.Model):
    Id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(200), nullable=False)
    

    # below gives a string representation of "Chapter" object
    def __repr__(self):
        return f'<Chapter {self.Id} : {self.Name} >'

    
@app.route('/chapters')
def chapters():
    title = "Chapters"
    chapters = Chapter.query.all()
    return render_template("chapters.html", chapters=chapters, title=title)


# Display just 1 Chapter by "Id" in "details.html"
@app.route('/chapter/<int:Id>/')
def chapterDetails(Id):
    title = "Chapter Details"
    chapter = Chapter.query.get_or_404(Id)
    return render_template('chapterDetails.html', chapter=chapter, title=title)

    
# ------ Database Translation Model ----------
class Translation(db.Model):
    Id = db.Column(db.Integer, primary_key=True)
    Title = db.Column(db.String(200), nullable=False)
    Awadhi = db.Column(db.String(3000), nullable=False)
    English = db.Column(db.String(3000), nullable=False)
    ChapterId = db.Column(db.Integer, db.ForeignKey('chapter.Id'), nullable=False)
    ImageUrl = db.Column(db.String(200), nullable=False)
    

    # below gives a string representation of "Translation" object
    def __repr__(self):
        return f'<Translation {self.Id} : {self.Title} >'
    

@app.route('/translations')
def translations():
    title = "Translations"
    translations = Translation.query.all()
    return render_template("translations.html", translations=translations, title=title)


# Display all Translations for a specific Chapter by "Id" in "TranslationsByChapter.html"
@app.route('/translation/<int:ChapterId>/')
def TranslationsByChapter(ChapterId):
    title = "Translations by Chapter"
    chapter = Chapter.query.get_or_404(ChapterId)
    translations = Translation.query.filter_by(ChapterId=ChapterId).all()
    return render_template('TranslationsByChapter.html', chapter=chapter, translations=translations, title=title)


@app.route('/about')
def about():
    title = "About"
    return render_template("about.html", title=title)

