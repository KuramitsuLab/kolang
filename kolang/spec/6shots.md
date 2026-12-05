## kolang Guide (6 examples)

kolang is a small language with variable syntax.
The following 6 functions show how to write it.

### Loops and conditions (FizzBuzz)

```pylike
def fizzbuzz(n):
    i = 0
    for _ in range(n):
        i += 1
        if mod(i, 15) == 0:
            print("FizzBuzz")
        else:
            if mod(i, 3) == 0:
                print("Fizz")
            else:
                if mod(i, 5) == 0:
                    print("Buzz")
                else:
                    print(i)
```

### String parsing (evaluate an expression like "1+1")

```pylike
def calc(s):
    total = 0
    num = 0
    sign = 1
    i = 0
    for _ in range(len(s)):
        ch = s[i]
        if ch == "+":
            total = add(total, mul(sign, num))
            num = 0
            sign = 1
        else:
            if ch == "-":
                total = add(total, mul(sign, num))
                num = 0
                sign = -1
            else:
                num = add(mul(num, 10), int(ch))
        i += 1
    return add(total, mul(sign, num))
```

### List processing (build a reversed list)

```pylike
def reverse(xs):
    if xs == None:
        return None
    r = []
    i = len(xs)
    for _ in range(len(xs)):
        if i < 1:
            break
        i -= 1
        r.append(xs[i])
    return r
```

### Booleans (True / False, prime check)

```pylike
def is_prime(n):
    if n > 1:
        limit = int(pow(n, 0.5))
        i = 2
        for _ in range(sub(limit, 1)):
            if mod(n, i) != 0:
                i += 1
            else:
                return False
        return True
    return False
```

### Character codes (Caesar cipher)

```pylike
def caesar(s, k):
    r = ""
    i = 0
    for _ in range(len(s)):
        o = ord(s[i])
        if o >= 97:
            if o <= 122:
                o = add(97, mod(add(sub(o, 97), k), 26))
        if o >= 65:
            if o <= 90:
                o = add(65, mod(add(sub(o, 65), k), 26))
        r = add(r, chr(o))
        i += 1
    return r
```

### Available functions

Every function is called like `f(x, y)`. 
The comment above each call explains it, and the one below shows the result.

```pylike
# absolute value
abs(-3)  # => 3

# add numbers (also joins strings and lists)
add(1, 2)  # => 3

# subtract
sub(5, 2)  # => 3

# multiply
mul(3, 4)  # => 12

# divide (true division)
div(7, 2)  # => 3.5

# remainder
mod(7, 3)  # => 1

# power
pow(2, 10) # => 1024

# convert to a boolean
bool(0)  # => False

# character from a code
chr(65)  # => "A"

# code of a character
ord("A") # => 65

# convert to a float
float(3)  # => 3.0

# convert to an integer
int("42")  # => 42

# convert to a string
str(3)  # => "3"

# length of a string or list
len([1, 2, 3]) # => 3

# convert to a list
list("ab") # => ["a", "b"]

# integers from 0 up to n (use inside a call to list)
list(range(3)) # => [0, 1, 2]

# largest value
max([3, 1, 2])  # => 3

# smallest value
min([3, 1, 2])  # => 1

# total of a list
sum([1, 2, 3])  # => 6

# round to some digits
round(3.14159, 2)  # => 3.14

# sorted copy of a list
sorted([3, 1, 2])  # => [1, 2, 3]

# MD5 hash as 32 hex characters
md5("a")  # => "0cc175b9c0f1b6a831c399e269772661"
```
