import pandas as pd
path = r'D:\Users\Administrator\Desktop\新建 XLSX 工作表.xlsx'
df = pd.read_excel(path)
print('成功读取表格数据：')
print(df)