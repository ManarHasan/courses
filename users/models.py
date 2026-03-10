from django.db import models

class CourseManager(models.Manager):
  def validate_create(self, data):
    errors = {}
    if len(data['title']) <= 2:
      errors['title'] = "Title must be 3 characters long!"
    if len(data['description']) <= 7:
      errors['description'] = "Description must be 7 characters long!"

    return errors

class User(models.Model):
  username = models.CharField(max_length=255)
  password = models.CharField(max_length=255)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

class Course(models.Model):
  title = models.CharField(max_length=255)
  description = models.CharField(max_length=255)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  users = models.ManyToManyField(User, related_name = "courses")
  objects = CourseManager()

def create_course(title, description):
  return Course.objects.create(title=title, description=description)

def create_user(username, password):
  return User.objects.create(username=username, password=password)

def get_user_by_username(username):
  return User.objects.filter(username=username).first()

def get_user_by_id(id):
  return User.objects.get(id=id)
