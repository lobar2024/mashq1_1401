# 31. TELEFON RAQAM FORMATLASH
s = input()

digits = ""
for c in s:
    if c.isdigit():
        digits += c

if digits.startswith("998"):
    digits = digits[3:]

print("+998" + digits)
