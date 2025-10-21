import pandas as pd
# creating data
table1 = pd.DataFrame({'Size': ['Small', 'Medium', 'Large', 'ExtraLarge']})

# ordinal encoding
size_map = {
    'Small': 1,
'Medium': 2,
'Large': 3,
'ExtraLarge': 4
}

encoded_value = []
for value in table1['Size']:
    encoded_value.append(size_map[value])

table1['Size_encoded'] = encoded_value
print(table1)