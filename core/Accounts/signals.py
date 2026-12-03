from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import User, Profile

# Create your signals here.

@receiver(post_save, sender= User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Authomaticaly Create profile when a new user is created.
    """
    
    if created:
        Profile.objects.create(user= instance)