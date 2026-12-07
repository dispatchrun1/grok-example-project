#!/usr/bin/env python3
"""
Визуальная демонстрация бота.
Открывает Paint и рисует прямоугольник + пишет текст.
Всё хорошо видно на экране.
"""

import time
import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

def open_paint():
    print("Открываю Paint...")
    pyautogui.hotkey("win", "r")
    time.sleep(0.7)
    pyautogui.write("mspaint")
    pyautogui.press("enter")
    time.sleep(2.8)  # ждём пока откроется

def draw_rectangle():
    print("Рисую прямоугольник...")
    # Координаты (можешь поменять под свой экран)
    x1, y1 = 250, 200
    x2, y2 = 600, 450

    # Зажимаем левую кнопку и рисуем
    pyautogui.moveTo(x1, y1, duration=0.5)
    pyautogui.mouseDown()
    pyautogui.moveTo(x2, y1, duration=0.6)
    pyautogui.moveTo(x2, y2, duration=0.6)
    pyautogui.moveTo(x1, y2, duration=0.6)
    pyautogui.moveTo(x1, y1, duration=0.6)
    pyautogui.mouseUp()

def write_text():
    print("Пишу текст...")
    # Выбираем инструмент "Текст" (примерные координаты панели)
    # Если не попадёт — просто кликни в нужное место и напиши вручную для теста
    pyautogui.click(400, 320)
    time.sleep(0.3)
    pyautogui.write("BOT WORKS!", interval=0.08)

def main():
    print("=== ВИЗУАЛЬНАЯ ДЕМО БОТА ===")
    print("Сейчас откроется Paint и бот нарисует прямоугольник.")
    print("Не трогай мышь. Для остановки — верхний левый угол.")
    print()
    input("Нажми Enter, когда будешь готов...")

    open_paint()
    draw_rectangle()
    write_text()

    print("\nГотово! Посмотри на экран — бот нарисовал прямоугольник.")

if __name__ == "__main__":
    main()
