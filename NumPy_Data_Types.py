import numpy as np

a = np.array([[1,2,3],[4, {5:"5"}, 6], [7,8,9]])

print(a)
print(a.dtype)


# Things Learned:
# AI SUMARIZED VERSION:

# d-typing in array iniatization acts as type casting
# when dtyping something to a string with U_ it trys to work around and make changes it self like chopping off trailing characters but for ints and floats it will throw errors
#when we have stuff like dicts and stuff like that then the dtype becomes object


# NumPy Data Types (dtypes) Cheat Sheet

## Core Concept
# NumPy data types (`dtypes`) tell your computer what kind of data is inside an array and how much memory to reserve for each item. Every item in a single NumPy array must share the exact same data type and memory size.

# ---

# ## 1. Core Data Type Categories

# * **Integers (`int8`, `int16`, `int32`, `int64`)**
#   * **Stores:** Whole numbers (both positive and negative).
#   * **Examples:** Counts, ages, array indexes (`-5`, `0`, `42`).
#   * **Default:** `int64`

# * **Unsigned Integers (`uint8`, `uint16`, `uint32`, `uint64`)**
#   * **Stores:** Whole numbers (zero and positive only—no negative signs).
#   * **Examples:** Image pixel colors/brightness (`0` to `255`), IDs.

# * **Floats (`float16`, `float32`, `float64`)**
#   * **Stores:** Numbers with decimal points.
#   * **Examples:** Prices, measurements, percentages (`3.14`, `-0.01`).
#   * **Default:** `float64`

# * **Booleans (`bool`)**
#   * **Stores:** `True` or `False` values.
#   * **Examples:** Filters, masks, yes/no flags.

# * **Strings (`U#` like `U11` or `U21`, and `StringDType`)**
#   * **Stores:** Text characters.
#   * **Details:** `U#` reserves a fixed maximum number of characters (e.g., `U10` holds up to 10 characters; longer strings get cut off). `StringDType` (NumPy 2.0+) allows variable-length strings without cutting them off.

# * **Objects (`object` or `O`)**
#   * **Stores:** Mixed or complex Python items (lists, dictionaries, mixed strings/numbers).
#   * **Warning:** Loses NumPy's speed benefits and acts like a slow standard Python list.

# ---

# ## 2. What the Numbers Mean (Bit Sizes)
# The number at the end of a numeric type (`8`, `16`, `32`, `64`) is the number of **bits** of memory allocated per item. More bits allow larger numbers or higher decimal precision, but use more RAM.

# * **8-bit (1 byte):** Small range. `int8` holds `-128` to `127`; `uint8` holds `0` to `255`.
# * **16-bit (2 bytes):** Medium-small range (`int16` holds `-32,768` to `32,767`).
# * **32-bit (4 bytes):** Standard for graphics, GPUs, and machine learning (`float32`, `int32`).
# * **64-bit (8 bytes):** NumPy's standard default (`int64`, `float64`). Handles massive numbers and high decimal precision.

# ---

# ## 3. Why Data Types Matter

# * **Preventing Silent Data Corruption:**
#   * *String Truncation:* Putting `'elephant'` into a `U5` array silently chops it to `'eleph'`.
#   * *Integer Overflow:* Exceeding a type's limit (like `127 + 1` in `int8`) can wrap around to a negative number (`-128`).
#   * *Type Coercion:* Mixing one string into a number array forces the entire array into strings (e.g., `<U21`), breaking math operations.

# * **Saving RAM:**
#   * 100 million numbers in `float64` = **800 MB** of RAM.
#   * 100 million numbers in `float32` = **400 MB** of RAM.
#   * 100 million numbers in `uint8` = **100 MB** of RAM.

# * **Speed & Hardware Compatibility:**
#   * Smaller types (`float32`) process faster on CPUs and are required by most GPUs and deep learning libraries (PyTorch, TensorFlow).

# ---

# ## 4. Quick Rules of Thumb
# * **Stick to defaults (`int64`, `float64`)** for small/medium scripts so you don't accidentally lose data.
# * **Use `uint8`** when working with standard images.
# * **Use `float32`** when training machine learning models or saving memory on huge datasets.
# * **Avoid `object`** unless you have no other choice.



# So basically int(8,16,32,64) is an integer and those represents bits, uint(8,16,32,64) represent unisgned integers and their bits,
# float(8,16,32,64) is a float, and u(_) just means a string and how many characters are alloted to the keeping of these strings