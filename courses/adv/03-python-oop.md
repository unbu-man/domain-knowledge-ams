# Object-oriented programming in Python

[ADV index](README.md) · OOP lecture, pp. 7–58

Use a class when several operations share state, such as a dataset's name and size. A class defines the structure and behavior. An object is one instance. `self` is the current instance inside a method, `__new__` creates the instance, and `__init__` initializes it. Class attributes are defined on the class. Instance attributes can hold a different value for each object.

```python
class Dataset:
    def __init__(self, name, rows, columns):
        self.name = name
        self.rows = rows
        self.columns = columns

    def info(self):
        return f"{self.name}: {self.rows} rows × {self.columns} columns"


housing = Dataset("Housing", 506, 14)
assert housing.info() == "Housing: 506 rows × 14 columns"
```

## How to choose a technique

| Concept | Example in a data project |
| --- | --- |
| Inheritance and overriding | A specialized reader inherits shared reading behavior and implements its own parser |
| Method resolution order (MRO) | Check `SomeReader.mro()` if a class has multiple parents. `super()` follows that order |
| Encapsulation | Expose operations through methods. A leading underscore signals internal use. A double leading underscore triggers name mangling |
| Polymorphism and duck typing | A function can call `reader.read()` on any reader that provides that method |
| Special methods | `__repr__` gives an informative object representation, and `__add__` defines how an object handles `+` |

The lecture uses a **factory** to create model objects through a shared entry point, a **singleton** to show one shared instance, and a **decorator** to add behavior such as timing around a function. A singleton adds shared state, which matters when tests or teammates need independent configurations.

Try the exercise on p. 57 by passing CSV and JSON readers into the same preview function. The common methods matter more than the readers' class names.
