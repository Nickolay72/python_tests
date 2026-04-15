import argparse

args = argparse.ArgumentParser(description='описание того что делает программа')
args.add_argument('path', help='описание параметра')
args.add_argument('-e','--english', action='store_true', help ='описание параметра2')
options =args.parse_args()

english=options.english

with open(options.path, encoding='utf-8') as text_file:
    words = text_file.read().split()

words_count = len(words)
if english:
    print('English:', words_count)
else:
    print('Russian:', words_count)