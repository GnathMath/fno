# Import required libraries :
import numpy as np

# Define input features :
ninput_features =  np.array([[6380,6165.2],[6199,6358.95],[6388.9,6526.25],[6534.95,6555.75],[6498,6679]])
input_features =  ninput_features/10000
print (input_features.shape)
#input_features
#Maruti
##Open          High    Low     Close   Last            ToTradQty ToTradVal                     TotTrad
##6380	        6437.45	6125.05	6165.2	6172	6262.75	1836582	11473891228	03-Aug-20	142978
##6199	        6376.85	6185	6358.95	6360.55	6165.2	1223516	7709552985	04-Aug-20	102411
##6388.9	6597.7	6380	6526.25	6517	6358.95	2278683	14865889022	05-Aug-20	168264
##6534.95	6585.85	6434.4	6555.75	6551.25	6526.25	1233253	8014764095	06-Aug-20	103982
##6498	        6749.5	6481.85	6679	6665	6555.75	1568000	10420400275	07-Aug-20	122724
##6690	        6728.7	6576	6608.9	6599	6679	1601753	10644045510	10-Aug-20	103576
##6665	        6713.5	6611	6649.2	6648.7	6608.9	880811	5863468566	11-Aug-20	75125
##6609.95	6778.05	6592.1	6730.3	6730.05	6649.2	1114994	7479427645	12-Aug-20	76689
##6729.95	6772	6655	6731.65	6732	6730.3	1087096	7306279355	13-Aug-20	82991


# Define target output :
ntarget_output = np.array([[6358.95,6526.25,6555.75,6679,6608.9]])
target_output = ntarget_output/10000
# Reshaping out target ouptut into vector :
target_output = target_output.reshape(5,1)

#print(target_output.shape)

#target_output

# Define weights :
weights = np.array([[1.0],[1.0]])
#print(weights.shape)
#weights

# Bias weight :
bias = 0.3

# Learning Rate :
lr = 0.05

# Sigmoid function :

def sigmoid(x):
    return 1/(1+np.exp(-x))
##def xsigmoid(x):
##    return x/(1+np.exp(-x))

# Derivative of sigmoid function :

def sigmoid_der(x):
    return sigmoid(x)*(1-sigmoid(x))
#def xsigmoid_der(x):
#    return x*(xsigmoid(x)*(1-xsigmoid(x)))+xsigmoid(x)

# Main Logic for neural network :
# Running our code 10000 times :

for epoch in range(1000):
    inputs = input_features

    #Feedforward input :
    in_o = np.dot(inputs,weights) + bias

    #Feedforward output :
    out_o = sigmoid(in_o)
    #print(out_o.shape)
    #Backpropogation
    #Calculating error
    error = out_o - target_output
    #print(out_o,target_output,error)

    #Going with the formula :
    x = error.sum()
    #print(x)

    #Calcuating derivative :
    derror_douto = error
    douto_dino = sigmoid_der(out_o)

    #Multiplying individual derivatives :
    deriv = derror_douto * douto_dino

    # Multiplying with the 3rd individual derivative :
    # Finding the transpose of input_features :
    inputs = input_features.T
    deriv_final = np.dot(inputs,deriv)

    #Updating the weights values :
    weights -= lr * deriv_final

    #Updating the bias weight value :
    for i in deriv:
        bias -= lr * i
    

print(weights,bias)
print("If Input is the follwoing:")
print(input_features)
print(target_output)
print("Then the output for ",end="")
# Taking inputs :
nsingle_point = np.array([6665,6649.2])
single_point = nsingle_point/10000
print(single_point,end=" is ")
# 1st step :
result1 = np.dot(single_point, weights) + bias

# 2nd step :
result2 = sigmoid(result1)

# Print final result 6729.95
print(result2*10000-6730.3)
##Open          High    Low     Close   Last            ToTradQty ToTradVal                     TotTrad
##6380	        6437.45	6125.05	6165.2	6172	6262.75	1836582	11473891228	03-Aug-20	142978
##6199	        6376.85	6185	6358.95	6360.55	6165.2	1223516	7709552985	04-Aug-20	102411
##6388.9	6597.7	6380	6526.25	6517	6358.95	2278683	14865889022	05-Aug-20	168264
##6534.95	6585.85	6434.4	6555.75	6551.25	6526.25	1233253	8014764095	06-Aug-20	103982
##6498	        6749.5	6481.85	6679	6665	6555.75	1568000	10420400275	07-Aug-20	122724
##6690	        6728.7	6576	6608.9	6599	6679	1601753	10644045510	10-Aug-20	103576
##6665	        6713.5	6611	6649.2	6648.7	6608.9	880811	5863468566	11-Aug-20	75125
##6609.95	6778.05	6592.1	6730.3	6730.05	6649.2	1114994	7479427645	12-Aug-20	76689
##6729.95	6772	6655	6731.65	6732	6730.3	1087096	7306279355	13-Aug-20	82991
