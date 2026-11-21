from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data: List of books
books = [
    {'id': 1, 'title': '1984', 'author': 'George Orwell', 'year': 1949},
    {'id': 2, 'title': 'To Kill a Mockingbird', 'author': 'Harper Lee', 'year': 1960},
    {'id': 3, 'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald', 'year': 1925}
]

@app.route('/api/books', methods=['GET'])
def get_all_books():
    return jsonify(books) # Returns the list of books as  JSON

@app.route('/api/books/<int:id>', methods=['GET'])
def get_book(id):
    book = next((book for book in books if book['id']==id),None)
    return jsonify(book) if book else ('',404) # Returns the book or 404 if not found

@app.route('/api/books', methods=['POST'])
def add_book():
    new_book = request.json
    books.append(new_book)
    return jsonify(new_book), 201 # Returns the new book as json

@app.route('/api/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = next((book for book in books if book ['id'] == id), none)
    if book:
        book.update(request.json)
        return jsonify(book)
    return ('', 404) # Returns 404 if the book is not found


@app.route('/api/books/<int:id>', methods=['DELETE'])
def delerte_book(id):
   global books
   books = [book for book in books if book['id'] != id]
   return ('', 204) # Returns 204 No Content on successful deletion

if __name__ == '__main__':
    app.run(debug=True)
    
