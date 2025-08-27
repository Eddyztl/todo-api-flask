# 根据用户的消费金额来判断会员等级

money = float(input("请输入你的消费金额："))
if money<1000:
    print("你是普通会员")
elif 1000<=money<2000:
    print("你是铜牌会员")
elif 2000<=money<3000:
    print("你是银牌会员")
else:
    print("你是钻石会员")