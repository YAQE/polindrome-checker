def is_palindrome(word):
    start = 0
    end = len(word) - 1
    while start < end:
        if word[start] != word[end]:
            return False
        start += 1
        end -= 1
    return True

print("WELCOME TO PALİNDROME CHECKER \n \n")

while True:
    print("press '1' to check it \n")
    print("press '2' for nothing \n")
    print("press 'q' to quit \n")

    choose = input("lütfen yapmak istediğiniz işlemi seçiniz: ")

    if choose == '1':
        while True:
                print("write 'quit' for the exit. ")
                kelime = input("Bir Kelime Girin:")
                kelime = kelime.strip().lower()
                if kelime.isalpha() and kelime != 'quit':
                    if is_palindrome(kelime):
                        print("Bu Kelime Bir Pandrome'dur.")
                    else:
                        print("Bu Kelime Pandrome DEĞİLDİR")
                elif not kelime.isalpha():
                    print("Geçersiz Giriş.")
                elif kelime == 'quit':
                    break
                else:
                    print("Lütfen kelime giriniz.")
                    continue
    elif choose == '2':
        print("UPS! THERE İS NOTHİNG COME ON DUDE YOU CAN DO İT")
        continue

    elif choose == 'q':
        break