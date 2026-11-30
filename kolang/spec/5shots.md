## kolang Guide (5 examples)

kolang is a small language with variable syntax.
The following 5 functions show how to write it.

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
    r = []
    i = len(xs)
    for _ in range(len(xs)):
        i -= 1
        r.append(xs[i])
    return r
```

### Booleans (True / False, prime check)

```pylike
def is_prime(n):
    if n < 2:
        return False
    limit = int(pow(n, 0.5))
    i = 2
    for _ in range(sub(limit, 1)):
        if mod(n, i) == 0:
            return False
        i += 1
    return True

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

