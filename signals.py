from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.conf import settings
from django.core.mail import send_mail
@receiver(post_save,sender=User)
def snd_email_func(instance,created,sender=User,**kwargs):
    if created:
        send_mail(subject= 'wlcome to your new user',
                  message = f"hii congratulations--{instance.username} create accouns successfully!",
                  from_email = settings.DEFAULT_FROM_EMAIL,
                  recipient_list=[instance.email],
                  fail_silently=False)
