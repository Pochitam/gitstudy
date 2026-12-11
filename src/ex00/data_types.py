def data_types():
    i, s, f, b, lst, dct, tpl, st = 1, '', 1.1, True, [], {"key":"value"}, (), {1, 2, 3,}
    types = [
        type(i).__name__,
        type(s).__name__,
        type(f).__name__,
        type(b).__name__,
        type(lst).__name__,
        type(dct).__name__,
        type(tpl).__name__,
        type(st).__name__,
        ]
    print("!!!!!" + ", ".join(types) + "]")



if __name__ == '__main__':
    data_types()#change
