# 1-masala
def mus_manf(son):
    if son > 0:
        return 'Musbat'
    else:
        return 'Manfiy yoki nol'

x = -10
res = mus_manf(x)
print(f"{x} soni {res}")

y = 27
res = mus_manf(y)
print(f"{y} soni {res}")

# 2-masala
def s(son):
    if son % 2 == 0:
        return True
    else:
        return False

x = 23
res = s(x)
print(f"{x} soni {res}")

y = 42
res = s(y)
print(f"{y} soni {res}")

# 3-masala
def max_min(sonlar):
    if sonlar > 100:
        return 'Katta'
    else:
        return 'Kichik'

s = 120
res = max_min(s)
print(f"{s} soni 100 dan {res}")

d = 20
res = max_min(d)
print(f"{d} soni 100 dan {res}")

# 4-masala
def tekshir(a, b):
    if a == b:
        return "Teng"
    else:
        return "Teng emas"

f = 20
g = 30
res = tekshir(f, g)
print(f'{f} {g} sonlari {res}')

# 5-masala
def yosh(yoshi):
    if yoshi >= 18:
        return 'Ruxsat berildi'
    else:
        return 'Ruxsat berilmadi'

y = 12
res = yosh(y)
print(f"{y} yosh {res}")

t = 19
res = yosh(t)
print(f"{t} yosh {res}")

# 6-masala
def son_qabul(sonii):
    if sonii == 0:
        return "Nol"
    else:
        return "Nol emas"

x = 0
res = son_qabul(x)
print(f"{x} soni {res}")

c = 2
res = son_qabul(c)
print(f"{c} soni {res}")

# 7-masala
def harf(katta):
    if harf.isupper():
        return "Katta harf"
    else:
        return "Kichik harf"

f = "A"
res = harf(f)
print(f"{f} bo'lsa harf {res}")

w = "a"
res = harf(w)
print(f"{f} bo'lsa harf {res}")

# 8-masala
def parol(paroli):
    if len(parol) < 8:
        return "Juda qisqa"
    else:
        return "Qabul qilindi"

b = 126584390-35074
res = parol(b)
print(f"{b} kodi {res}")

n = 27728
res = parol(n)
print(f"{n} kodi {res}")

# 9-masala
def bosh(solom):
    if solom == " ":
        return "Bo‘sh matn"
    else:
        return "Matn mavjud"

r = " "
res = bosh(r)
print(f"{r} matn {res}")

s = 8
res = bosh(s)
print(f"{s} matn {res}")

# 11 -masala
def admin(odam):
    if admin == 'Admin':
        return "Xush kelibsiz, admin"
    else:
        return "Oddiy foydalanuvchi"

x = 'admin'
res = admin(x)
print(f"{x} {res}")


# 12-masala
def salom_tekshir(matn):
    if matn.lower().startswith("salom"):
        return "Salomlashuv bor"
    else:
        return "Salomlashuv yo‘q"

c = 'hello'
res = salom_tekshir(c)
print(f"{c} {res}")

# 13-masala
def oxiri_a(matn):
    return matn.endswith("a")
c = "abcdefa"
res = oxiri_a(c)
print(f"{c} {res}")
