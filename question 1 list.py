temp_anomalies =[0.85, 0.92, 0.88, 0.95, 1.02, 1.08, 0.98, 1.15, 1.21, 1.18]
y = 0
sum_ = 0
for x in range(len(temp_anomalies)):
    y = y +1
    sum_ = temp_anomalies[x]+ sum_
    

average = sum_ / float(y)
print(round(average,2))
