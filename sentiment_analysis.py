from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positif"
    elif polarity < 0:
        return "Negatif"
    else:
        return "Netral"

if __name__ == "__main__":
    print("Analisis Sentimen Sederhana")
    while True:
        kalimat = input("Masukkan kalimat ('exit' untuk keluar): ")
        if kalimat.lower() == "exit":
            break
        hasil = analyze_sentiment(kalimat)
        print(f"Sentimen: {hasil}\n")
