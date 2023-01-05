import numpy as np

x = []
y = []

i = 0

for line in Lines:
	line_list = line.split(' ')
	if len(line_list) > 11:
		if line_list[11] == "loss:":
			print(line_list[11],line_list[16])
			i+=1
			x.append(i)
			y.append(float(line_list[16].split(',')[0]))

from matplotlib import pyplot as plt


plt.plot(x[:-1:100],y[:-1:100], color="red")
plt.title('Training loss')
plt.ylabel('MSE')
plt.xlabel('epoch')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('/mnt/c/Users/vikas/Documents/Research/Diffusion_models/3D_Diffusion/results/overfit_chair/training_loss.jpg')
plt.clf()