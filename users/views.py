from django.shortcuts import render, redirect
from .models import Course, create_course, create_user, get_user_by_username, get_user_by_id
import bcrypt
from django.contrib import messages

# Create your views here.
def index(request):
  return render(request, 'login.html')

def register(request):
  if request.method == "POST":
    # create a user
    username = request.POST['username']
    password = request.POST['password']
    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    user = create_user(username, hashed_password)
    request.session['user_id'] = user.id
    return redirect('/home')

def login(request):
  if request.method == 'POST':
    # login
    username = request.POST['username']
    password = request.POST['password']
    user = get_user_by_username(username)
    if user:
      check_passwords = bcrypt.checkpw(password.encode(), user.password.encode())
      if check_passwords:
        return redirect("/home")
  return redirect("/")

def home(request):
  return render(request, 'home.html')

def course(request):
  if request.method == 'POST':
    user = get_user_by_id(request.session['user_id'])
    #create course
    errors = Course.objects.validate_create(request.POST)
    if len(errors) > 0:
      for key, value in errors.items():
        messages.error(request, value)
      return redirect("/home")
    course = create_course(request.POST['title'], request.POST['description'])
    course.users.add(user)
    return redirect("/home")
