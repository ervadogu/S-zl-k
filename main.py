meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL" : "Bir şakaya karşılık cevap",
            "AGGRO " : "Agresifleşmek/sinirlenmek",
            "SHEESH" : "Onaylamamak",
            "CREEPY" : "Korkunç",
            }


word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in meme_dict.keys():
   print(meme_dict[word])
else:
    print("Böyle bir kelime bulunamadı.")
