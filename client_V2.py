# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 12:55:40 2026
@author: Yeesh
"""

import unittest
import requests

BASE_URL = 'http://localhost:5000/api/books'

class TestingSuite(unittest.TestCase):
    
    def get_all_books(self, url):
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        self.assertEqual(response.status_code, 200)
        return response.json()
    
    def get_book(self, book_id):
        response = requests.get(f"{BASE_URL}/{book_id}")
        return response.json()

# Instantiate test cases
test_case1 = TestingSuite()
test_case2 = TestingSuite()

def test_collection(suite_instance, url):
    print("All Books:", suite_instance.get_all_books(url))
    print("Single Book (ID 100):", suite_instance.get_book(100))

if __name__ == '__main__':
    test_collection(test_case1, BASE_URL)
