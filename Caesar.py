def encrypt(text = "", key = 0):
	cipher_text = ""
	for i in text:
		if ord(i) >= 65 and ord(i) <= 90:
			char = chr((ord(i) - 65 + key) % 26 + 65)
			cipher_text += char

		elif ord(i) >= 97 and ord(i) <= 122:
			char = chr((ord(i) - 97 + key) % 26 + 97)
			cipher_text += char

		elif ord(i) >= 48 and ord(i) <= 57 :
			char = chr((ord(i) - 48 + key) % 10 + 48)
			cipher_text += char

		elif ord(i) >= 0 and ord(i) <= 47:
			char = chr((ord(i) + key) % 48)
			cipher_text += char

		elif ord(i) >= 58 and ord(i) <= 64:
			char = chr((ord(i) - 58 + key) % 7 + 58)
			cipher_text += char

		elif ord(i) >= 91 and ord(i) <= 96 :
			char = chr((ord(i) - 91 + key) % 6 + 91)
			cipher_text += char

		elif ord(i) >= 123 and ord(i) <= 255:
			char = chr((ord(i) - 123 + key) % 133 + 123)
			cipher_text += char

		else :
			cipher_text += i

	return cipher_text



def decrypt(cypher_text = "", key = 0):
	plane_text = ""
	for i in cypher_text:
		if ord(i) >= 65 and ord(i) <= 90:
			char = chr((ord(i) - 65 - key) % 26 + 65)
			plane_text += char

		elif ord(i) >= 97 and ord(i) <= 122:
			char = chr((ord(i) - 97 - key) % 26 + 97)
			plane_text += char

		elif ord(i) >= 48 and ord(i) <= 57:
			char = chr((ord(i) - 48 - key) % 10 + 48)
			plane_text += char

		elif ord(i) >= 0 and ord(i) <= 47:
			char = chr((ord(i) - key - 0) % 48 + 0)
			plane_text += char

		elif ord(i) >= 58 and ord(i) <= 64:
			char = chr((ord(i) - 58 - key) % 7 + 58)
			plane_text += char

		elif ord(i) >= 91 and ord(i) <= 96 :
			char = chr((ord(i) - 91 - key) % 6 + 91)
			plane_text += char

		elif ord(i) >= 122 and ord(i) <= 255:
			char = chr((ord(i) - 123 - key) % 133 + 123)
			plane_text += char

		else :
			plane_text += i

	return plane_text
while True :
	print("1. Encrypt a text")
	print("2. Decrypt a text")
	print("3. Exit")
	chose = input("Enter your choice: ")

	if chose == "1" :
		text = input("Enter any text :")
		key = int(input("Enter any key :"))
		cipher_text = encrypt(text, key)

		print(f"\nEncrypted Text: {cipher_text}")
		print(f"\nDecrypted Text: {text}")

	elif chose == "2" :

		text = input("Enter the encrypted text :")
		key= int(input("Enter the key :"))
		plain_text = decrypt(cipher_text, key)

		print(f"\nEncrypted Text: {text}")
		print(f"\nDecrypted Text: {plain_text}")

	elif chose == "3" :
		break
