
import streamlit as st
import random
import string

isim=st.text_input("Isim Giriniz",value="")
soyisim=st.text_input("Soyisim Giriniz",value="")
domain=st.text_input("Domain Giriniz",value="")

basharf=isim[0]
email= basharf+'.'+soyisim+'@'+domain
email=email.lower()

email = email.replace('ö', 'o')
email = email.replace('ü', 'u')
email = email.replace('ş', 's')
email = email.replace('ı', 'i')
email = email.replace('ç', 'c')
email = email.replace('ğ', 'g')

bhsec=random.choices(string.ascii_uppercase,k=2)
khsec=random.choices(string.ascii_lowercase,k=2)
rssec=random.choices(string.digits,k=2)
sssec=random.choices(string.punctuation,k=2)

sifre=bhsec+khsec+rssec+sssec
random.shuffle(sifre)

sifre=''.join(sifre)

st.write(email)
st.write(sifre)
st.button('yenile')

