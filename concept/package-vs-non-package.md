In Python, the key difference between a package and a regular directory (not a package) is the presence of an **init**.py file.

## 1. Package (has `__init__.py`)

- is collection of python modules that are organized in a directory
- `__init__.py` is a special file that is used to mark the directory as a package
- `__init__.py` can be empty or contain code that is executed when the package is imported

```python
    my_project/
    │── main.py
    └── my_package/
        ├── __init__.py
        ├── module1.py
        └── module2.py
```

we can import module like

```python
from my_package import module1
```

## 2. Non-package (does not have `__init__.py`)

Python won’t recognize it as a package, and you might not be able to import its modules in the same way unless you manipulate

example

```python
    my_project/
    │── main.py
    └── my_folder/
        ├── module1.py
        └── module2.py
```

```python
from my_folder import module1  # This will fail unless my_folder is in sys.path
```
correct import was 
