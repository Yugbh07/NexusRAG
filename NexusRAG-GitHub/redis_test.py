import redis
import os
import time

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

r.set("user_name", "Yug", ex=10)

print("Stored value:", r.get("user_name"))
print("Remaining TTL:", r.ttl("user_name"))

time.sleep(11)

print("After expiry:", r.get("user_name"))