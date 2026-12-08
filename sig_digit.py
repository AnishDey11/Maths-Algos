# Significant digit

from decimal import Decimal,ROUND_HALF_EVEN
num=input("Enter a real number: ")
k=int(input("Enter total digits for rounding: "))
digits=num.lstrip("-").replace(".","").lstrip("0").rstrip("0")
sig=len(digits) if digits else 1
if k<=0:
    print("Invalid k")
    exit()
d=Decimal(num)
if d==0:
    result=d
else:
    factor=Decimal("1").scaleb(d.adjusted()-k+1)
    result=d.quantize(factor,rounding=ROUND_HALF_EVEN)
print("Number of significant digits:",sig)
print("Rounded number:",format(result,"f"))
