import time
from celery import shared_task

@shared_task
def send_order_email(order_id):
    
    time.sleep(5)
    
    print(f"Email sent for order {order_id}")