import pandas as pd

df = pd.read_csv('game_list.csv', header=None)

with open('games.ttl', 'w') as f:

    for _, row in df.iterrows():
        game = row[0]
        label = row[1].strip()
        year = row[2]
        platform = row[3].strip()
        publisher = row[4].strip()

        f.write(f':{row[0]} rdf:type :Game ;\n')
        f.write(f'                rdfs:label "{label}" ;\n')
        f.write(f'                :year \"{year}\"^^xsd:gYear ;\n')
        f.write(f'                :platform :{platform} ;\n')
        f.write(f'                :publisher :{publisher} .\n\n')
