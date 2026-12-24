import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


length = 1234
temperature = 321
material = "азот"
N = 4
points = [400, -400, 200, -200]
colors = ['red', 'blue', 'green', 'yellow']
n = 200
k = 1.38
m = 14
dt = 3 * k * temperature / m
fig, ax = plt.subplots(figsize = (12, 1))
ax.set_xlim(-length / 2, length / 2)
ax.set_yticks([])
points_ax = [0] * N
for i in range(N):
    points_ax[i], = ax.plot([], [], 'o', c = colors[i], ms = 5)
ds = []
for i in range(N):
    ds.append([0] * (n + 1))
    ds[i][0] = points[i]
dr = np.zeros(N)
for i in range(n):
    for j in range(N):
        dr[j] = np.random.normal(0, np.sqrt(dt))
        ds[j][i + 1] = ds[j][i] + dr[j]
        if ds[j][i + 1] < -length / 2 + 5:
            ds[j][i + 1] = -length + 10 - ds[j][i + 1]
        if ds[j][i + 1] > length / 2 - 5:
            ds[j][i + 1] = length - 10 - ds[j][i + 1]
    for j in range(N):
        for k in range(j + 1, N):
            if abs(ds[j][i + 1] - ds[k][i + 1]) < 10 or (ds[j][i + 1] - ds[k][i + 1]) * (ds[j][i] - ds[k][i]) < 0:
                if ds[j][i + 1] < -length / 2 + 5 or ds[j][i + 1] > length / 2 - 5:
                    ds[j][i + 1] = ds[j][i]
                    ds[k][i + 1] = ds[k][i] - dr[k]
                elif ds[k][i + 1] < -length / 2 + 5 or ds[k][i + 1] > length / 2 - 5:
                    ds[k][i + 1] = ds[k][i]
                    ds[j][i + 1] = ds[j][i] - dr[j]
                else:
                    ds[j][i + 1] = ds[j][i] - dr[j]
                    ds[k][i + 1] = ds[k][i] - dr[k]


def up(i):
    for j in range(N):
        points_ax[j].set_data([ds[j][i]], [0])
    return points_ax


ani = animation.FuncAnimation(fig, up, frames = n + 1, interval = 30, blit = True)
plt.show()