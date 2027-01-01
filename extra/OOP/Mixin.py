class JsonMixin:
    def to_json(self):
        import json
        return json.dumps(self.__dict__)

class User(JsonMixin):
    def __init__(self, name):
        self.name = name

print(User("Ali").to_json())   # {"name": "Ali"}

"""
Output:
{"name": "Ali"}
"""