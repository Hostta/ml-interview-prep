# Материалы пользователя → карточки

Статус: **часть 1 из 2 получена** (18.11). Ждём вторую часть, обучение не начато.

## Часть 1

### 1. ВШЭ «Машинное обучение 1», Евгений Соколов — основной источник по ML-теории
- Видео: плейлист `PLEqoHzpnmTfChItexxg2ZfxCsm-8QPsdS` (14 лекций), https://www.youtube.com/playlist?list=PLEqoHzpnmTfChItexxg2ZfxCsm-8QPsdS
- Конспекты (LaTeX/PDF): https://github.com/esokolov/ml-course-hse → `2023-fall/lecture-notes/` (структура совпадает с плейлистом). Claude в новой сессии может сделать `git clone --depth 1 --filter=blob:none --no-checkout` и `git checkout HEAD -- 2023-fall/lecture-notes/` и читать `.tex`, чтобы сверить формулировки.

| Лекция (видео) | Конспект 2023 | Темы | Карточки |
|---|---|---|---|
| 1 | lecture01-intro | определения, постановки задач, примеры | T1.01, T1.02 |
| 2 | lecture02-linregr | линейные модели, применимость, ошибки регрессии | T2.01, T5.01–T5.03 |
| 3 | lecture03-linregr | переобучение, оценка качества (CV), обучение линрега, GD/SGD/SAG, модификации GD | T1.03, T1.05, T2.01, T2.02, T2.10 |
| 4 | lecture04-linregr | регуляризация, гиперпараметры, разреженные модели (L1), нелинейные признаки, масштабирование | T1.07, T1.09, T2.03, T6.08 |
| 5 | lecture05-linclass | линейная классификация, accuracy, матрица ошибок, ROC-AUC/PR | T2.05, T5.04–T5.07 |
| 6 | lecture06-linclass | логистическая регрессия, правдоподобие, logloss, SVM | T2.05, T2.06, T2.09 |
| 7 | lecture07-linclass | многоклассовая, multilabel, категориальные признаки (one-hot, hashing, счётчики), тексты | T2.08, T6.05, T6.06 |
| 8 | lecture08-trees | дерево, жадное построение, Gini/энтропия/MSE, останов, стрижка, пропуски, категории, деревья vs линейные | T3.01–T3.07 |
| 9 | lecture09-ensembles | бутстрап, bias–variance, бэггинг, RF, OOB | T1.04, T4.01–T4.04 |
| 10 | lecture10-ensembles | градиентный бустинг, регуляризация, функции потерь, бустинг над деревьями, шум, 2-й порядок | T4.05–T4.07, T4.11 |
| 11 | lecture11-ensembles | XGBoost, стекинг | T4.08, T4.09 |
| 12 | — | (по программе) кластеризация, обучение без учителя | T7.02, T7.03 |
| 13–14 | — | визуализация/представления, рекомендательные системы | вне плана, по желанию |

### 2. NumPy — Сергей Балакирев (selfedu), «NumPy уроки»
- Плейлист `PLA0M1Bcd0w8zmegfAUfFMiACPKfdW4ifD`: https://www.youtube.com/playlist?list=PLA0M1Bcd0w8zmegfAUfFMiACPKfdW4ifD

| Уроки | Темы | Карточки |
|---|---|---|
| #1–#3 | массивы, типы данных, array(), zeros/ones/eye/arange/linspace | P2.01 |
| #4–#6 | свойства, представления (view) и копии, reshape, оси, concatenate/stack/split | P2.01, P2.08 |
| #7 | индексация, срезы, итерирование | P2.02 |
| #8–#10 | математические операции, булевы операции, inf/nan, мат. функции | P2.03, P2.07 |
| #11 | матрицы и векторы, линейная алгебра | P2.05 |
| #12 | unique и множества | P2.07 |
| #13 | транслирование (broadcasting) | P2.03 |

### 3. Pandas — Александр Ершов, «Pandas — разбор всех основных возможностей на реальном датасете»
- Видео: https://www.youtube.com/watch?v=-sJxwvx0P20 · код: https://github.com/ershovio/youtube_tutorials/blob/master/pandas_tutorial.ipynb
- Таймкоды: создание DataFrame, экспорт, первичный анализ, Series, фильтрация, сортировка, concat/merge, describe/mean, groupby, корреляция, plot, изменение данных.
- Методы из ноутбука: read_csv, from_dict, to_csv, info/head/tail, isin, isna/notna, sort_values, concat, merge, apply, count/mean/median, describe, groupby+agg, value_counts, corr, plot, rename, str-методы.
- Карточки: P3.01–P3.07 (+ corr/plot — в T6.01 EDA).

### 4. Учебник ШАД по машинному обучению (Яндекс)
- https://contest.yandex.ru/tracks/ml/ (сюда редиректит education.yandex.ru/handbook/ml)
- Роль: **справочник для разборов** после ошибок — Claude берёт формулировки и «кирпичики» оттуда и из конспектов Соколова. Отдельных карточек не добавляет.

### 5. Блог Александра Дьяконова
- https://alexanderdyakonov.wordpress.com/ · курс ПЗАД: https://github.com/Dyakonov/PZAD (слайды), видео: плейлист `PLaRUeIuewv8CMFox0oEjlyePUhUmo-x0h`
- Полезные посты для разборов: AUC ROC (2017/07/28), дисбаланс классов (2021/05/27), proper scoring rules (2020/12/28), «Знакомьтесь, Джини» (2015/12/15), тонкости sklearn (2021/03/04), линейная регрессия++ (2019/10/31).
- ПЗАД по темам (слайды 2020): визуализация (лекции 5, 7, 8) → T6.01–T6.02; метрики (9–13) → T5.*; подготовка данных (14) → T6.03–T6.04; генерация признаков (15) → T6.05–T6.08; ансамбли (16), случайный лес (20), важность признаков (21), бустинг (22) → T4.*.

## Часть 2
_ожидается_
