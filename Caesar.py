def encrypt(text, key):
	cypher_text = ""
	for i in text:
		if i.isalpha():
			char = chr((ord(i) - 65 + key) % 26 + 65)
			cypher_text += char
		else:
			cypher_text += i

	return cypher_text



def dencrypt(cypher_text, key):
	plane_text = ""
	for i in cypher_text:
		if i.isalpha():
			char = chr((ord(i) - 65 - key) % 26 + 65)
			plane_text += char
		else:
			plane_text += i

	return plane_text


m = encrypt("HUSSEIN",8)

print(m)

d = dencrypt(m, 8)

print(d)