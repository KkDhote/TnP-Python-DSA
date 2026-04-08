def sum(n):
    s=0
    while(n>0):
        s+=n%10
        n//=10
    return s
def isp(n):
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return "not prime"
    return "prime"
# n=int(input())
# print(sum(n))
# print(isp(n))
# a=input()
def f_r(s):
    d=dict()
    for i in s:
        d[i]=d.get(i,0)+1
    a=0
    for i in s:
        if d[i]==1:
            return i
    return ""
# print(f_r("leetcode"))
def re(s):
    a=""
    for i in range(len(s)-1,-1,-1):
        a+=s[i]
    return a
# print(re(a))
a,b=int(input()),int(input())
def n_v(nov,now):
    nof=(now-2*nov)//2
    return [nof,nov-nof]
print("4w:",n_v(a,b)[0],"\n2w:",n_v(a,b)[1])