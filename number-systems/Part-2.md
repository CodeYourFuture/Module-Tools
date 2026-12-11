Do not use any tools or programming to solve these problems. Work it out yourself by hand, and fill in the answers.

Do not convert any binary numbers to decimal when solving a question unless the question explicitly tells you to.

The goal of these exercises is for you to gain an intuition for binary numbers. Using tools to solve the problems defeats the point.

The answers to these questions will require a bit of explanation, not just a simple answer.

Q16: How can you test if a binary number is a power of two (e.g. 1, 2, 4, 8, 16, ...)?

Answer: You can tell if it's a power of two when a binary number starts from one and is followed by zeroes. So for example 0b1000 - is a power of two

Q17: If reading the byte 0x21 as an ASCII character, what character would it mean?

0x denotes that 21 is a hexadecimal number so then I will use that information to find it in the ASCII which has a hexadecimal column with all of the possible characters and their matching hexadecimal number. I can see that the hexadecimal 21 matches with the symbol ! (exclamation mark)

Answer: !

Q18: If reading the byte 0x21 as a greyscale colour, as described in "Approaches for Representing Colors and Images", what colour would it mean?

Answer: 0x21 is 33 in decimal. Greyscale goes from 0 which is black, to 255 which is white. 33 is a very dark grey because it's closer to zero than 255

Q19: If reading the bytes 0xAA00FF as a sequence of three one-byte decimal numbers, what decimal numbers would they be?

FF = 15*16^1 + 15*16^0
AA = 10*16^1 + 10*16^0

AA 00 FF
170 0 255

Answer: 170 0 255

Q20: If reading the bytes 0xAA00FF as an RGB colour, as described in "Approaches for Representing Colors and Images", what colour would it mean?

170/255*100 = 66
0/255*100 = 0
255/255*100 = 100

Answer: 66% Red, 0% Green and 100% Blue so its purple
