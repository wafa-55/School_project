from django.db import models

# Create your models here.


class students(models.Model):
    st_id = models.IntegerField()
    st_name = models.CharField(max_length=100)

    
  
    def __str__(self):
        return self.st_name
    
    