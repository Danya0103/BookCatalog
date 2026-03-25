from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Налаштування бази даних (створиться файл books.db)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Модель книги (структура таблиці)
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100))
    year = db.Column(db.Integer)

# Створення таблиці в базі даних при запуску
with app.app_context():
    db.create_all()

# 1. Головна сторінка — автоматично перенаправляє на список книг
@app.route('/')
def home():
    return redirect('/books')

# 2. Перегляд усіх книг (GET)
@app.route('/books')
def index():
    all_books = Book.query.all()
    return render_template('index.html', books=all_books)

# 3. Форма додавання книги (GET) та збереження нової книги (POST)
@app.route('/books/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        new_book = Book(
            title=request.form.get('title'),
            author=request.form.get('author'),
            year=request.form.get('year')
        )
        db.session.add(new_book)
        db.session.commit()
        return redirect('/books')
    return render_template('add.html')

# 4. Форма редагування книги (GET)
@app.route('/books/<int:id>/edit', methods=['GET'])
def edit_page(id):
    book = Book.query.get_or_404(id)
    return render_template('edit.html', book=book)

# 5. Збереження змін після редагування (POST)
@app.route('/books/<int:id>/update', methods=['POST'])
def update_book(id):
    book = Book.query.get_or_404(id)
    book.title = request.form.get('title')
    book.author = request.form.get('author')
    book.year = request.form.get('year')
    db.session.commit()
    return redirect('/books')

# 6. Видалення книги (POST)
@app.route('/books/<int:id>/delete', methods=['POST'])
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.delete(book)
    db.session.commit()
    return redirect('/books')

if __name__ == '__main__':
    app.run(debug=True)