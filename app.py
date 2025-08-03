from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, Book

app = Flask(__name__)

# MongoDB Config
app.config['MONGODB_SETTINGS'] = {
    'db': 'bookdb',
    'host': 'localhost',
    'port': 27017
}

db.init_app(app)

@app.route('/')
def index():
    books = Book.objects()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        # JSON request check
        if request.is_json:
            data = request.get_json()
            title = data.get('title')
            author = data.get('author')
            year = int(data.get('year'))
            Book(title=title, author=author, year=year).save()
            return jsonify({'message': 'Book added successfully'}), 201

        # HTML form request
        else:
            title = request.form['title']
            author = request.form['author']
            year = int(request.form['year'])
            Book(title=title, author=author, year=year).save()
            return redirect(url_for('index'))

    return render_template('add_book.html')


@app.route('/update/<id>', methods=['GET', 'POST'])
def update_book(id):
    book = Book.objects(id=id).first()
    if request.method == 'POST':
        book.update(
            title=request.form['title'],
            author=request.form['author'],
            year=int(request.form['year'])
        )
        return redirect(url_for('index'))
    return render_template('update_book.html', book=book)

@app.route('/delete/<id>')
def delete_book(id):
    book = Book.objects(id=id).first()
    if book:
        book.delete()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port="5002")
