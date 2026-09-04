from django.db import models

CATEGORY_CHOICES = [
    ('Fiction', 'Fiction'),
    ('Science', 'Science'),
    ('Education', 'Education'),
    ('Mystery', 'Mystery'),
]

class Book(models.Model):
    title = models.CharField(max_length=200)
    price = models.IntegerField()
    author = models.CharField(max_length=200, default='Unknown')
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Fiction')
    is_new_arrival = models.BooleanField(default=False)
    image = models.ImageField(upload_to='books/', null=True, blank=True)

    def __str__(self):
        return self.title

