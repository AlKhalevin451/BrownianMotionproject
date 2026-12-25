import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


print("Добро пожаловать в модель броуновского движения! Выберите, какое пространство вы хотите - одномерное (если его, то напишите 1) или двумерное (если его, то напишите 2):")
reload = 0
while reload == 0:
    dimension = input()
    if dimension not in "12" or dimension == "12":
        print("Напишите номер пространства, которое вы хотите - 1 (одномерное) или 2 (двумерное):")
    elif dimension == "1":
        reload = 1
        valueerror = 0
        try:
            length = int(input("Введите длину колбы (от 1000 до 3000): "))
            temperature = int(input("Введите комнатную температуру (в кельвинах до 500): "))
            material = input("Выберите вещество (азот, водород или кислород): ")
        except ValueError:
            print("Что ж, видимо, вы не хотите посмотреть движение частицы.")
            valueerror = 1
        if valueerror == 0:
            materials = ["азот", "водород", "кислород"]
            if (type(temperature) != int or type(length) != int or length < 1000 or length > 3000 or temperature < 0 or temperature > 500
            or material not in materials or type(material) != str):
                print("Что ж, видимо, вы не хотите посмотреть движение частицы.")
            else:
                N = int(input("Введите количество молекул (не больше 10): "))
                print("Теперь для каждой из молекул введите её координаты, попадающие в диапозон и с точностью до знака: ")
                points = []
                for i in range(N):
                    point = int(input())
                    points.append(point)
                fl = 0
                for j in range(N):
                    for k in range(j + 1, N):
                        if abs(points[j] - points[k]) < 10:
                            fl = 1
                            break
                if fl == 1 or N < 0 or N > 10:
                    print("Что ж, видимо, вы не хотите посмотреть движение частицы.")
                else:
                    colors = ['red', 'blue', 'green', 'yellow', 'black', 'orange', 'purple', 'brown', 'gray', 'pink']
                    n = 200
                    k = 1.38
                    if material == "азот":
                        m = 14
                    elif material == "водород":
                        m = 2
                    else:
                        m = 32
                    dt = 3 * k * temperature / m
                    fig, (ax, ax_gr) = plt.subplots(1, 2, figsize=(8, 4))
                    ax.set_xlim(-length / 2, length / 2)
                    ax.set_yticks([])
                    ma0 = [0]  # массив значений для первой точки
                    t0 = [0]
                    add = 1
                    points_ax = [0] * N
                    for i in range(N):
                        points_ax[i], = ax.plot([], [], 'o', c=colors[i], ms=5)
                    ds = []
                    for i in range(N):
                        ds.append([0] * (n + 1))
                        ds[i][0] = points[i]
                    dr = np.zeros(N)
                    for i in range(n):
                        t0.append(add)
                        add += 1
                        for j in range(N):
                            dr[j] = np.random.normal(0, np.sqrt(dt))
                            ds[j][i + 1] = ds[j][i] + dr[j]
                            if ds[j][i + 1] < -length / 2 + 5:
                                ds[j][i + 1] = -length + 10 - ds[j][i + 1]
                            if ds[j][i + 1] > length / 2 - 5:
                                ds[j][i + 1] = length - 10 - ds[j][i + 1]
                        for j in range(N):
                            for k in range(j + 1, N):
                                if abs(ds[j][i + 1] - ds[k][i + 1]) < 10 or (ds[j][i + 1] - ds[k][i + 1]) * (
                                    ds[j][i] - ds[k][i]) < 0:
                                    if ds[j][i + 1] < -length / 2 + 5 or ds[j][i + 1] > length / 2 - 5:
                                        ds[j][i + 1] = ds[j][i]
                                        ds[k][i + 1] = ds[k][i] - dr[k]
                                    elif ds[k][i + 1] < -length / 2 + 5 or ds[k][i + 1] > length / 2 - 5:
                                        ds[k][i + 1] = ds[k][i]
                                        ds[j][i + 1] = ds[j][i] - dr[j]
                                    else:
                                        ds[j][i + 1] = ds[j][i] - dr[j]
                                        ds[k][i + 1] = ds[k][i] - dr[k]
                        ma0.append(abs(ds[0][i + 1] - ds[0][0]))


                    def up1D(i):
                        for j in range(N):
                            points_ax[j].set_data([ds[j][i]], [0])
                        return points_ax


                    def median_filter(signal, window_size):
                        padding = (window_size - 1) // 2
                        filtered_signal = np.zeros(len(signal))
                        for i in range(len(signal)):
                            window = signal[max(0, i - padding): min(len(signal), i + padding + 1)]
                            window = sorted(window)
                            median = window[len(window) // 2]
                            filtered_signal[i] = median
                        return filtered_signal


                    def arithmetic_mean(data, window_size):
                        smoothed_data = np.zeros(len(data))
                        for i in range(len(data)):
                            window_start = max(0, i - window_size // 2)
                            window_end = min(len(data), i + window_size // 2 + 1)
                            window_data = data[window_start:window_end]
                            smoothed_data[i] = np.mean(window_data)
                        return smoothed_data


                    ma0_fil = median_filter(ma0, 5)
                    ma0_fil1 = arithmetic_mean(ma0_fil, 5)
                    ani = animation.FuncAnimation(fig, up1D, frames=n + 1, interval=30, blit=True)
                    ax_gr.plot(t0, ma0_fil1, color="red")
                    ax_gr.set_xlabel("Количество итераций")
                    ax_gr.set_ylabel("Пермещение относительно начальной точки, м")
                    fig.savefig('1D-chart for 4 points.png')
                    plt.show()


    else:
        reload = 1
        valueerror = 0
        try:
            length = int(input("Введите длину колбы (от 1000 до 3000): "))
            height = int(input("Введите высоту колбы (от 1000 до 3000): "))
            temperature = int(input("Введите комнатную температуру (в кельвинах до 500): "))
            material = input("Выберите вещество (азот, водород или кислород): ")
        except ValueError:
            print("Что ж, видимо, вы не хотите посмотреть движение частицы.")
            valueerror = 1
        if valueerror == 0:
            materials = ["азот", "водород", "кислород"]
            if (type(temperature) != int or type(length) != int or type(height) != int or height > 3000 or height < 1000
            or length < 1000 or length > 3000 or temperature < 0 or temperature > 500 or material not in materials
            or type(material) != str):
                print("Что ж, видимо, вы не хотите посмотреть движение частицы.")
            else:
                N = int(input("Введите количество молекул (не больше 10): "))
                print("Теперь для каждой из молекул введите её координаты, попадающие в диапозон и с точностью до знака: ")
                points = []
                for i in range(N):
                    point_x, point_y = int(input()), int(input())
                    points.append([point_x, point_y])
                check = 0
                for j in range(N):
                    for k in range(j + 1, N):
                        if ((points[j][1] - points[k][1]) ** 2 + (points[j][0] - points[k][0]) ** 2) < 100:
                            check = 1
                            break
                if check == 1 or N < 0 or N > 10:
                    print("Что ж, видимо, вы не хотите посмотреть движение частицы.")
                else:
                    colors = ['red', 'blue', 'green', 'yellow', 'black', 'orange', 'purple', 'brown', 'gray', 'pink']
                    n = 200
                    k = 1.38
                    if material == "азот":
                        m = 14
                    elif material == "водород":
                        m = 2
                    else:
                        m = 32
                    dt = 3 * k * temperature / m
                    fig, (ax, ax_gr) = plt.subplots(1, 2, figsize = (8, 4))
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
                    ma0 = [0] # массив значений для первой точки
                    t0 = [0]
                    add = 1
                    for i in range(n):
                        t0.append(add)
                        add += 1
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
                            if j == 0:
                                ma0.append(ma0[len(ma0) - 1] + int(np.sqrt((sx[j][i + 1] - sx[j][i]) ** 2 + (sy[j][i + 1] - sy[j][i]) ** 2)))
                                t0.append(add)
                                add += 1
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
                        ma0.append(np.sqrt((sx[0][i] - sx[0][0]) ** 2 + (sy[0][i] - sy[0][0]) ** 2))


                    def up2D(i):
                        for j in range(N):
                            points_ax[j].set_data([sx[j][i]], [sy[j][i]])
                        return points_ax


                    def median_filter(signal, window_size):
                        padding = (window_size - 1) // 2
                        filtered_signal = np.zeros(len(signal))
                        for i in range(len(signal)):
                            window = signal[max(0, i - padding): min(len(signal), i + padding + 1)]
                            window = sorted(window)
                            median = window[len(window) // 2]
                            filtered_signal[i] = median
                        return filtered_signal


                    def arithmetic_mean(data, window_size):
                        smoothed_data = np.zeros(len(data))
                        for i in range(len(data)):
                            window_start = max(0, i - window_size // 2)
                            window_end = min(len(data), i + window_size // 2 + 1)
                            window_data = data[window_start:window_end]
                            smoothed_data[i] = np.mean(window_data)
                        return smoothed_data


                    ma0_fil = median_filter(ma0, 5)
                    ma0_fil1 = arithmetic_mean(ma0_fil, 5)
                    ani = animation.FuncAnimation(fig, up2D, frames = n + 1, interval = 30, blit = True)
                    ax_gr.plot(t0, ma0_fil1, color = "red")
                    ax_gr.set_xlabel("Количество итераций")
                    ax_gr.set_ylabel("Пермещение относительно начальной точки, м")
                    fig.savefig('2D-chart for 4 points.png')
                    plt.show()