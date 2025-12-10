import random

cat_1 = ("^---^"
         "\n=·w·=")

cat_2 = ("^---^"
         "\n=^u^=")

cat_3 = ("^---^"
         "\n=>v·=")

cat_4 = ("^---^"
         "\n=OxO=")

cat_5 = ("^---^"
         "\n=. .=")

cat_6 = ("^---^"
         "\n=◝w◜=")

cat_7 = ("^---^"
         "\n=ᴗwᴗ=")

cat_8 = ("^---^"
         "\n=•ꈊ•=")

cat_9 = ("^---^"
         "\n=·͈𖥦·͈=")

cat_10 = ("^---^"
          "\n=•༝ •=")

cat_11 = ("^---^"
          "\n=●ω●=")

cat_12 = ("^---^"
          "\n=•ﻌ•=")

cat_13 = ("^---^"
          "\n=.V.=")

cat_14 = ("^---^"
          "\n=Φ౪Φ=")

cat_15 = ("^---^"
          "\n=´ᴥ`=")

heart = "♡♡♡♡"

cat_list = [
    cat_1, cat_2, cat_3, cat_4, cat_5,
    cat_6, cat_7, cat_8, cat_9, cat_10,
    cat_11, cat_12, cat_13, cat_14, cat_15
]

print("       一二三四五六七八九十")
print("              🌟       ")

levels = 5

cat_block_width = len("^---^ ")
bottom_width = levels * cat_block_width

chosen = random.sample(cat_list, k=15)
index = 0

for i in range(1, levels + 1):
    row_cats = chosen[index:index + i]
    index += i

    heads = " ".join(c.split("\n")[0] for c in row_cats)
    faces = " ".join(c.split("\n")[1] for c in row_cats)

    indent = (bottom_width - len(heads)) // 2

    print(" " * indent + heads)
    print(" " * indent + faces)


print(" " * 12 + heart)
print(" " * 12 + heart)
print(" " * 12 + heart)
print()
print(" " * 6 + "Merry Christmas 🎄")

# print(cat_1)
# print(cat_16)
