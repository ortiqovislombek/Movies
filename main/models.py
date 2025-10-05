from django.db import models

class Movie(models.Model):
    ganres=[
        ('fantastika', 'Fantastika'),
    ('ilmiy_fantastika', 'Ilmiy fantastika'),
    ('kriminal', 'Kriminal'),
    ('qorqinchli', 'Qo‘rqinchli'),
    ('dokumental', 'Dokumental'),
    ]
    title=models.CharField(max_length=200)
    desc=models.TextField()
    video=models.FileField(upload_to='videos/', null=True, blank=True)
    ganre=models.CharField(max_length=200 ,choices=ganres)
    country = models.CharField(max_length=100,default=None)  
    director = models.CharField(max_length=100,default=None)
    year=models.IntegerField()
    
    def __str__(self):
        return self.title