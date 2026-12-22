from src.cache.redis_cache import RedisCache

cache = RedisCache()

# Test 1: Redis Connection
print("Redis Connected:", cache.is_connected())

# Test 2: Store Data
test_data = {
    "answer": "Java supports polymorphism.",
    "sources": ["Java Complete Reference - Page 120"]
}

stored = cache.set("What is polymorphism in Java?", test_data)
print("Data Stored:", stored)

# Test 3: Retrieve Data
retrieved = cache.get("What is polymorphism in Java?")
print("Retrieved Data:", retrieved)

# Test 4: Cache Hit
print("Cache Hit:", retrieved is not None)

# Test 5: Cache Miss
missing = cache.get("What is inheritance in Java?")
print("Cache Miss:", missing is None)

# Test 6: Delete Data
deleted = cache.delete("What is polymorphism in Java?")
print("Data Deleted:", deleted)

# Test 7: Verify Deletion
after_delete = cache.get("What is polymorphism in Java?")
print("After Delete:", after_delete)