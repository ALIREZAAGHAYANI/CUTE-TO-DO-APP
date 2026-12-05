from django.db import models
from django.conf import settings

# Create your models here.

class Category(models.Model):
    """
    Category model for organizing user tasks.
    """

    user= models.ForeignKey(settings.AUTH_USER_MODEL, on_delete= models.CASCADE, related_name= 'categories')
    name= models.CharField(max_length= 25)
    created_at= models.DateTimeField(auto_now_add= True)

    class Meta:
        verbose_name_plural= 'Categories'
        constraints= [
            models.UniqueConstraint(fields= ['user', 'name'], name= 'unique_category_per_user')
        ]
        ordering= ['name']

    def __str__(self):
        return self.name

class Tag(models.Model):
    """
    Tag model for labeling user tasks.
    """

    user= models.ForeignKey(settings.AUTH_USER_MODEL, on_delete= models.CASCADE, related_name= 'tags')
    name= models.CharField(max_length= 25)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'name'], name='unique_tag_per_user')
        ]
        ordering= ['name']


    def __str__(self):
        return self.name

class Task(models.Model):
    """
    Model for storing user tasks.
    """

    class Priority(models.IntegerChoices):
        LOW= 1, 'Low'
        MESIUM= 2, 'Medium'
        HIGH= 3, 'High'
        URGENT= 4, 'Urgent'

    class Status(models.TextChoices):
        PENDING= 'pending', 'Pending'
        IN_PROGRESS= 'in_progress', 'In Progress'
        COMPLETED= 'completed', 'Completed'

    user= models.ForeignKey(settings.AUTH_USER_MODEL, on_delete= models.CASCADE, related_name= 'tasks')
    category= models.ForeignKey(Category, on_delete= models.SET_NULL, blank= True, null= True,
                                related_name= 'tasks')
    tag= models.ManyToManyField(Tag, blank= True, related_name= 'tasks')
    title= models.CharField(max_length= 250)
    description= models.TextField(max_length= 2500, blank= True)
    status= models.CharField(max_length= 25, choices= Status.choices, default= Status.PENDING)
    priority= models.PositiveSmallIntegerField(choices= Priority.choices, default= Priority.MESIUM)
    due_date= models.DateTimeField(blank= True, null= True)
    created_at= models.DateTimeField(auto_now_add= True)
    updated_at= models.DateTimeField(auto_now= True)

    class Meta:
        ordering = ['-created_at']
        indexes= [
            models.Index(fields= ['user', 'status']),
            models.Index(fields= ['user', 'due_date'])
        ]

    def __str__(self):
        return self.title

class Reminder(models.Model):
    """
    Reminder model for scheduling task notifications.
    """

    task= models.ForeignKey(Task, on_delete= models.CASCADE, related_name= 'reminders')
    remind_at= models.DateTimeField()
    is_sent= models.BooleanField(default= False)
    created_at= models.DateTimeField(auto_now_add= True)

    class Meta:
        ordering = ['remind_at']
        constraints = [
            models.UniqueConstraint(fields=['task', 'remind_at'], name='unique_reminder_per_task')
        ]

    def __str__(self):
        return f'Reminder fo {self.task.title}'