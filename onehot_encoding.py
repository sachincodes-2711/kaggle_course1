import pandas as pd

table2 = pd.DataFrame({'Color': ['red', 'green', 'blue' , 'yellow', 'orange']})

Catagories = []
for value in table2['Color']:
    if value not in Catagories:
        Catagories.append(value)
    else:
        Catagories.append(None)

color_matrix = []
for value in table2['Color']:
    row = []
    for catagory in Catagories:
        if value == catagory:
            row.append(1)
        else:
            row.append(0)
    color_matrix.append(row)


for i,cat in enumerate(Catagories):
    table2[cat] = [row[i] for row in color_matrix]

print(table2)
