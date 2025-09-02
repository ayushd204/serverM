from django.db import models
from django.utils.text import slugify
from django.core.validators import MinLengthValidator


class Device(models.Model):
    name = models.TextField(null=False,blank=False)
    is_online = models.BooleanField(default=True)
    last_seen = models.DateTimeField(auto_now=True)
    
    # def __str__(self):
    #     return self.name
    #for debugging purpose


class Server(models.Model):

    name = models.CharField(max_length=50,null=False,blank=False,validators=[MinLengthValidator(3)])
    subdomain = models.SlugField(unique=True,blank=True)

    status_choices = [
        ('stopped', 'Stopped'),
        ('starting', 'Starting'),
        ('running', 'Running'),
        ('error', 'Error'),
    ]

    status = models.CharField(max_length=10, choices=status_choices, default='stopped')
    created_at = models.DateTimeField(auto_now_add=True)
    device = models.ForeignKey(Device, null = True,blank = True, on_delete=models.SET_NULL)
    # on-delete is required to maintain the data integrity starting from django 2.0

    def save(self, *args, **kwargs):
        if not self.subdomain:
            #runs the logic only if no subdomain was manually provided by the user;
            base_subdomain = slugify(self.name)
            subdomain = base_subdomain      #storing temporarily to update it later; 
            counter = 1
            while Server.objects.filter(subdomain=subdomain).exists():      
                #checks if current subdomain already exists in the database; loops until a unique one is found
                subdomain = f"{base_subdomain}-{counter}"
                counter += 1
            
            self.subdomain = subdomain


        super().save(*args, **kwargs)

    # def __str__(self):
    #     return self.name