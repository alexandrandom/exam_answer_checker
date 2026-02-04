import pandas as pd
import random

#bc it was truncating strings before :(
pd.set_option('display.max_colwidth', 1)
df = pd.read_csv('referencja.csv', index_col=False)


#choose random df index of a row
random_index_pick=random.choice(df.index)
pd.set_option('display.max_colwidth', 1)

df[df.index==random_index_pick]

print("-----------------------")
print("zadanie nr",df[df.index==random_index_pick]["nr zadania"].to_string(index=False), "zestaw nr", df[df.index==random_index_pick]["nr zestawu"].to_string(index=False), "z", df[df.index==random_index_pick]["tytuł pliku"].to_string(index=False))
print("-----------------------")

print(df[df.index==random_index_pick]["polecenie"].to_string(index=False))
print(df[df.index==random_index_pick]["treść odpowiedzi"].to_string(index=False).replace('; ',f';\n'))
odp = input("wybierz odpowiedź: ")
if odp.lower() == df[df.index==random_index_pick]["dobra odpowiedź"].to_string(index=False).lower():
    print("dobra odp :)")
else:
    print("incorrect, poprawna odp to:",df[df.index==random_index_pick]["dobra odpowiedź"].to_string(index=False))