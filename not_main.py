def grades (x):
    i = 0
    counter = 0
    while(i<len(x)):
        counter += x[i]
        i += 1
    return counter/len(x)