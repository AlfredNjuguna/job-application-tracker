from django.db import models

class Application(models.Model):
    company = models.CharField(max_length=40)
    title = models.CharField(max_length = 40)
    date_applied = models.DateTimeField(auto_now_add = True)
    description = models.TextField(blank=True)

    class Status(models.TextChoices):
        APPLIED = ('applied', 'Applied')
        INTERVIEW = ('interview', 'Interview')
        REJECTED = ('rejected', 'Rejected')
        OFFERED = ('offered', 'Offered')
    status = models.CharField(max_length=13, choices=Status.choices, default='applied') 
    
    def __str__(self):
        return f'{self.title} - {self.company}'