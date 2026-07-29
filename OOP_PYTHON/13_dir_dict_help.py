| Feature                         | `dir()`                                        | `__dict__`                                          | `help()`                                                 |
| ------------------------------- | ---------------------------------------------- | --------------------------------------------------- | -------------------------------------------------------- |
| **Purpose**                     | Shows all available attributes & methods       | Shows attributes actually stored in an object/class | Shows documentation of an object, method, or class       |
| **Returns**                     | List                                           | Dictionary                                          | Documentation (text)                                     |
| **Shows**                       | Methods, attributes, built-in (dunder) members | Instance/Class variables stored in namespace        | Description, syntax, parameters, examples (if available) |
| **Includes inherited members?** | ✅ Yes                                          | ❌ No (only directly stored attributes)              | ✅ Yes                                                |
| **Used for**                    | Exploring what an object can do                | Inspecting object/class data                        | Learning how to use functions/classes                    |
| **Syntax**                      | `dir(obj)`                                     | `obj.__dict__` or `Class.__dict__`                  | `help(obj)` or `help(obj.method)`                        |
| **Example Output**              | `['append', 'pop', '__len__']`                 | `{'name': 'Admino', 'age': 20}`                     | Function/Class documentation                             |
| **Best Use**                    | Discover available methods                     | View stored instance/class variables                | Learn usage of methods/functions                         |



a= (8,9,8)
print(help(a))

