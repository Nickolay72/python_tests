from pygoogletranslation import Translator
trans = Translator()
print(trans.detect('Good Morning'))
trans.translate(src='en',  text='Good Morning', dest='es')
