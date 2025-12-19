import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# 定义一个简单的全连接神经网络
class DNN(nn.Module):
    def __init__(self, input, hidden1, hidden2, classes):
        # 初始化DNN类，并传入输入层、隐藏层和输出层的神经元数量
        super(DNN, self).__init__()
        self.l1 = nn.Linear(input, hidden1)
        # 定义第一层线性层，输入神经元数量为input，输出神经元数量为hidden1
        self.rule = nn.ReLU()
        # 定义激活函数为ReLU
        self.l2 = nn.Linear(hidden1, hidden2)
        self.l3 = nn.Linear(hidden2, classes)
        # 定义第二层线性层，输入神经元数量为hidden1，输出神经元数量为hidden2
        # 定义第三层线性层，输入神经元数量为hidden2，输出神经元数量为classes

    def forward(self, input_tensor):
        out = self.l1(input_tensor)
        out = self.rule(out)
        out = self.l2(out)
        out = self.rule(out)
        out = self.l3(out)
        return out

# 创建一个DNN模型，输入神经元数量为784，隐藏神经元数量分别为16和16，输出神经元数量为10
model = DNN(784, 16, 16, 10)

# 定义损失函数为交叉熵损失函数
criterion = nn.CrossEntropyLoss()

# 定义优化器为Adam优化器
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 读取数据集
data = pd.read_csv("D:/VS_Projects/VScode_Python/SVM支持向量机/train.csv")

# 数据标准化
ss = StandardScaler()

train_image = data.iloc[:, 1:]
train_label = data.iloc[:, 0]

# 划分训练集和测试集
x_train, x_test, y_train, y_test = train_test_split(train_image, train_label, test_size=0.2, random_state=2)

x_train = ss.fit_transform(x_train)
x_test = ss.transform(x_test)

# 创建训练数据集和数据加载器
train_data = TensorDataset(torch.tensor(x_train.astype('float32')), torch.tensor(y_train.values))
train_loader = DataLoader(train_data, batch_size=32, shuffle=True)

# 设置模型为训练模式
model.train()

# 训练模型
colect = []
for epoch in range(20):
    for i, (x, y) in enumerate(train_loader):
        output = model(x)
        loss = criterion(output, y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        if (i + 1) % 300 == 0:
            print('Epoch [{}/{}], Step [{}/{}], Loss: {:.4f}'
                  .format(epoch + 1, 20, i + 1, 938, loss.item()))
    colect.append(loss.item())

# 绘制损失曲线
plt.figure(figsize=(10, 6))
plt.plot(colect)
plt.xlabel('Step')
plt.ylabel('Loss')
plt.show()

# 测试模型
test_data = TensorDataset(torch.tensor(x_test.astype('float32')), torch.tensor(y_test.values))
test_loader = DataLoader(test_data, batch_size=32, shuffle=True)

model.eval()
right = 0
total = 0
for x, y in test_loader:
    output = model(x)
    _, pred = torch.max(output.data, 1)
    right += (pred == y).sum().item()
    total += y.size(0)

print('Accuracy: {:.4f}'.format(right / total))

# 创建示例输入张量
dummy_input = torch.randn(1, 1,784)  # batch_size=1, channel=1, height=28, width=28
import torch.onnx

# 定义导出路径
onnx_model_path = 'resnet_model.onnx'

# 导出模型
torch.onnx.export(
    model,                  # 要导出的模型
    dummy_input,            # 示例输入
    onnx_model_path,        # 导出的 ONNX 文件名
    export_params=True,     # 导出训练好的权重
    opset_version=11,       # ONNX 的 opset 版本
    do_constant_folding=True,  # 是否执行常量折叠优化
    input_names=["input"],  # 输入名称
    output_names=["output"], # 输出名称
    dynamic_axes={"input": {0: "batch_size"}, "output": {0: "batch_size"}}  # 动态轴设置（可选）
)

print(f"模型已成功导出为 ONNX 格式：{onnx_model_path}")
