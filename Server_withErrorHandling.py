# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 12:44:23 2026
@author: Anousha
"""
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# Sample data: List of books
books = [
    {'id': 1, 'title': '1984', 'author': 'George Orwell', 'year': 1949},
    {'id': 2, 'title': 'To Kill a Mockingbird', 'author': 'Harper Lee', 'year': 1960},
    {'id': 3, 'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald', 'year': 1925}
]

@app.route('/api/books', methods=['GET'])
def get_all_books():
    return jsonify(books)  # Returns the list of books as JSON

@app.route('/api/books/<int:id>', methods=['GET'])
def get_book(id):
    book = next((book for book in books if book['id'] == id), None)
    if book is None:
        abort(404, description="Book not found")
    return jsonify(book)

@app.route('/api/books', methods=['POST'])
def add_book():
    if not request.json or 'title' not in request.json or 'author' not in request.json or 'year' not in request.json:
        abort(400, description="Invalid input: title, author, and year are required")
    
    new_book = {
        'id': books[-1]['id'] + 1 if books else 1,  # Auto-increment ID
        'title': request.json['title'],
        'author': request.json['author'],
        'year': request.json['year']
    }
    books.append(new_book)
    return jsonify(new_book), 201  # Returns the new book as JSON

@app.route('/api/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = next((book for book in books if book['id'] == id), None)
    if book is None:
        abort(404, description="Book not found")
    if not request.json:
        abort(400, description="Invalid input: JSON data is required")
    
    # Update fields if they are provided in the request
    book.update({key: request.json[key] for key in request.json if key in ['title', 'author', 'year']})
    return jsonify(book)

@app.route('/api/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    global books
    book = next((book for book in books if book['id'] == id), None)
    if book is None:
        abort(404, description="Book not found")
    books = [b for b in books if b['id'] != id]
    return ('', 204)  # Returns 204 No Content on successful deletion

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': str(error)}), 404

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': str(error)}), 400

if __name__ == '__main__':
    app.run(debug=True)
