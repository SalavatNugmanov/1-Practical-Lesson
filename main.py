import numpy as np
import matplotlib.pyplot as plt
import keyboard

# Импорт класса гантели и функции отрисовки (пункты 1–2 задания)
from dumbbell import Dumbbell, draw_dumbbell

# Кватернионы (пункт 3б — уравнения Пуассона)
from rotation_quaternions import multiply, norm, rotate_r

# Шаг интегрирования (используется в RK2 — пункт 4)
delta_t = 0.01

# Пункт 1
# Создаём гантель с параметрами:
# l1 — сторона квадратных пластин
# m1 — масса каждой пластины
# l2 — длина ручки
# m2 — масса ручки
dumbbell = Dumbbell(0.5, 1.0, 1.0, 0.6)

# Центр масс фиксирован (вращение вокруг него — пункт 3)
dumbbell.r_c = np.array([0.0, 0.0, 0.0], dtype=float)

# Пункт 5
# Начальные условия для регулярной прецессии:
# p и q небольшие, r большое (вращение вокруг оси Z)
omega_body = np.array([0.8, 0.0, 12.0], dtype=float)

# Отрисовка начального положения (пункт 2)
draw_dumbbell(dumbbell)

# Ожидание нажатия пробела
while True:
    plt.waitforbuttonpress()
    if keyboard.is_pressed('space'):
        break

# Пункт 3а
# Правая часть уравнений Эйлера (в связанной системе координат)
def euler_rhs(omega, A, B, C):
    p, q, r = omega

    # Уравнения Эйлера:
    # dp/dt = -((C - B) * q * r) / A
    # dq/dt = -((A - C) * p * r) / B
    # dr/dt = -((B - A) * p * q) / C
    dp = -((C - B) * q * r) / A
    dq = -((A - C) * p * r) / B
    dr = -((B - A) * p * q) / C

    return np.array([dp, dq, dr], dtype=float)

# Основной цикл моделирования
for i in range(100000):

    # Пункт 4
    # Метод Рунге–Кутты 2-го порядка (RK2)
    k1 = euler_rhs(omega_body, dumbbell.A, dumbbell.B, dumbbell.C)
    omega_mid = omega_body + 0.5 * delta_t * k1
    k2 = euler_rhs(omega_mid, dumbbell.A, dumbbell.B, dumbbell.C)
    omega_body = omega_body + delta_t * k2

    # Пункт 3б
    # Перевод угловой скорости из связанной СК в мировую
    w_world = rotate_r(dumbbell.Q, omega_body)

    # Уравнение Пуассона для кватерниона:
    # Q_dot = 1/2 * (0, ω) * Q
    Q_dot = 0.5 * multiply(
        np.array([0.0, w_world[0], w_world[1], w_world[2]]),
        dumbbell.Q
    )

    # Обновление ориентации
    dumbbell.Q = dumbbell.Q + Q_dot * delta_t

    # Нормализация кватерниона (обязательно)
    dumbbell.Q = dumbbell.Q / np.sqrt(norm(dumbbell.Q))

    # Пункт 2
    # Отрисовка гантели в 3D
    draw_dumbbell(dumbbell)
    plt.pause(delta_t)