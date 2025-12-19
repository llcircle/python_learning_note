import pandas as pd
import numpy as np
# 创建日期范围
date_range = pd.date_range(start='2024-10-01', end='2024-12-01')
# 将日期范围转换为Series
date_series = pd.to_datetime(date_range)
print(date_series)
#一些日期处理
temp=date_series.weekday
print(temp)
temp=date_series.day
print(temp)


