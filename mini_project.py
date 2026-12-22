from datetime import datetime
name=input("Enter Your name:")
Lists='''
Rice   Rs 10/kg
Sugar  Rs 20/kg
Oil    Rs 100/litre
salt   Rs 5/kg
Panner Rs 50/kg
Maggie Rs 12/pack
Boost  Rs 200/bottle 
'''
price=0
pricelist=[]
total_price=0
Final_price=0
items_list=[]
qty_list=[]
price_list=[]
tax=0
Amount=0
items={'rice':150,'sugar':20,'salt':120,'oil':100,'panner':50,'boost':200,'maggie':12}
while True:
    option=input("press 1 for list and 2 for exit:")
    if(option=='2'):
        print("Thank you for shopping")
        break
    elif(option=='1'):
        print(Lists)
        while True:
            inp1=input("To buy press 1 and 2 for exit:")
            if(inp1=='2'):
                print("Thank you for shopping")
                break
            elif inp1=='1':
                item=input("choose your items:").lower()
                while True:
                    qyt_input=input("Enter quantity:")
                    if(qyt_input.isdigit()):
                        quantity=int(qyt_input)
                        break
                    else:
                        print("please enter valid input")
                        #Rate for each time
            if item in items:
                        price=quantity*items[item]
                        pricelist.append((item,quantity,items[item],price))#to store multiple items in list so we use tuple , in list it can't taken so many arguments
                        total_price+=price
                        items_list.append(item)
                        qty_list.append(quantity)
                        price_list.append(price)
            else:
                        print("selected item is not available ,sorry for inconveinece") 

                        #total price with tax
            if(total_price>0):
                        tax=(total_price *12)/100
                        Amount=tax+total_price

                        #output
print(25*"=","Python Supermarket",25*"=")
print(28*"=","RGUKT")
print("Name",name,30* "")
now=datetime.now()
print(now)
print(75*"-")
print("S no",10*" ",'items',8*" ",'quantity',8*" ",'price')
for i in range(len(pricelist)):
    print(i,13* " ",items_list[i],8*" ",qty_list[i],8*" ",price_list[i])
print(75*"-")
print(50*" ","Total price:",total_price)
print(50*" ","Tax:",tax)
print(75*"-")
print(50*" ","Final Amount:",Amount)
print(75*"-")
print(20*" ","Thank you for shopping with us")
print(75*"-")
