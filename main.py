# 13-m
words = ["python", "backend", "api"]

result = " ".join([w.upper() for w in words])
print(result)


# 14-m
data = {"name": "Ali", "age": 20, "city": "Tashkent"}

result = ", ".join(data.keys())
print(result)


# 15-m
params = {"page": 1, "limit": 10}

query = "&".join([f"{k}={v}" for k, v in params.items()])
print(query)


# 16-m
words = ["python", "django", "api"]

result = " ".join(["#" + w for w in words])
print(result)


# 17-m
words = ["abc", "def", "ghi"]

result = " ".join([w[::-1] for w in words])
print(result)


# 18-m
words = ["hi", "python", "js", "django"]

result = " ".join([w for w in words if len(w) > 3])
print(result)


# 19-m
word = "CODE"

result = ".".join(word)
print(result)


# 20-m
folders = ["home", "user", "downloads", "file.txt"]

path = "/".join(folders)
print(path)
