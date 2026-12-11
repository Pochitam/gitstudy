def to_dictionary():
    list_of_tuples = [
    ('Russia', '25'),
    ('France', '132'),
    ('Germany', '132'),
    ('Spain', '178'),
    ('Italy', '162'),
    ('Portugal', '17'),
    ('Finland', '3'),
    ('Hungary', '2'),
    ('The Netherlands', '28'),
    ('The USA', '610'),
    ('The United Kingdom', '95'),
    ('China', '83'),
    ('Iran', '76'),
    ('Turkey', '65'),
    ('Belgium', '34'),
    ('Canada', '28'),
    ('Switzerland', '26'),
    ('Brazil', '25'),
    ('Austria', '14'),
    ('Israel', '12')
    ]
    dct = {}
    for country, n in list_of_tuples:
        if n not in dct:
            dct[n] = [country]
        else: dct[n].append(country)
    for key, value in dct.items():
        for konw in range(len(value)):
            print(f"'{key}' : '{value[k]}'")
            print("some changes")

if __name__ == "__main__":
    to_dictionary()
