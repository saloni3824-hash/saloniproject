import pandas as pd
import matplotlib.pyplot as plt
math_marks=[88,92,80,89,100,80,60,100,80,34]
science_marks=[34,79,79,48,100,88,32,45,20,30]
marks_range=[10,20,30,40,50,60,70,80,90,100]
plt.scatter(marks_range,math_marks,label='math_marks',color='b')
plt.scatter(marks_range,science_marks,label='science_marks',color='g')
plt.title('scatter plot')
Text(0.5, 1.0, 'scatter plot')
plt.xlabel('Marks Range')
Text(0.5, 0, 'Marks Range')
plt.ylabel('Marks Scored')
Text(0, 0.5, 'Marks Scored')
plt.legend()
plt.show()



