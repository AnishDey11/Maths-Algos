# disease

import numpy as np
import matplotlib.pyplot as plt
P_D=0.02
P_H=1-P_D
P_Pos_D=0.95
P_Pos_H=0.10
P_Pos=P_Pos_D*P_D+P_Pos_H*P_H
theory=(P_Pos_D*P_D)/P_Pos
N=10000
np.random.seed(42)
disease=np.random.random(N)<P_D
positive=np.zeros(N,dtype=bool)
positive[disease]=np.random.random(np.sum(disease))<P_Pos_D
positive[~disease]=np.random.random(np.sum(~disease))<P_Pos_H
total_positive=np.sum(positive)
true_positive=np.sum(disease & positive)
simulation=true_positive/total_positive if total_positive>0 else 0
absolute_error=abs(theory-simulation)
percentage_error=(absolute_error/theory)*100
print("Theoretical Probability:",theory)
print("Simulated Probability:",simulation)
print("Absolute Error:",absolute_error)
print("Percentage Error:",percentage_error,"%")
print("\nTotal People Tested:",N)
print("Positive Test Results:",total_positive)
print("True Positive Results:",true_positive)
labels=["Theoretical","Simulation"]
values=[theory*100,simulation*100]
plt.bar(labels,values)
plt.ylabel("Probability (%)")
plt.title("Theoretical vs Simulated Probability")
plt.grid(axis='y')
plt.show()
