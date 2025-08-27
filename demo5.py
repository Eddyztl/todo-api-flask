hidden_style = "玫瑰花"
mystery_box = input("请输入神秘盒子中的内容：")
while True:
    if mystery_box == hidden_style:
        print("恭喜你，你打开了神秘盒子，发现里面有一朵玫瑰花。")
        break
    else:
        mystery_box = input("很遗憾，你打开了神秘盒子，发现里面是空的。请重新输入神秘盒子中的内容：")