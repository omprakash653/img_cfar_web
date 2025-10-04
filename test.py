data = [10, 20, 30, 40, 50,60,70,80]
moving_averages = []
for i in range(len(data) - 2):
    avg = sum(data[i:i+3]) / 3
    moving_averages.append(avg)
print(moving_averages)