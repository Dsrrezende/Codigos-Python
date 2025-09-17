import matplotlib.pyplot as plt
x= [1,2,3,4,5]
y= [1,4,9,16,25]
plt.plot(x,y,label= "dados")
plt.ylabel("Eixo Y")
plt.xlabel("Eixo X")
plt.title("Título do gráfico")
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5])
plt.yticks([1,4,9,16,25])
plt.plot(x,y,color = "r")
plt.legend()
plt.show()
