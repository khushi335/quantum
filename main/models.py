from django.db import models
from datetime import datetime


# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=100)
    image = models.ImageField(upload_to='projects/')
    delay = models.CharField(max_length=10, default=".3s")  # for animation timing
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(upload_to='blog/')
#     description = models.TextField()
    
# Blog Categories Choices
CATEGORY_CHOICES = [
    ('web-development', 'Web Development'),
    ('seo', 'SEO'),
    ('digital-marketing', 'Digital Marketing'),
]

class Blog(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, max_length=220)
    description = models.TextField()
    image = models.ImageField(upload_to='blog_images/')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    published_date = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['-published_date']

    def save(self, *args, **kwargs):
        # Automatically generate slug if not provided
        if not self.slug:
            self.slug = slugify(self.title)
        super(Blog, self).save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog_detail', kwargs={'slug': self.slug})

class PaymentLog(models.Model):
    STATUS_CHOICES = [
        ('success', 'Success'),
        ('cancelled', 'Cancelled'),
    ]

    transaction_reason = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.transaction_reason} - {self.status} - ${self.amount}"