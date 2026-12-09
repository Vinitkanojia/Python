# File Handling

import csv
# Q.1 Write a program to read a file and display its contents.
f=open("stu.csv","r")
data=f.read()
print(data)
f.close


# Q.2 Write a program to count the number of lines in a file.
f=open("stu.csv","r")
lines=f.readlines()
#to count the number of lines in the file
print("Number of lines in the file:", len(lines))
f.close()


# Q.3 Write a program to count the number of words in a file.
f=open("stu.csv","r")
data=f.read()
#to count the number of words in the file
words=data.split()
print("Number of words in the file:", len(words))
f.close()


# Q.4 Write a program to write 5 user-entered sentences to a file.
f=open("sentences.txt","w")
#to write 5 user-entered sentences to the file
for i in range(5):
    sentence=input("Enter a sentence: ")
    f.write(sentence + "\n")
f.close()


# Q.5 Write a program to append a list of strings to an existing file.
f=open("sentences.txt","a")
#to append a list of strings to the existing file
strings=["This is a new sentence.", "This is another sentence."]
for s in strings:
    f.write(s + "\n")
f.close()


# Q.6 Write a program to read a file and print only lines containing a specfic words.
f=open("stu.csv","r")
# to read a specific word from the user and print lines containing that word
specific_word = input("Enter the specific word to search for: ")
for line in f:
    if specific_word in line:
        print(line.strip())
        
f.close()


# Q.7 Write a program to replace a specfic word in a file and save changes.
f=open("stu.csv","r")
data=f.read()
print("Original data in the file:")
print(data)
f.close()
# to replace a specific word in the file and save changes
specific_word = input("Enter the specific word to replace: ")
new_word = input("Enter the new word: ")
data = data.replace(specific_word, new_word)

f=open("stu.csv","w")
f.write(data)
print("Data after replacing the word:")
print(data)
f.close()


# Q.8 Write a program to merge the contents of two text files into a thrid file.
f1=open("file1.txt","r")
f2=open("file2.txt","r")
f3=open("file3.txt","w")

data1=f1.read()
data2=f2.read()
#merge the content of two text files into a thord file
f3.write(data1 + "\n" + data2)
print("Contents of file1.txt and file2.txt have been merged into file3.txt")
f1.close()
f2.close()
f3.close()


# Q.9 Write a program to read a CSV file and display its contents in a formatted way.
import csv

f=open("stu.csv","r")
reader=csv.reader(f)
for row in reader:
    print("{:<10} {:<10} {:<10}".format(*row))  
f.close()


# Q.10 Write a program to back up a file by copying its contents to another file.
f=open("stu.csv","r")
# backup the contents of stu.csv to stu_backup.csv
backup_file=open("stu_backup.csv","w")
backup_file.write(f.read())
print("Backup of stu.csv has been created as stu_backup.csv")
f.close()
backup_file.close()





