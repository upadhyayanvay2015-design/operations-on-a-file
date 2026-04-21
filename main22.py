file = open("codingal.txt","r")
print(file.read())
file.close()

fw=open("codingal.txt","w")
fw.write("In codingal, you can also give a reference to your friend to join codingal and learn coding.")
fw.close()

fa=open("codingal.txt","a")
fa.write("Codingal is a great platform to learn coding.")
fa.close()