# import pandas as pd
# import torch
# from torch.utils.data import Dataset

# class CSVDataset(Dataset):
#     def __init__(self, csv_file):
#         """
#         Args:
#             csv_file (str): 路径到CSV文件。
#         """
#         # 使用pandas读取CSV文件
#         self.data_frame = pd.read_csv(csv_file)

#         # 第1列是标签，其余列是特征
#         self.labels = self.data_frame.iloc[:, 0].values.astype(int)  # 第1列作为标签
#         self.features = self.data_frame.iloc[:, 1:].values.astype(float)  # 其余列作为特征

#     def __len__(self):
#         return len(self.data_frame)

#     def __getitem__(self, idx):
#         # 获取特征和标签
#         feature = self.features[idx]  # 特征在第2列及之后
#         label = self.labels[idx]  # 标签在第1列

#         # 将数据转换为Tensor
#         feature = torch.tensor(feature, dtype=torch.float32)
#         label = torch.tensor(label, dtype=torch.long)

#         return feature, label
    
# csv_file_path = "D:/VS_Projects/VScode_Python/SVM支持向量机/train.csv"
# dataset = CSVDataset(csv_file_path)

# # 打印数据集大小
# print(f"Dataset size: {len(dataset)}")

# # 获取第一个样本
# first_sample = dataset[0]
# print(f"First sample: {first_sample}")

import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
import numpy as np

class CustomDataset(Dataset):
    def __init__(self, csv_file, transform=None):
        self.data_frame = pd.read_csv(csv_file)
        self.transform = transform

    def __len__(self):
        return len(self.data_frame)

    def __getitem__(self, idx):
        row = self.data_frame.iloc[idx]
        image = row[:-1].values.astype(np.uint8).reshape(28, 28)
        label = int(row[-1])

        if self.transform:
            image = self.transform(image)

        return image, label

# 定义数据变换
transform = transforms.Compose([
    transforms.ToTensor(),
    # transforms.Normalize([0.5], [0.5])
])

# 创建数据集和 DataLoader
csv_file =  "D:/VS_Projects/VScode_Python/SVM支持向量机/train.csv" # 替换为你的 CSV 文件路径
dataset = CustomDataset(csv_file=csv_file, transform=transform)

# 打印数据集大小
print(f"Dataset size: {len(dataset)}")

# 获取第一个样本
first_sample = dataset[0]
print(f"First sample: {first_sample}")