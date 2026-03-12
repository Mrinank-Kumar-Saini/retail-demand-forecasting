## Question:- write a regular expression to match 2 character of the given string S = "Skyllx for tech"
# import re
# S = "Skyllx for tech"
# res = re.findall(r"\b\w{2}", S)
# print(res)


##Question:- write a regular expression to match the first word of the String S = "Skyllx for tech"
# import re
# S = "Skyllx for tech"
# res = re.findall(r"^\w+", S)
# print(res)


##Question:- write a regular expression to match given date from the string S = "9808111112 Krishnakant 02/10/1994 kk@skyllx.com
# import re
# S = "9808111112 Krishnakant 02/10/1994 kk@skyllx.com"
# res = re.findall(r"\d{2}/\d{2}/\d{4}", S)
# print(res)


##Question:- write a regular expression to validate or match the indian pin code from the given data that it should be of 6 digits and should not start from 0
# import re
# S = "123456  5600526  082007  254651  324005"
# res = re.findall(r"\b[1-9]\d{5}\b", S)
# print(res)


##Question:- write a regular expression to match HTML end tags.
import re
S = "<html></html>  <body></body>  <h1></h1>"
res = re.findall(r"</\w+>", S)
print(res)


##Question:- write a regular expression to match HTML opening tags.
import re
S = "<html></html>  <body></body>  <h1></h1>"
res = re.findall(r"<\w+>", S)
print(res)