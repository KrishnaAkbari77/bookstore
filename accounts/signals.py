from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User

@receiver(post_save, sender=User)
def send_welcome(sender, instance, created, **kwargs):
    # 1. Only for a new user who gave an email
    if created and instance.email:
        send_mail("Welcome!", f"Hi {instance.username}, happy reading!",
                  "shop@example.com", [instance.email])