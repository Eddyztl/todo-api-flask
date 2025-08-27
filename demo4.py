# 通过输入书名来搜索对应的介绍

books_dict={
    "三国演义":"罗贯中",
    "水浒传":"施耐庵",
    "西游记":"吴承恩",
    "红楼梦":"曹雪芹"
}

books_name=input("请输入你要查询的书籍名称：")
if books_name in books_dict:
    print("你要查询的数据是：",books_name,"作者如下：")
    print(books_dict[books_name])
else:
    print("你要查询的数据不存在")
    print("本网站总共收录了：",len(books_dict),"本书籍")