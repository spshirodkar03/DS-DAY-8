#Regular Expression -----------------------------

# import re
# count=0
# pattern=re.compile("function")
# matcher=pattern.finditer("A function in python is defined by a def statement. python The general syntax looks like this: def function name(Parameter list): statements, i.e. the function body. The parameter python list consists of none or more parameters.  ")
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurrences:",count)  


#
# import re
# count=0
# matcher=re.finditer("Hi","HiHiHiHi")
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurrences:",count)  


#
# import re
# obj=input("enter any character:")
# objmatch=re.finditer(obj,"a7b @k29z")
# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())

#match=It always match the start of the paragraph
#match()function operation
# import re
# a = input("enter string to  perform none operation ")
# mtch =re.match(a,"python is interresting language")
# print(mtch)
# if mtch!=None:
#     print("match found at beginning level..")
#     print(mtch.start(),"",mtch.end())
# else:
#     print("there is no match found at beginning level..")


#fullmatch: as a name suggest when we have to match full string the given pattern then we have to use fullmatch() function
# import re
# a = input("enter string to  perform none operation ")
# mtch =re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("There is no matching at beginning level:")


#search()function
#if the match is found anywhere in the string then it return object else it will return None
# import re
# a = input("enter string to  perform match operation: ")
# mtch =re.fullmatch(a,"python sss dynamic lannn")
# print(mtch)
# if mtch!=None:
#     print(mtch.start()," ",mtch.end()," ",mtch.group)
# else:
#     print("There is no matching anywhere:")    


#
# import re
# a = input("enter string to  perform match operation: ")
# f=open('demo.txt','r')
# c=f.read()
# mtch=re.match(a,c)
# print(mtch)
# if mtch!=None:
#     print("match found at beginning level")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("there is no matching at beginning level")    


#Findall() function
#this function return a list which containing all matches
# import re
# mtch=re.findall('[^0-9]',"abch3hdh5bk72Q$&*")
# print(mtch)


#substitute()function
#this function perform substitution or replacement re.sub(expression,replacement,string)here every match pattern will be replaced by provided replacements

# import re
# obj=re.subn('[1-7]','@','ab3gd6nkl7')
# print(obj)
# print("The string is=",obj[0])
# print("The number of replacement is=",obj[1])


#WAP to check nthe valid mobile number
# import re
# mo=input("Enter mobile number")
# obj=re.fullmatch(r"[6-9]\d{9}",mo)
# if obj!=None:
#     print("valid mobile number")
# else:
#     print("Invalid mobile number")   



#WAP to check whether the given mail id is valid gmail id or not
# import re
# s=input("Enter mail id:")
# m=re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
# if m!=None:
#     print("Valid E-mail Id")
# else:
#     print("Invalid E-mail id")    



#WAP to check whether the given file exits or not if it is available then  print its content
# import os,sys
# fname=input("Enter file name:")
# if os.path.isfile(fname):
#      print("File exits:",fname)
#      f=open(fname,"r")
# else:
#      print("File does not exits:",fname)
#      sys.exit()
# print("The content of file is:") 
# data=f.read()
# print(data)         