import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import time

import torch
import torch.nn as nn
import torch.utils.data as Data
import torch.nn.functional as F
import torch.optim as optim
from torchvision import transforms
from torchvision.datasets import ImageFolder
from torchvision import models
import os

#RESblock
class ResidualBlock(nn.Module):
    def __init__(self, channels):
        super(ResidualBlock, self).__init__()
        self.conv=nn.Sequential(nn.Conv2d(channels, channels, kernel_size=3,stride=1, padding=1),
                                nn.ReLU(),
                                nn.Conv2d(channels, channels, kernel_size=3,stride=1, padding=1),
        )
    def forward(self,x):
        return F.relu(self.conv(x)+x)
    
class ImfwNet(nn.Module):
    def __init__(self):
        super(ImfwNet, self).__init__()
        self.downsample=nn.Sequential(
            nn.ReflectionPad2d(padding=4),
            nn.Conv2d(3,32,kernel_size=9,stride=1),
            nn.InstanceNorm2d(32,affine=True),
            nn.ReLU(),
            nn.Conv2d(32,64,kernel_size=3,stride=2),
            nn.InstanceNorm2d(64,affine=True),
            nn.ReLU(),
            nn.ReflectionPad2d(padding=1),
            nn.Conv2d(64,128,kernel_size=3,stride=2),
            nn.InstanceNorm2d(128,affine=True),
            nn.ReLU()
        )
        self.res_blocks=nn.Sequential(
            ResidualBlock(128),
            ResidualBlock(128),
            ResidualBlock(128),
            ResidualBlock(128),
            ResidualBlock(128),
        )
        self.upsample=nn.Sequential(
            nn.ConvTranspose2d(128,64,kernel_size=3,stride=2,padding=1,output_padding=1),
            nn.InstanceNorm2d(64,affine=True),
            nn.ReLU(),
            nn.ConvTranspose2d(64,32,kernel_size=3,stride=2,padding=1,output_padding=1),
            nn.InstanceNorm2d(32,affine=True),
            nn.ReLU(),
            nn.ConvTranspose2d(32,3,kernel_size=9,stride=1,padding=4)
        )
    def forward(self,x):
        x=self.downsample(x)
        x=self.res_blocks(x)
        x=self.upsample(x)
        return x
    
myfwnet=ImfwNet()

data_transform=transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(256),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

dataset=ImageFolder('train',transform=data_transform)
data_loader=Data.DataLoader(dataset,batch_size=8,shuffle=True,num_workers=0)

vgg16=models.vgg16(pretrained=True)
vgg=vgg16.features.eval()

def load_image(img_path,shape=None):
    image=Image.open(img_path)
    size=image.size
    if shape is not None:
        size=shape
        
    in_transform=transforms.Compose([
        transforms.Resize(size),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
    ])
    image=in_transform(image)[:3,:,:].unsqueeze(dim=0)
    return image

def im_convert(tensor:torch.Tensor):
    image=tensor.data.numpy().squeeze()
    image=image.transpose(1,2,0)
    
    image=image*np.array((0.229,0.224,0.225))+np.array((0.485,0.456,0.406))
    image=image.clip(0,1)
    return image

style=load_image(r"style.jpg",shape=(256,256))
plt.figure()
plt.imshow(im_convert(style))
plt.axis('off')
plt.show()

def gram_matrix(tensor: torch.Tensor):
    b, c,h,w = tensor.size()
    tensor = tensor.view(b, c, h*w)
    tensor_t= tensor.transpose(1, 2)
    gram=tensor.bmm(tensor_t) / (c * h * w)
    return gram

def get_featrues(image,model,layers=None):
    if layers is None:
        layers = {'3':'relu1_2',
                  '8':'relu2_2',
                  '15':'relu3_3',
                  '22':'relu4_3'}
    
    features={}
    x = image
    for name,layer in model._modules.items():
        x = layer(x)
        if name in layers:
            features[layers[name]] = x
    
    return features

style_layer= {'3':'relu1_2',
                  '8':'relu2_2',
                  '15':'relu3_3',
                  '22':'relu4_3'}

content_layer={'15':'relu3_3'}

style_features=get_featrues(style,vgg,layers=style_layer)

style_grams={layer:gram_matrix(style_features[layer]) for layer in style_features}

style_weight=1e5

content_weight=1

tv_weight=1e-5

optimizer=optim.Adam(myfwnet.parameters(),lr=1e-3)

if __name__=='__main__':
    myfwnet.train()
    since = time.time()
    for epoch in range(501):
        print('Epoch {}/{}'.format(epoch+1, 500))
        content_loss_all=[]
        style_loss_all=[]
        tv_loss_all=[]
        all_loss=[]
        
        for step,batch in enumerate(data_loader):
            optimizer.zero_grad()
            
            content_images=batch[0]
            transformed_images=myfwnet(content_images)
            transformed_images=transformed_images.clamp(-2.1,2.7)
            content_features=get_featrues(content_images,vgg,layers=content_layer)
            transformed_featrues=get_featrues(transformed_images,vgg)
            
            content_loss=F.mse_loss(transformed_featrues['relu3_3'],content_features['relu3_3'])
            content_loss=content_loss*content_weight
            
            y=transformed_images
            tv_loss=torch.sum(torch.abs(y[:,:,-1:,:]-y[:,:,:1,:]))+torch.sum(torch.abs(y[:,:,:,-1:]-y[:,:,:,:1]))
            tv_loss=tv_loss*tv_weight
            
            style_loss=0
            transformed_grams={layer:gram_matrix(transformed_featrues[layer]) for layer in transformed_featrues}
            
            for layer in style_grams:
                transformed_gram=transformed_grams[layer]
                style_gram=style_grams[layer]
                style_loss+=F.mse_loss(transformed_gram,style_gram.expand_as(transformed_gram))
                style_loss=style_loss*style_weight
            loss=content_loss+style_loss+tv_loss
            loss.backward(retain_graph=True)
            optimizer.step()
            content_loss_all.append(content_loss.item())
            style_loss_all.append(style_loss.item())
            tv_loss_all.append(tv_loss.item())
            
            if epoch%100==1:
                print('step:{},content_loss:{:.4f},style_loss:{:.4f},tv_loss:{:.4f}'.format(step,content_loss.item(),style_loss.item(),tv_loss.item()))
                print(time.time()-since)
                plt.figure()
                im=transformed_images[1,...]
                plt.axis('off')
                plt.imshow(im_convert(im))
                plt.show()
            
