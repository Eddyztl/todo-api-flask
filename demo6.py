# 定义一个计算购物总价

def price(unit_price,num,discount=1):
    '''

    :param unit_price: 商品单价
    :param num: 商品数量
    :param discount: 商品折扣
    :return: 购物总价
    '''
    total_price=unit_price*num*discount
    return total_price
total=price(unit_price=10,num=2,discount=0.8)
print(f"购物总价为：{total}")