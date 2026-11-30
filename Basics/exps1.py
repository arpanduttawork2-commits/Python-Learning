s="Hello world! *&&*This is a Python program@# to find the count of words in a sentence"

import re


# Find all matches (excluding letters, digits, and whitespace)
matches = re.finditer(r'[^a-zA-Z0-9\s]+', s)

spans=[match.span() for match in matches]
print(spans)

for i in range(0,len(spans)):
    s=s[0:spans[i][0]]+s[spans[i][1]:]
    diff=spans[i][1]-spans[i][0]
    spans[i+1:]=[(i-diff,j-diff) for (i,j) in spans[i+1:]]
print(s)

st=set(s.split())
l1=list(s.split())
res=[(ele,l1.count(ele)) for ele in st]
n1=max([len(i) for (i,j) in res])
print(n1)
for (i,j) in res:
    print(f"{i}{' '*(n1-len(i))}:{j}")