d1={"welcome":18,"to":45,"the":18,"class":7}

print("DICTIONARY:"+ str(d1))
x=int(input("ENTER THE NUMBER TO CHECK FREQUENCY:"))
r=0
for key in d1:
    if d1[key]==x:
        r=r+1


print("FREQUENCY OF X:"+ str(r))