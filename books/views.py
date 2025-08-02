from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm, RegisterForm, LoginForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# Homepage – list all books
def home(request):
    books = Book.objects.all()
    return render(request, 'books/home.html', {'books': books})

# View book details
def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'books/book_detail.html', {'book': book})

# Add new book (only for logged-in users)
@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            return redirect('home')
    else:
        form = BookForm()
    return render(request, 'books/add_book.html', {
        'form': form,
        'view_title': 'Add New Book'
    })

# Edit book – only the user who posted it can edit
@login_required
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    if book.user != request.user:
        return redirect('home')
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BookForm(instance=book)
    return render(request, 'books/edit_book.html', {
        'form': form,
        'view_title': 'Edit Book'
    })

# Delete book – only the user who posted it can delete
@login_required
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    if book.user == request.user:
        book.delete()
    return redirect('home')

# Register new user
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'books/register.html', {
        'form': form,
        'page_title': 'Register',
        'button_text': 'Sign Up'
    })

# Login user with error handling
def login_view(request):
    error = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user:
                login(request, user)
                return redirect('home')
            else:
                error = "Invalid username or password"
    else:
        form = LoginForm()
    return render(request, 'books/login.html', {
        'form': form,
        'page_title': 'Login',
        'button_text': 'Login',
        'error': error
    })

# Logout user
def logout_view(request):
    logout(request)
    return redirect('home')
