from pathlib import Path

p = open('FileHandling/Practice.txt','a')
# p.write("Hello Everyone. Nice to meet you!!!")
# p.write(" Hyy Guys")
# print(p.readlines())
# p.close()
p.write("You see, the problem with writing one big paragraph, which I like to do, is that it looks like crap.\n And then you have to take into consideration that it’s a column.\n The very definition of a column is something that’s not very wide and rather skinny.\n And skinny text looks even longer when you print it in newspapers, because they print your words in columns. No one likes to read long strings of crap, but I suppose you do if you’ve gotten this far.\n But as I was saying, I’m writing on two topics.\n They are alarm clocks and Black Mountain Road, and they have nothing to do with each other.")
p.close()