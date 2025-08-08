from django.db import models

# Create your models here.
class Botanics(models.Model):
    id = models.AutoField(primary_key=True)
    plant_name=models.CharField(max_length=100)
    plant_name_scientific=models.CharField(max_length=200)
    plant_image=models.ImageField(upload_to='plant_images')
    plant_count=models.IntegerField(default=0)
    context_object_name = 'plant'
    plant_description=models.CharField(max_length=200,default='Details')


    def __str__(self):
        return self.plant_name
