PYTHON.py

nov file: command + n / ctrl + n

potenciranje: **
celostevilsko deljenje: //
deljenje po modulu: % (uporabno za definiranje npr sodosti/lihosti)
cela stevila (integer): int
decimalna stevila: floatf5f5
absolutna vrednost: abs(-1) .... dobimo 1


struktura in ime: niz = str (string)
prazen niz: ""
dodaj 1 element: niz += znak
dodaj vec elementov: niz += niz2
sestevanje na nizih: 'niz1' + 'niz2' ... dobimo niz1niz2 , temu pravimo lepljenje nizov oz konkatenacija
mnozenje na nizih: 'niz1' * 3 .... dobimo niz1niz1niz1 (ni pa mozno mnoziti dveh nizov npr. 'niz1'*'niz2' ... Error)
stevila kot nizi: '3' + '5' ... dobimo 35 (tega ni mozno mnoziti, saj sta oba niza, ne pa stevili)

FUNKCIJE
ime_funkcije ( argument_1 , argument_2 , ... , argument_n )

Ce bi zeleli izvedeti, kateremu podatkovnemu tipu pripada nek podatek, bi lahko npr. poklicali funkcijo type:
>>> type (1)                 
< class ’ int ’ >          (vse to pisemo v interaktivno konzolo)
>>> type (1.0)
< class ’ float ’ >
>>> type ( ’ niz ’)
< class ’ str ’ >
