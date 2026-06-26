import LRUCache
import pytest

def test_basic():
    cache = LRUCache.LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("b") == 2

def test_smallSize():
    cache = LRUCache.LRUCache(1)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == False

def test_update():
    cache = LRUCache.LRUCache(1)
    cache.put("a", 1)
    cache.put("a", 2)
    assert cache.get("a") == 2

def test_unknownKey():
    cache = LRUCache.LRUCache(1)
    assert cache.get("a") == False

def test_Capacity(): 
    cache = LRUCache.LRUCache(10)
    cache.put("a", 1)
    cache.put("d", 2)
    assert cache.capacity == 8

def test_reichenfolgeUpdate():
    cache = LRUCache.LRUCache(2)
    cache.put("a", 1)
    cache.put("d", 2)
    cache.put("a", 1)
    cache.put("b", 1)
    assert cache.get("d") == False

