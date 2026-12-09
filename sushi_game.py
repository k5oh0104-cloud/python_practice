import numpy as np
import matplotlib.pyplot as plt

"""
==============================
1. 초기 변수 설정
==============================
"""

r = 1
n_sushi = 4
n_gate = 3

speed = 0.2
gold_per_gate = 1

"""
==============================
2. 기본 함수 정의
==============================
"""

def calc_rate_income(n_sushi, n_gate, speed, gold_per_gate):
    """
    rate_income = 분당 회전수 * 초밥 개수 * 게이트 개수 * 게이트 통과당 골드
    """
    cycle_per_min = speed * 60
    return cycle_per_min * n_sushi * n_gate * gold_per_gate


def calc_increase_sushi(n_sushi, n_gate, speed, gold_per_gate):
    """
    초밥 1개 추가 시 변화율(%)
    """
    current_income = calc_rate_income(n_sushi, n_gate, speed, gold_per_gate)
    new_income = calc_rate_income(n_sushi + 1, n_gate, speed, gold_per_gate)
    increase_percent = (new_income - current_income) / current_income * 100
    return increase_percent


def calc_increase_gate(n_sushi, n_gate, speed, gold_per_gate):
    """
    게이트 1개 추가 시 변화율(%)
    """
    current_income = calc_rate_income(n_sushi, n_gate, speed, gold_per_gate)
    new_income = calc_rate_income(n_sushi, n_gate + 1, speed, gold_per_gate)
    increase_percent = (new_income - current_income) / current_income * 100
    return increase_percent


"""
==============================
3. 현재 수익 및 증가율 계산
==============================
"""

rate_income = calc_rate_income(n_sushi, n_gate, speed, gold_per_gate)

increase_sushi = calc_increase_sushi(n_sushi, n_gate, speed, gold_per_gate)
increase_gate = calc_increase_gate(n_sushi, n_gate, speed, gold_per_gate)

print("===== CURRENT STATUS =====")
print(f"현재 초밥 개수: {n_sushi}")
print(f"현재 게이트 개수: {n_gate}")
print(f"현재 rate_income: {rate_income:.2f} Gold/min")
print(f"초밥 1개 추가 시 증가율 increase_sushi: {increase_sushi:.2f}%")
print(f"게이트 1개 추가 시 증가율 increase_gate: {increase_gate:.2f}%")

"""
==============================
4. 그래프용 데이터 생성
==============================

그래프 1:
x = 초밥 개수(1~100)
y = rate_income
게이트 개수는 현재값 고정

그래프 2:
x = 게이트 개수(1~100)
y = rate_income
초밥 개수는 현재값 고정
"""

x_sushi = np.arange(1, 101)
y_sushi = calc_rate_income(x_sushi, n_gate, speed, gold_per_gate)

x_gate = np.arange(1, 101)
y_gate = calc_rate_income(n_sushi, x_gate, speed, gold_per_gate)

"""
==============================
5. 그래프 1 : 초밥 증가 시 rate_income
==============================
"""

plt.figure(figsize=(8, 5))
plt.plot(x_sushi, y_sushi)
plt.title("Rate Income vs Number of Sushi")
plt.xlabel("Number of Sushi")
plt.ylabel("Rate Income (Gold/min)")
plt.grid(True)
plt.show()

"""
==============================
6. 그래프 2 : 게이트 증가 시 rate_income
==============================
"""

plt.figure(figsize=(8, 5))
plt.plot(x_gate, y_gate)
plt.title("Rate Income vs Number of Gates")
plt.xlabel("Number of Gates")
plt.ylabel("Rate Income (Gold/min)")
plt.grid(True)
plt.show()