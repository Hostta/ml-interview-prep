# Материалы курса (attention.self) → карточки

Статус (18.11): получены страницы курса «База Data-профессий», «База МЛ», «Продвинутый МЛ» + отдельные видео. Закрытые страницы курса (wiki.self-attention.space) Claude **не открывает** — только присланное пользователем.

## Принципы
- **Цепочка** = материалы, которые курс задаёт и пользователь проходил, в порядке курса. Целые плейлисты в цепочку не добавляются.
- Где курс предлагает «выбрать лектора», в цепочке — те, что пользователь реально смотрел (подтверждено присланными видео и архивом старых чатов); остальные — **альтернативы, по желанию**.
- Справочники — для разборов после ошибок, не для обязательного просмотра.
- На выходных тестированиях курса проверяют: **Python + SQL как на собесе + немного статистики** (База Data-профессий); **метрики классификации/регрессии и линейные модели** (База МЛ) — это приоритет №1 для подготовки.

---

# Ступень 1. База Data-профессий

| Блок | Материал | Как проходили по курсу | Карточки |
|---|---|---|---|
| Python | [Хендбук Яндекса по Python](https://education.yandex.ru/handbook/python) | по 5 задач в теме, кроме 2.6, 3.7, 4.5, 5.5; главы 6–7 не делаем | P1.* |
| Python (с нуля, альтернатива) | [Stepik 63085](https://stepik.org/course/63085) | по главам (см. курс) | P1.* |
| SQL | [Симулятор SQL karpov.courses](https://karpov.courses/simulator-sql) | до 10 блока включительно, без продуктовых и задач со звёздочкой | P4.* |
| Статистика | [Яндекс Практикум «Основы статистики»](https://practicum.yandex.ru/profile/statistics-basic/?from=new_landing_statistics-basic) | первые 2 блока (до «основ статистики» включительно) | T7.04–T7.06 |
| Статистика (если не идёт) | [Хендбук Яндекса по математике](https://education.yandex.ru/handbook/math) — раздел статистики | точечно | T7.04–T7.06 |
| Git | теория в вики курса (закрыта) + практика `gitlab.com/jhonnyquinth/first-git-project` | первый проект в GitLab | P5.* |

Альтернативы: Python — codecombat, [видео](https://www.youtube.com/watch?v=wDmPgXhlDIg), snakify, informatics.msk.ru; SQL — [DataLemur](https://datalemur.com/questions?category=SQL), w3schools MySQL, sql-tutorial.ru.

---

# Ступень 2. База МЛ

### Математика
- [karpov.courses «Математика для DS»](https://karpov.courses/mathsds) — матан и линал (вывод производных можно пропустить); альтернатива: [Хабр 942114](https://habr.com/ru/articles/942114/); если не идёт — хендбук по математике.
- В подготовке к собесу математика нужна только как «кирпичики» (градиент, производная, матрицы, вероятность) — отдельных карточек нет.

### Python для анализа данных
| Библиотека | Материал | Карточки |
|---|---|---|
| NumPy | [selfedu, «NumPy уроки» — гайд курса (плейлист)]({Y}eDuuKvIWzew) · задачи: [Kaggle «NumPy 50 exercises»](https://www.kaggle.com/code/themlphdstudent/learn-numpy-numpy-50-exercises-and-solution) | P2.* |
| Pandas | [Stepik 275620](https://stepik.org/course/275620/promo#toc) · видео: [Ершов, Pandas на реальном датасете]({Y}-sJxwvx0P20) ([ноутбук](https://github.com/ershovio/youtube_tutorials/blob/master/pandas_tutorial.ipynb)) | P3.* |
| Matplotlib/seaborn | [примеры графиков, Хабр 468295](https://habr.com/ru/articles/468295/) — графики курс генерирует нейронкой | — |

Kaggle «NumPy 50 exercises» — хороший источник задач для практики P2.

### Цепочка теории
**Введение**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 1 | [DLS. Лекция 1. Введение в машинное обучение](https://www.youtube.com/watch?v=LcvKd42DGQU) | обзор ML | T1.01, T1.02 |
| 2 | [Соколов ML1. Лекция 1 — введение](https://www.youtube.com/watch?v=QVs8QjuAN74) | определения, постановки задач | T1.01, T1.02, T1.08 |

Альтернатива: [girafe-ai ML-basic L01 (с 13-й минуты)](https://www.youtube.com/watch?v=MOSNeCYa_bs).

**Линейные модели**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 3 | [DLS. Лекция 2.1: Линейная регрессия](https://www.youtube.com/watch?v=khdaLtu9i-s) | линейная регрессия, MSE | T2.01, T5.01 |
| 4 | [DLS. Лекция 2.2: LogLoss](https://www.youtube.com/watch?v=HV4Bm8UJwIs) | logloss | T2.06 |
| 5 | [DLS. Лекция. Логистическая регрессия](https://www.youtube.com/watch?v=twdZBko9vH4) | сигмоида, вероятности | T2.05, T2.07 |
| 6 | [DLS. Лекция. Градиентный спуск в линейных алгоритмах](https://www.youtube.com/watch?v=N5_VAN1nhm8) | GD, SGD, learning rate | T2.02 |
| 7 | [Соколов ML1. Лекция 2 — линейная регрессия](https://www.youtube.com/watch?v=MA66hFXaq7o) | линейные модели, ошибки регрессии | T2.01, T5.01–T5.03 |
| 8 | [Соколов ML1. Лекция 3 — линрег и градиентное обучение](https://www.youtube.com/watch?v=Wwg6dU1pX4A) | переобучение, оценка качества, GD, SGD | T1.03, T1.05, T2.01, T2.02 |
| 9 | [Соколов ML1. Лекция 4 — градиентное обучение, линейная классификация](https://www.youtube.com/watch?v=zvJyURwYCVo) | модификации GD, линейный классификатор | T2.02, T2.10, T2.05 |
| 10 | [Соколов ML1. Лекция 6 — логистическая регрессия](https://www.youtube.com/watch?v=sEqGtjnJE2o) | правдоподобие, logloss | T2.05–T2.07 |
| 11 | [Соколов ML1. Дополнение к лекции 6 (логистическая регрессия)](https://www.youtube.com/watch?v=lP1l8YPjSQY) | дополнение к логрегу | T2.06, T5.10 |

Альтернатива: girafe-ai [L02](https://www.youtube.com/watch?v=rZskrvafwXU), [L03 Linear classification & Logistic Regression](https://www.youtube.com/watch?v=PrqSyM84PBo).

**Регуляризация и нормализация**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 12 | [DLS. Регуляризация в линейной регрессии](https://www.youtube.com/watch?v=L_o8v5A23XA) | L1/Lasso, L2/Ridge | T1.09, T2.04 |
| 13 | [DLS. Лекция 2.6: Нормализация](https://www.youtube.com/watch?v=tOiwAyilk3I) | масштабирование | T2.03 |
| 14 | [Почему L1 регуляризация отбирает признаки? (Бухтияров)](https://www.youtube.com/watch?v=vACmNV1xPDA) | L1 «на пальцах» | T1.09 |

**Метрики**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 15 | [DLS. Метрики машинного обучения](https://www.youtube.com/watch?v=TaTGunOAIK4) | метрики классификации и регрессии | T5.01–T5.08 |
| 16 | [Соколов ML1. Лекция 5 — метрики классификации](https://www.youtube.com/watch?v=Q824WEEnDVA) | матрица ошибок, precision/recall, ROC-AUC, PR | T5.04–T5.08 |
| 17 | [Статья ODS на Хабре: метрики в задачах классификации](https://habr.com/ru/companies/ods/articles/328372/) | «любимая статья» автора курса | T5.04–T5.08 |

**Sklearn**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 18 | [DLS. Семинар. Введение в библиотеку Sklearn](https://www.youtube.com/watch?v=JqQmdebVtEU) | kNN руками и в sklearn, метрики, CV, GridSearchCV | T7.01, T1.03, T1.05, T1.07 |

ДЗ курса: `gitlab.com/jhonnyquinth/linear_model_task` (приватный) — линейная/логистическая регрессия.

---

# Ступень 3. Продвинутый МЛ

**Добиваем основы: деревья, бустинги, ансамбли** (курс: «выбираем любимого лектора»; пользователь — Соколов)

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 19 | [Соколов ML1. Лекция 8 — решающие деревья](https://www.youtube.com/watch?v=ynG6snP_msM) | построение, критерии, стрижка, пропуски, категории | T3.01–T3.07 |
| 20 | [Соколов ML1. Лекция 9 — bias–variance, бэггинг, RF](https://www.youtube.com/watch?v=JkyTxNbiMn4) | бутстрап, разложение ошибки, OOB | T1.04, T4.01–T4.04 |
| 21 | [Соколов ML1. Лекция 10 — случайный лес, градиентный бустинг](https://www.youtube.com/watch?v=LU5FlFYLHo0) | бустинг, функции потерь, шум | T4.03, T4.05–T4.07, T4.11 |
| 22 | [Соколов ML1. Лекция 11 — бустинг (продолжение)](https://www.youtube.com/watch?v=C0gSbSjS1Xw) | XGBoost, стекинг | T4.08, T4.09 |
| 23 | [Соколов ML1. Лекция 12 — обучение без учителя](https://www.youtube.com/watch?v=hCLtjXiBd3A) | кластеризация, понижение размерности | T7.02, T7.03 |
| 24 | [girafe-ai. Bias-variance decomposition (обязательно)](https://www.youtube.com/watch?v=XN7uR7L5aeY) | bias/variance | T1.04 |
| 25 | [girafe-ai. Unsupervised learning (обязательно)](https://www.youtube.com/watch?v=K1x2c0BR_uA) | обучение без учителя | T7.02, T7.03 |

Альтернативы: DLS — [Решающие деревья](https://www.youtube.com/watch?v=MJwAoWFTMWw), [Композиции алгоритмов](https://www.youtube.com/watch?v=vqF8wrWjR5s), [Градиентный бустинг](https://www.youtube.com/watch?v=JElfEE1OrSU); girafe-ai — [L05](https://www.youtube.com/watch?v=ySEotQmHP8I), [L06](https://www.youtube.com/watch?v=cWrYtdoEnnY).

Дальше по курсу — пет-проект (`gitlab.com/jhonnyquinth/kaggle-competition-task`, БД, Airflow, MLflow; [гайд по MLflow](https://www.youtube.com/watch?v=CJ16eTcgPvc)). Лекции ниже курс велит смотреть по заданию проекта.

**Визуализация**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 26 | [ПЗАД. Лекция 4. Визуализация, ч.1 — историческая](https://www.youtube.com/watch?v=6xRqHGkfc6Y) | зачем визуализировать | T6.01 |
| 27 | [ПЗАД. Лекция 6. Визуализация, ч.2 — одномерный анализ](https://www.youtube.com/watch?v=kOaMvRo2YPI) | гистограммы, boxplot, статистики | T6.01, T6.02 |
| 28 | [ПЗАД. Лекция 7. Визуализация, ч.3 — многомерный анализ](https://www.youtube.com/watch?v=euK2xBgLHIg) | связи признаков | T6.01 |
| 29 | [ПЗАД. Лекция 8. CASE: задача о пробках](https://www.youtube.com/watch?v=R3rUGTf2jIA) | разбор кейса | T6.01, T6.07 |

**Подготовка данных**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 30 | [ПЗАД. Лекция 14. Подготовка данных, ч.1](https://www.youtube.com/watch?v=TTbZM5AGIFM) | пропуски, выбросы, масштабирование | T6.03, T6.04, T2.03 |
| 31 | [ПЗАД. Лекция 15. Подготовка данных, ч.2](https://www.youtube.com/watch?v=w9NU1rXmbgQ) | категориальные признаки, преобразования | T6.05, T6.08 |

**Генерация признаков**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 32 | [ПЗАД. Лекция 16. Генерация признаков, ч.1](https://www.youtube.com/watch?v=QX6ZAhW9yQ8) | feature engineering, кодирования | T6.05–T6.07 |
| 33 | [ПЗАД. Лекция 17. Генерация признаков, ч.2](https://www.youtube.com/watch?v=bTusKjEa4KE) | target encoding, утечка, отбор | T6.06, T6.09 |

**Метрики — усиленные** (+ статья ODS выше)

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 34 | [ПЗАД. Лекция 9. Функции ошибки в задаче регрессии](https://www.youtube.com/watch?v=7zE1wGk3TVA) | MAE, MSE, RMSE, R², MAPE, Huber | T5.01–T5.03 |
| 35 | [ПЗАД. Лекция 10. Качество в задачах классификации](https://www.youtube.com/watch?v=zX7hzjVBqeM) | матрица ошибок, precision, recall, F | T5.04, T5.05, T5.08, T5.09 |
| 36 | [ПЗАД. Лекция 11. Скоринговые функции ошибки](https://www.youtube.com/watch?v=oKf86OZMf3w) | logloss, ROC-AUC | T2.06, T5.06, T5.10 |
| 37 | [ПЗАД. Лекция 12. Кривые в ML](https://www.youtube.com/watch?v=Y3BD_z2DF3M) | курс: «RocAuc и PR-Auc, остальное не нужно» | T5.06, T5.07 |

**Ансамбли — усиленные**

| # | Материал | Темы | Карточки |
|---|---|---|---|
| 38 | [ПЗАД. Лекция 24. Случайный лес](https://www.youtube.com/watch?v=sAcjGjMHduc) | RF, OOB | T4.02–T4.04 |
| 39 | [ПЗАД. Лекция 25. Важность признаков в ансамблях деревьев](https://www.youtube.com/watch?v=ZRa7-F5PvRk) | MDI, permutation | T4.10 |

«++Градиентный бустинг++» на странице курса ведёт на то же видео, что «Кривые» (ПЗАД 12) — похоже на ошибку в курсе; бустинг берём у Соколова 10–11.

**Полезные ссылки курса:** [ПЗАД — слайды и список лекций](https://github.com/Dyakonov/PZAD); «Ассистент по ML» в NotebookLM (приватная, Claude не открывает); справочники — [учебник ШАД](https://education.yandex.ru/handbook/ml), [блог Дьяконова](https://alexanderdyakonov.wordpress.com/), [machinelearning.ru](http://www.machinelearning.ru/wiki/index.php?title=Машинное_обучение), [плейлисты festline](https://www.youtube.com/@festline/playlists).

---

## Справочник (не цепочка)

- **Конспекты ВШЭ ML1 (Соколов)**: https://github.com/esokolov/ml-course-hse → `2023-fall/lecture-notes/*.tex` (лекции 01–11: введение, линрег ×3, линклас ×3, деревья, ансамбли ×3). Получить: `git clone --depth 1 --filter=blob:none --no-checkout <url>` + `git checkout HEAD -- 2023-fall/lecture-notes/`.
- **Материалы DLS МФТИ**: https://github.com/DeepLearningSchool/part_1_ml_cv → `week_01_ml_intro/` (лекция PDF, ноутбуки `part_1_data_analysis`, `part_2_intro_to_sklearn`, ДЗ), `week_02_linear_models/` (лекция PDF «Линейные модели», ноутбуки линрег / регуляризация / логрег, ДЗ). Ноутбуки — хороший источник практических задач в стиле курса.
- **Ноутбук Ершова**: https://github.com/ershovio/youtube_tutorials/blob/master/pandas_tutorial.ipynb
- **NumPy selfedu, остальные уроки (#2–#13)** — только справочник: типы данных, автозаполнение, view/copy, reshape, объединение/разделение, индексация, операции, inf/nan, линал, unique, broadcasting.
- **Учебник ШАД по ML**: https://contest.yandex.ru/tracks/ml/ (= education.yandex.ru/handbook/ml) — для разборов.
- **Дьяконов**: блог https://alexanderdyakonov.wordpress.com/ (посты: AUC ROC 2017/07/28, дисбаланс классов 2021/05/27, proper scoring rules 2020/12/28, «Знакомьтесь, Джини» 2015/12/15, тонкости sklearn 2021/03/04, линейная регрессия++ 2019/10/31); слайды ПЗАД https://github.com/Dyakonov/PZAD (визуализация, метрики, подготовка данных, признаки, ансамбли, RF, важность признаков, бустинг).

## Оценка покрытия теории (18.11)
- Хорошо: линейные модели, метрики, деревья/ансамбли, подготовка данных/признаки.
- Тонко (Claude добирает по справочнику): SVM и многоклассовая (Соколов, конспект lecture07), unsupervised, XGBoost vs LightGBM vs CatBoost.
- Статистика: курс даёт Практикум «Основы статистики» (2 блока) + хендбук по математике — карточки T7.04–T7.06 опираются на них. A/B-тесты в курсе не раскрыты.
- Нет в материалах: основы нейросетей, интерпретация (SHAP) — пользователь ищет материалы.
- **ML в проде — следующая ступень обучения, в эту подготовку НЕ входит.**
