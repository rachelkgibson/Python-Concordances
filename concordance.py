# concordance.py

# Creates an index to the words of a text that the user inputs. 
# The index is a dictionary that maps each word to the line on which it appears. 
# The program also prints the total number of lines and unique words in the text.
# Use Jabberwocky.txt or Prufrock.txt to test the program. 
 
import string
Concordance = {}
words = []

# Makes a new string that removes punctuation from s and makes s lowercase.
def RemovePunctuations(s):
    for line in range(len(s)):          # In each line will be stripped of its punctuation and will be set in lowercase.
        x = s[line].lower()             # Lowercase.
        x = x.strip(string.punctuation) # Strip punctuation.
        s[line] = x                     # Changes the line. 
    return s                            # Returns to main.
# Adds a new word into the Concordance dictionary.           
def AddWord(word, lineNumber, C):
    if word in Concordance.keys():           # If the word is in the dictionary, add its line number.
        Concordance[word].append(lineNumber)
    else:
        Concordance[word] = [lineNumber]     # Else add the word to the dictionary. 

# Handles the output
def PrintEntry(word, C):
    for word in C.keys():            # For every word in the Concordance's keys, append to list, and sort.
        words.append(word)
        words.sort()
    for word in words:               # Print these words.
        print(word, " ", end='')
        for num in C[word]:          # Print the word's associated value from the Concordance dictionary.
            print(num, " ", end='')
        print()
   
# Calls all of the functions within main.
def main():
    lineNumber = 0                              # Sets lineNumber to 0.
    user_input = input("Enter a file name: ")   # Asks user to input a file.
    file = (open(user_input, "r"))              # Opens file.
    text = file.readlines()                     # Reads the lines of the file, stores in variable text. 
    file.close()                                # Closes file. 

    for line in text:                           # Reads through each line of text.
        s = line.split()                        # Returns a list of words in each line.
        if line.strip() != "":                  # If the string does not contain whitespace, increase lineNumber.
            lineNumber = lineNumber + 1
            s = RemovePunctuations(s)           # Remove the punctuation.
        for word in s:                          # For each word in s, if the word does not equal whitespace, assign
            if word != "":                      # s to word and run AddWord function.
                s = word
                AddWord(s, lineNumber, Concordance)
                
    PrintEntry(lineNumber, Concordance)         # Formats and prints the output.
    print("I found", lineNumber, "lines containing", len(words), "unique words.")

    
        
main()
    