#计算商品价格
price_str=input("请输入商品的单价")
quantity_str=input("请输入商品的数量")

#将字符串类型转换为浮点型
price=float(price_str)
quantity=int(quantity_str)

#计算总价
total_price=price*quantity
#输出总价
print("购买这些商品的总价为：",total_price)
