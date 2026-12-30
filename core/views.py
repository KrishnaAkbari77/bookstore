from django.core.cache import cache
from django.http import HttpResponse
from .tasks import send_order_email


from django.views.decorators.cache import cache_control

# 1. Tell the browser to keep this reply for 60 seconds
@cache_control(private=True, max_age=60)
def redis_test(request):
    cache.set("hello", "Redis works", 60)
    return HttpResponse(cache.get("hello"))

# def redis_test(request):
#     # 1. Save a value for 60 seconds
#     cache.set("hello", "Redis works", 60)
#     # 2. Read it back
#     return HttpResponse(cache.get("hello"))

def place_order(request):
    # 1. Put the job in the queue
    send_order_email.delay(101)
    # 2. Reply without waiting
    return HttpResponse("Order placed")