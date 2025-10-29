#import numpy as np
import matplotlib.pyplot as plt


weeks = ['Week 1', 'Week 2', 'Week 3', 'Week 4']
active_users = [10, 15, 18, 20]
ai_response = [8, 12, 11, 10]
satisfaction = [7, 6.5, 6, 5.8]

plt.plot(weeks, active_users, label='Active Users (+28%)', color='blue')
plt.plot(weeks, ai_response, label='AI Response Time (+35%)', color='purple')
plt.plot(weeks, satisfaction, label='User Satisfaction (-15%)', color='red')
plt.legend()
plt.title('Monthly Trends - EmergencyyCall')
plt.savefig('monthly_trends.jpg')
plt.show()