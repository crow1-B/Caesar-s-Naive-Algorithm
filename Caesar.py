def encrypt(text, key):
	cypher_text = ""
	for i in text:
		if ord(i) >= 65 and ord(i) <= 90:
			char = chr((ord(i) - 65 + key) % 26 + 65)
			cypher_text += char
		elif ord(i) >= 97 and ord(i) <= 122:
			char = chr((ord(i) - 97 + key) % 26 + 97)
			cypher_text += char
		else :
			cypher_text += i

	return cypher_text



def dencrypt(cypher_text, key):
	plane_text = ""
	for i in cypher_text:
		if ord(i) >= 65 and ord(i) <= 90:
			char = chr((ord(i) - 65 - key) % 26 + 65)
			plane_text += char
		elif ord(i) >= 97 and ord(i) <= 122:
			char = chr((ord(i) - 97 - key) % 26 + 97)
			plane_text += char
		else :
			plane_text += i

	return plane_text

print("First test :")
m = encrypt("HUSSEIN",8)
print(m)

d = dencrypt(m, 8)
print(d)

print("Second test :")
cipher_text_1 = encrypt("Ali Adel", 23)
print(cipher_text_1)
plain_text = dencrypt(cipher_text_1, 23)
print(plain_text)