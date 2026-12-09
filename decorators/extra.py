products= {
    "laptop": 6000,
    "tablet":4038,
    "phone": 83894
}
a= max(products.items(),key= lambda x:x[1])
print(a)