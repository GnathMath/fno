import csv
predicted="F:\\Gokulnath\\Python\\Stock prices\\Historical data\\predicted17082020.csv"
actual="F:\\Gokulnath\\Python\\Stock prices\\Historical data\\cm17AUG2020bhav.csv"
f1=open(predicted)
f2=csv.reader(f1)
f=list(f2)
f1.close()
g1=open(actual)
g2=csv.reader(g1)
g=list(g2)
g1.close()
for i in f:
    if len(i)>1:
        who=i[0]
        highleft=float(i[1])
        highright=float(i[2])
        lowleft=float(i[4])
        lowright=float(i[5])
        closeleft=float(i[7])
        closeright=float(i[8])
        if highleft>closeright and lowright>closeleft:
            a=0
        if highleft<closeright and lowright<closeleft:
            b=0
        if highleft>closeright and lowright<closeleft:
            c=0
print("a,b,c")
