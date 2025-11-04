import csv
predicted="F:\\Gokulnath\\Python\\Stock prices\\Historical data\\predicted19082020.csv"   # Change this whenever you want
f1=open(predicted)
f2=csv.reader(f1)
f=list(f2)
o1=open("F:\\Gokulnath\\Python\\Stock prices\\Historical data\\shortlisted19082020.csv","a",newline="")
o=csv.writer(o1)
for i in f:
    if len(i)>2:
##        print(i)
        highleft=float(i[1])
        highright=float(i[2])
        lowleft=float(i[4])
        lowright=float(i[5])
        closeleft=float(i[7])
        closeright=float(i[8])
        if highleft>closeright and lowright>closeleft:
            o.writerow([i[0]])
        if highleft<closeright and lowright<closeleft:
            o.writerow([i[0]])
        if highleft>closeright and lowright<closeleft:
            o.writerow([i[0]])
o1.close()
