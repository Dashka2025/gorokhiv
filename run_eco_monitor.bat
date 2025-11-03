@echo off
chcp 65001 >nul
echo -------------------------------------------
echo 🚀 Запуск проєкту ЕКО-МОНІТОР (Radchuk Dariya)
echo -------------------------------------------

cd /d "C:\Users\Bogdan\Desktop"

REM Встановлюємо змінну середовища, щоб Streamlit не питав email
setx STREAMLIT_SUPPRESS_CONFIG_WIZARD true >nul

REM Запуск програми через Python (зміни на "py" якщо треба)
python -m streamlit run Eco.py

echo -------------------------------------------
echo ✅ Роботу завершено. Натисни будь-яку клавішу для виходу.
pause >nul
