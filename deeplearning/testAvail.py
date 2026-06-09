import torch
######################
###Version checking###
######################
print(torch.__version__)
print(torch.cuda.is_available())
x = torch.rand(5, 3)
print(x)
######################
###0d,1d,2d Tensors###
######################
tensor0d=torch.tensor(1)
print("Create a scalar or 0 dimension tensor:",tensor0d)
tensor1d=torch.tensor([1,2,3])
print("Create a vector or 1 dimension tensor:",tensor1d)
tensor2d=torch.tensor([[1,2],[3,4],[5,6]])
print("Create 2 dimension tensor:",tensor2d)
######################
###0Type and precise##
######################