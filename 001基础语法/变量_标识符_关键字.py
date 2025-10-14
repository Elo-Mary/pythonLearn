# @Time: 2025/10/9  00:07
# @Author: sulicat
# @File: 变量_标识符_关键字.py
# @Software: PyCharm

# demo3 ------------第一个python程序
print("hello, world")

# 单行注释

'''
多行注释1
快捷键也是ctrl+/
单引号'可以用双引号"来代替
'''

# demo4 ------------变量_标识符和关键字
a = 10
b = "张三"
c = 2.00

print(type(a))
print(type(b))
print(type(c))

a1, a2, a3 = 10, 'A', "str"

# 查看所有关键字
import keyword

print(keyword.kwlist)
