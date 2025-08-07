from django.db.models.signals import post_save
from django.dispatch import receiver
from kafka import KafkaProducer
import json
from django.conf import settings
from .models import User

@receiver(post_save, sender=User)
def publish_user_event(sender, instance, created, **kwargs):
    producer = KafkaProducer(bootstrap_servers=settings.KAFKA_BOOTSTRAP)
    event_type = 'UserCreated' if created else 'UserUpdated'
    data = {
        'event_type': event_type,
        'user_id': instance.id,
        'person_code': instance.person_code,
        'username': instance.username,
        'first_name': instance.first_name,
        'middle_name': instance.middle_name,
        'first_last_name': instance.first_last_name,
        'second_last_name': instance.second_last_name,
        'document_type': instance.document_type,
        'document_number': instance.document_number,
        'date_of_birth': instance.date_of_birth.isoformat() if instance.date_of_birth else None,
        'place_of_birth': instance.place_of_birth,
        'nationality': instance.nationality,
        'gender': instance.gender,
        'marital_status': instance.marital_status,
        'person_type': instance.person_type,
        'person_origin': instance.person_origin,
        'email': instance.email,
        'email_address': instance.email_address,
        'locked': instance.locked,
        'external_user': instance.external_user,
        # Add more fields as needed
    }
    producer.send('user-events', json.dumps(data).encode('utf-8'))
    producer.flush() 