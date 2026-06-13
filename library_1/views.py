from django.shortcuts import render

def home(request):
    return render(request,'home.html')

def books(request):
    available_books = [
        {
            'title': 'Python Basics',
            'author': 'John',
            'price': '$24.99',
            'image': 'images/books/python.svg',
        },
        {
            'title': 'Django Guide',
            'author': 'Smith',
            'price': '$29.99',
            'image': 'images/books/django.svg',
        },
        {
            'title': 'Web Design Essentials',
            'author': 'Priya',
            'price': '$19.99',
            'image': 'images/books/web-design.svg',
        },
    ]

    borrowed_books = [
        {
            'title': 'Data Science 101',
            'author': 'Ali',
            'price': '$34.50',
            'image': 'images/books/data-science.svg',
        },
        {
            'title': 'JavaScript Mastery',
            'author': 'Nisha',
            'price': '$27.75',
            'image': 'images/books/javascript.svg',
        },
    ]

    returned_books = [
        {
            'title': 'Machine Learning',
            'author': 'Arjun',
            'price': '$39.99',
            'image': 'images/books/machine-learning.svg',
        },
    ]

    context = {
        'available_books': available_books,
        'borrowed_books': borrowed_books,
        'returned_books': returned_books,
    }

    return render(request, 'books.html', context)

def register(request):
    return render(request,'register.html')

def login(request):
    return render(request,'login.html')