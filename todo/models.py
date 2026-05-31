from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=200)      # the task name
    completed = models.BooleanField(default=False) # done or not done
    created_at = models.DateTimeField(auto_now_add=True) # date created

    def __str__(self):
        return self.title
