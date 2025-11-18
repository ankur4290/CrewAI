import numpy as np

for i in range(10):
    likes = np.random.randint(10, 100)
    shares = np.random.randint(1, 20)
    comments = np.random.randint(0, 10)
    impressions = np.random.randint(100, 1000)
    rate = round((likes + shares + comments) / impressions * 100, 2)
    print(f'{i}: likes={likes}, shares={shares}, comments={comments}, impressions={impressions}, rate={rate}')
