class HashMap:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self._size = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return

        bucket.append([key, value])
        self._size += 1

    def get(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
        raise KeyError(f"Anahtar bulunamadı: {key}")

    def delete(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        raise KeyError(f"Silinecek anahtar bulunamadı: {key}")

    def contains(self, key):
        index = self._hash(key)
        return any(k == key for k, _ in self.buckets[index])

    def __str__(self):
        items = []
        for bucket in self.buckets:
            for k, v in bucket:
                items.append(f"{repr(k)}: {repr(v)}")
        return "{" + ", ".join(items) + "}"


if __name__ == "__main__":
    hm = HashMap(capacity=8)
    hm.put("ad", "Ayfer")
    hm.put("bolum", "Yazılım Mühendisliği")
    hm.put("yil", 2)
    print("HashMap:", hm)
    print("Arama ('bolum'):", hm.get("bolum"))
    hm.put("yil", 3)  # Güncelleme testi
    hm.delete("ad")
    print("Güncelleme ve silme sonrası:", hm)