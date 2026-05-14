with open("C:/Users/raoka/OneDrive/Desktop/abc.txt") as f:
    f.write('''multiple
lines
demonstration''')
    f.seek(0)
    print(f.read())
    f.seek(0)
    print()
    print(f.readlines())
