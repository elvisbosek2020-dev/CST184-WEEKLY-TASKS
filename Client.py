# -*- coding: utf-8 -*-
"""
created on wed feb 11 07:56:06 2026

@author: Yeesh
"""


import requests

BASE_URL = 'http://localhost:5000/api/books'



def get_all_books():
    response = requests.get(BASE_URL)
    return response.json()

def get_books(book_id):
    resonse = requests.get(f"{BASE_URL}/{book_id}")
    return response.json()

def add_book(title, author, year):
    new_book = {'id': len(get_all_books()) +1, 'title': title, 'author': author, 'year': year}
    response = request.post(BASE_URL, json=new_book)
    return response.json()

def update_book(book_id, title, author, year):
    updated_book = {'title': title, 'author': author, 'year': year}
    response = requests.put(f"{BASE_URL}/{book_id}")
    return response.status_code



print(get_all_books())
