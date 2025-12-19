import pandas as pd
import numpy as np
arrays = [
    ['John', 'John', 'Lisa', 'Lisa'],
    ['Accounting', 'Engineering', 'Accounting', 'Engineering']
]

# 使用from_arrays创建MultiIndex
multi_index = pd.MultiIndex.from_arrays(arrays, names=('Name', 'Department'))
print(multi_index)