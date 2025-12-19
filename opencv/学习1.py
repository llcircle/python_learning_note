import numpy as np
from matplotlib import pyplot as plt
import cv2
str1="D:\\vsc++\\vscode python\opencv\image\pic1.jpg"
#im=cv2.imread(str1)
img=cv2.imread(str1)
plt.imshow(img, cmap = 'gray', interpolation = 'bicubic')
plt.xticks([]), plt.yticks([])  # 隐藏x、y轴
plt.show()
# cv2.waitKey(0)
# cv2.destroyAllWindows()