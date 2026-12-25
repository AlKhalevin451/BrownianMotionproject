import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


length = 1234
height = 1234
temperature = 321
material = "азот"
N = 4
points = [[243, 243], [-243, -243], [243, -243], [-243, 243]]
colors = ['red', 'blue', 'green', 'yellow']
n = 200
k = 1.38
m = 14
dt = 3 * k * temperature / m
fig, ax = plt.subplots(figsize = (15, 15))
ax.set_xlim(-length / 2, length / 2)
ax.set_ylim(-height / 2, height / 2)
points_ax = [0] * N
for i in range(N):
    points_ax[i], = ax.plot([], [], 'o', c = colors[i], ms = 5)
sx = []
sy = []
for i in range(N):
    sx.append([0] * (n + 1))
    sx[i][0] = points[i][0]
    sy.append([0] * (n + 1))
    sy[i][0] = points[i][1]
dr = np.zeros(N)
phi = np.zeros(N)
for i in range(n):
    for j in range(N):
        dr[j] = np.random.normal(0, np.sqrt(dt))
        phi[j] = np.random.uniform(0, 2 * np.pi)
        if dr[j] < 0:
            phi[j] += np.pi
        if phi[j] > 2 * np.pi:
            phi[j] -= 2 * np.pi
        sx[j][i + 1] = sx[j][i] + dr[j] * np.cos(phi[j])
        sy[j][i + 1] = sy[j][i] + dr[j] * np.sin(phi[j])
        fl = 0
        if sx[j][i + 1] < -length / 2 + 5 or sx[j][i + 1] > length / 2 - 5:
            fl += 1
            sx[j][i + 1] = sx[j][i]
            sy[j][i + 1] += dr[j] * np.sin(phi[j])
        if sy[j][i + 1] < -height / 2 + 5 or sy[j][i + 1] > height / 2 - 5:
            fl += 1
            sy[j][i + 1] = sy[j][i]
            sx[j][i + 1] += dr[j] * np.cos(phi[j])
        if sx[j][i + 1] < -length / 2 + 5 or sx[j][i + 1] > length / 2 - 5:
            fl += 1
            sx[j][i + 1] = sx[j][i]
            sy[j][i + 1] += dr[j] * np.sin(phi[j])
        if fl == 2:
            x = min(dr[j] * np.cos(phi[j]), abs(sx[j][i] - length / 2 + 5), abs(sx[j][i] + length / 2 - 5))
            y = min(dr[j] * np.sin(phi[j]), abs(sy[i] - height / 2 + 5), abs(sy[i] + height / 2 - 5))
            dist = np.sqrt(x ** 2 + y ** 2)
            sx[j][i + 1] = sx[j][i] + dist * np.cos(-phi[j] + np.pi * 2)
            sy[j][i + 1] = sy[j][i] + dist * np.sin(-phi[j] + np.pi * 2)
    for j in range(N):
        for k in range(j + 1, N):
            fl1 = 0
            fl2 = 0
            distance = np.sqrt((sx[j][i + 1] - sx[k][i + 1]) ** 2 + (sy[j][i + 1] - sy[k][i + 1]) ** 2)
            if distance < 10:
                if abs(phi[j] - phi[k]) == np.pi:
                    sx[j][i + 1] = sx[j][i]
                    sy[j][i + 1] = sy[j][i]
                    sx[k][i + 1] = sx[k][i]
                    sy[k][i + 1] = sy[k][i]
                else:
                    if abs(phi[j] - phi[k]) < np.pi:
                        delta = np.sqrt(2) * distance * np.sqrt(1 - np.cos(abs(np.pi - 2 * (phi[k] - phi[j]))))
                    else:
                        delta = np.sqrt(2) * distance * np.sqrt(1 - np.cos(abs(np.pi - phi[k] - phi[j])))
                    sx[j][i + 1] = sx[j][i] + delta * np.cos(abs(phi[j] - phi[k]))
                    sy[j][i + 1] = sy[j][i] + delta * np.sin(abs(phi[j] - phi[k]))
                    sx[k][i + 1] = sx[k][i] + delta * np.cos(abs(phi[j] - phi[k]))
                    sy[k][i + 1] = sy[k][i] + delta * np.sin(abs(phi[j] - phi[k]))
                    if sx[j][i + 1] < -length / 2 + 5 or sx[j][i + 1] > length / 2 - 5:
                        fl1 += 1
                        sx[j][i + 1] = sx[j][i]
                        sy[j][i + 1] += dr[j] * np.sin(phi[j])
                    if sy[j][i + 1] < -height / 2 + 5 or sy[j][i + 1] > height / 2 - 5:
                        fl1 += 1
                        sy[j][i + 1] = sy[j][i]
                        sx[j][i + 1] += dr[j] * np.cos(phi[j])
                    if sx[j][i + 1] < -length / 2 + 5 or sx[j][i + 1] > length / 2 - 5:
                        fl1 += 1
                        sx[j][i + 1] = sx[j][i]
                        sy[j][i + 1] += dr[j] * np.sin(phi[j])
                    if fl1 == 2:
                        x1 = min(dr[j] * np.cos(phi[j]), abs(sx[j][i] - length / 2 + 5), abs(sx[j][i] + length / 2 - 5))
                        y1 = min(dr[j] * np.sin(phi[j]), abs(sy[j][i] - height / 2 + 5), abs(sy[j][i] + height / 2 - 5))
                        dist1 = np.sqrt(x1 ** 2 + y1 ** 2)
                        sx[j][i + 1] = sx[j][i] + dist1 * np.cos(-phi[j] + np.pi * 2)
                        sy[j][i + 1] = sy[j][i] + dist1 * np.sin(-phi[j] + np.pi * 2)
                    if sx[k][i + 1] < -length / 2 + 5 or sx[k][i + 1] > length / 2 - 5:
                        fl2 += 1
                        sx[k][i + 1] = sx[k][i]
                        sy[k][i + 1] += dr[k] * np.sin(phi[k])
                    if sy[k][i + 1] < -height / 2 + 5 or sy[k][i + 1] > height / 2 - 5:
                        fl2 += 1
                        sy[k][i + 1] = sy[k][i]
                        sx[k][i + 1] += dr[k] * np.cos(phi[k])
                    if sx[k][i + 1] < -length / 2 + 5 or sx[k][i + 1] > length / 2 - 5:
                        fl2 += 1
                        sx[k][i + 1] = sx[k][i]
                        sy[k][i + 1] += dr[k] * np.sin(phi[k])
                    if fl2 == 2:
                        x2 = min(dr[k] * np.cos(phi[k]), abs(sx[k][i] - length / 2 + 5), abs(sx[k][i] + length / 2 - 5))
                        y2 = min(dr[k] * np.sin(phi[k]), abs(sy[k][i] - height / 2 + 5), abs(sy[k][i] + height / 2 - 5))
                        dist2 = np.sqrt(x2 ** 2 + y2 ** 2)
                        sx[k][i + 1] = sx[k][i] + dist2 * np.cos(-phi[k] + np.pi * 2)
                        sy[k][i + 1] = sy[k][i] + dist2 * np.sin(-phi[k] + np.pi * 2)


def up(i):
    for j in range(N):
        points_ax[j].set_data([sx[j][i]], [sy[j][i]])
    return points_ax


ani = animation.FuncAnimation(fig, up, frames = n + 1, interval = 30, blit = True)
plt.show()