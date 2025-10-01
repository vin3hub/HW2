def getCharfrequency(input_string):
 
    frequencydict = {}

    for char in input_string:
        if char in frequencydict:
            frequencydict[char] += 1
        else:
            frequencydict[char] = 1

    return frequencydict

def output(frequencydict):
    
    output_parts = []
   
    for char in frequencydict.keys():
        if char.isalnum():
            output_parts.append(f"{char}={frequencydict[char]}")

    return ", ".join(output_parts)

user_input = input("Enter string: ")

fullfrequencydict = getCharfrequency(user_input)

finaloutput = output(fullfrequencydict)

print(finaloutput)