from django.db import models

class Messages(models.Model):
    prof_name = models.CharField(max_length=10)
    message_detail = models.TextField(max_length=1000)
    message_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.prof_name