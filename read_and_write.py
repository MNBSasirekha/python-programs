fp=open("C:/Users/raoka/OneDrive/Desktop/abc.txt" , "w")
fp.write("python programmong")
fp.close()

fp=open("C:/Users/raoka/OneDrive/Desktop/abc.txt", "r")
print(fp.read())
fp.close()

fp=open("C:/Users/raoka/OneDrive/Desktop/abc.txt","a")
fp.write("this is a demonstration in pytho programming")
fp.close()

fp=open("C:/Users/raoka/OneDrive/Desktop/abc.txt","r")
print(fp.readlines())
fp.close()
