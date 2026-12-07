#!/usr/bin/env python3
"""
Автономный бот для автоматизации на компьютере
Может кликать, вводить текст, заполнять формы, открывать программы.
Обучение: добавляй новые задачи в файл tasks.json
"""

import json
import time
import sys
import pyautogui
import pyperclip

# Безопасность: если мышь уёдет в угол экрана — бот остановится
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3  # пауза между действиями

def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Файл tasks.json не найден!")
        return {}

def execute_step(step):
    action = step.get("action")
    
    if action == "click":
        x = step.get("x")
        y = step.get("y")
        print(f"  → Клик по ({x}, {y})")
        pyautogui.click(x, y)
    
    elif action == "double_click":
        x = step.get("x")
        y = step.get("y")
        print(f"  → Двойной клик по ({x}, {y})")
        pyautogui.doubleClick(x, y)
    
    elif action == "type":
        text = step.get("text", "")
        print(f"  → Ввод текста: {text[:50]}...")
        # Используем буфер обмена для кириллицы
        pyperclip.copy(text)
        pyautogui.hotkey("ctrl", "v")
    
    elif action == "press":
        key = step.get("key")
        print(f"  → Нажатие клавиши: {key}")
        pyautogui.press(key)
    
    elif action == "hotkey":
        keys = step.get("keys", [])
        print(f"  → Горячие клавиши: {'+'.join(keys)}")
        pyautogui.hotkey(*keys)
    
    elif action == "wait":
        seconds = step.get("seconds", 1)
        print(f"  → Ожидание {seconds} сек.")
        time.sleep(seconds)
    
    elif action == "move":
        x = step.get("x")
        y = step.get("y")
        print(f"  → Перемещение мыши в ({x}, {y})")
        pyautogui.moveTo(x, y)
    
    else:
        print(f"  ⚠ Неизвестное действие: {action}")

def run_task(task_name, tasks):
    if task_name not in tasks:
        print(f"Задача '{task_name}' не найдена.")
        print("Доступные задачи:", list(tasks.keys()))
        return
    
    task = tasks[task_name]
    print(f"\nЗапуск задачи: {task_name}")
    print(f"Описание: {task.get('description', '—')}")
    print("-" * 40)
    
    for i, step in enumerate(task.get("steps", []), 1):
        print(f"Шаг {i}:")
        try:
            execute_step(step)
        except Exception as e:
            print(f"Ошибка на шаге {i}: {e}")
            break
    
    print("-" * 40)
    print("Задача завершена.")

def main():
    tasks = load_tasks()
    
    if len(sys.argv) > 1:
        task_name = sys.argv[1]
        run_task(task_name, tasks)
    else:
        print("Бот автоматизации")
        print("=" * 40)
        print("Доступные задачи:")
        for name, task in tasks.items():
            print(f"  • {name} — {task.get('description', '')}")
        print("\nЗапуск: python bot.py <имя_задачи>")
        print("Пример: python bot.py open_notepad")
        print("\nДля остановки в любой момент — перемести мышь в верхний левый угол экрана.")

if __name__ == "__main__":
    main()
