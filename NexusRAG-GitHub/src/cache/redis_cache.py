import redis
import json
import hashlib
from src.retrieval.vector_store import get_vector_store

from src.config import REDIS_HOST, REDIS_PORT, REDIS_TTL


class RedisCache:

    def __init__(self):
        self.client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            decode_responses=True,
            socket_connect_timeout=2,
            socket_timeout=2
        )

        self.ttl = REDIS_TTL

    def get_index_fingerprint(self):
        try:
            vector_store = get_vector_store()
            documents = vector_store.get_indexed_documents()

            fingerprint_data = json.dumps(
                documents,
                sort_keys=True
            )

            return hashlib.sha256(
                fingerprint_data.encode()
            ).hexdigest()

        except Exception:
            return "default"

    def is_connected(self):
        try:
            return self.client.ping()
        except redis.RedisError:
            return False

    def generate_key(self, query, index_fingerprint="default"):
        normalized_query = query.strip().lower()

        cache_input = f"{index_fingerprint}:{normalized_query}"

        query_hash = hashlib.sha256(
            cache_input.encode()
        ).hexdigest()

        return f"nexusrag:{query_hash}"

    def get(self, query):
        fingerprint = self.get_index_fingerprint()
        key = self.generate_key(query, fingerprint)

        try:
            cached_data = self.client.get(key)

            if cached_data:
                return json.loads(cached_data)

            return None

        except (redis.RedisError, json.JSONDecodeError):
            return None

    def set(self, query, data):
        fingerprint = self.get_index_fingerprint()
        key = self.generate_key(query, fingerprint)

        try:
            serialized_data = json.dumps(data)

            self.client.set(
                key,
                serialized_data,
                ex=self.ttl
            )

            return True

        except (redis.RedisError, TypeError, ValueError):
            return False

    def delete(self, query):
       fingerprint = self.get_index_fingerprint()
       key = self.generate_key(query, fingerprint)

       try:
            return bool(self.client.delete(key))
       except redis.RedisError:
            return False
