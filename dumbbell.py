import numpy as np
import matplotlib.pyplot as plt
from rotation_quaternions import rotate

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

class Dumbbell:
    def __init__(self, l1: float, m1: float, l2: float, m2: float):

        # Пункт 1
        # Геометрические параметры
        self.l1 = l1
        self.l2 = l2

        # Массы
        self.m1 = m1
        self.m2 = m2

        # Главные моменты инерции относительно центра масс
        self.A = (m2 * l2**2) / 12.0 + (m1 * l1**2) / 6.0 + 0.5 * m1 * l2**2
        self.B = self.A
        self.C = (m1 * l1**2) / 3.0

        h = l1 / 2.0
        z1 = l2 / 2.0
        z2 = -l2 / 2.0

        # Верхняя пластина
        self._plate1 = np.array([
            [ h,  h, z1],
            [ h, -h, z1],
            [-h, -h, z1],
            [-h,  h, z1]
        ]).T

        # Нижняя пластина
        self._plate2 = np.array([
            [ h,  h, z2],
            [ h, -h, z2],
            [-h, -h, z2],
            [-h,  h, z2]
        ]).T

        # Ручка (ось Z)
        self._handle = np.array([
            [0.0, 0.0, z2],
            [0.0, 0.0, z1]
        ]).T

        self.r_c = np.array([0.0, 0.0, 0.0], dtype=float)

        # Кватернион ориентации (пункт 3б)
        self.Q = np.array([1.0, 0.0, 0.0, 0.0], dtype=float)

    # Получение точек в мировой системе координат
    def get_world_plate1(self):
        return rotate(self.Q, self._plate1) + self.r_c.reshape(3, 1)

    def get_world_plate2(self):
        return rotate(self.Q, self._plate2) + self.r_c.reshape(3, 1)

    def get_world_handle(self):
        return rotate(self.Q, self._handle) + self.r_c.reshape(3, 1)

# Пункт 2
# Функция отрисовки гантели
def draw_dumbbell(dumbbell: Dumbbell):
    ax.clear()

    plate1 = dumbbell.get_world_plate1()
    plate2 = dumbbell.get_world_plate2()
    handle = dumbbell.get_world_handle()

    # Рисуем верхнюю пластину
    for i in range(4):
        j = (i + 1) % 4
        ax.plot(
            [plate1[0, i], plate1[0, j]],
            [plate1[1, i], plate1[1, j]],
            [plate1[2, i], plate1[2, j]],
            c='gray',
            linewidth=2
        )

    # Рисуем нижнюю пластину
    for i in range(4):
        j = (i + 1) % 4
        ax.plot(
            [plate2[0, i], plate2[0, j]],
            [plate2[1, i], plate2[1, j]],
            [plate2[2, i], plate2[2, j]],
            c='gray',
            linewidth=2
        )

    # Ручка
    ax.plot(
        [handle[0, 0], handle[0, 1]],
        [handle[1, 0], handle[1, 1]],
        [handle[2, 0], handle[2, 1]],
        c='brown',
        linewidth=3
    )

    # Центр масс
    ax.scatter(
        [dumbbell.r_c[0]],
        [dumbbell.r_c[1]],
        [dumbbell.r_c[2]],
        c='red',
        s=30
    )

    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_zlim(-1, 1)
    ax.set_box_aspect([1, 1, 1])

    plt.draw()