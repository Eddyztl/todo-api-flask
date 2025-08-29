import pandas as pd
import matplotlib.pyplot as plt

# 1. 读取Excel文件
df = pd.read_excel('工单Python.xlsx')

# 2. 数据初探：查看基本信息
print("=== 数据基本信息 ===")
print(df.columns.tolist())
