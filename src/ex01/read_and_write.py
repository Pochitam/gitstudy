def csv_to_tsv(src='ds.csv', dst='ds.tsv'):
    with open(src, encoding='utf-8', newline='') as f:
        text = f.read()
    res, in_quotes = [], False
    for c in text:
        if c == '"':
            in_quotes = not in_quotes
        res.append('\t' if c == ',' and not in_quotes else c)
    with open(dst, 'w', encoding='utf-8', newline='') as f:
        f.write(''.join(res))


if __name__ == '__main__':
    csv_to_tsv()