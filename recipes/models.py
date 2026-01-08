from django.db import models

class Recipe(models.Model):
    title = models.CharField(max_length=100)
    servings = models.CharField(max_length=100)
    ingredients = models.CharField(max_length=1000)
    cooking_time = models.CharField(max_length=100)
    food_size = models.CharField(
        max_length=100,
        choices=[('small','Small'),('medium','Medium'), ('large', 'Large')])
    image = models.ImageField(null=False, blank=False, upload_to='images/')
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)



    def __str__(self):
        return f'{self.title}'
    

    class Meta:
        ordering = ['-created_at']


