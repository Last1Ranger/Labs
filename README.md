# Рабочие тетради по искусственному интеллекту

Семь Jupyter-ноутбуков с кодом, сохранёнными результатами, графиками и выводами. Нумерация соответствует исходным тетрадям.

| Тетрадь | Содержание |
| --- | --- |
| [№ 3](workbook-3.ipynb) | Метрики расстояния, классификация k ближайших соседей, кодирование категорий |
| [№ 4](workbook-4.ipynb) | Метод наименьших квадратов, экстраполяция, простая и множественная регрессия, 10 вариантов задания со звёздочкой |
| [№ 5](workbook-5.ipynb) | Классы Python, бинарное дерево поиска, деревья решений для классификации и регрессии |
| [№ 6](workbook-6.ipynb) | Генетический алгоритм для 10 вариантов, имитация отжига для 8 вариантов, анализ длины цикла |
| [№ 7-1](workbook-7-1.ipynb) | Персептрон, обратное распространение ошибки, функции активации, MLP для классификации и регрессии |
| [№ 7-2](workbook-7-2.ipynb) | Бинарная модель Keras, классификация MNIST, подбор параметров и финальное обучение CNN на CIFAR-10 |
| [№ 8](workbook-8.ipynb) | Метод k-средних, дендрограммы и агломеративная кластеризация |

## Запуск

Ноутбуки проверены с Python 3.12. Запустите из корня репозитория.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab
```

Откройте нужный ноутбук и выберите **Run → Run All Cells**. В тетради № 7-2 первый запуск скачает MNIST и CIFAR-10. Обучение всех моделей CIFAR-10 на CPU занимает больше времени, чем запуск остальных тетрадей. Сохранённые результаты сверточных сетей получены с `WORKBOOK_MIXED_BFLOAT16=1` на процессоре с поддержкой BF16. При обычном запуске TensorFlow использует стандартную точность.

## Данные

Файлы CSV находятся в `data/`. Модельные данные и таблицы вариантов заданы в самих ноутбуках.

- Стаж и зарплата. [Salary_Data.csv](https://raw.githubusercontent.com/AnnaShestova/salary-years-simple-linear-regression/master/Salary_Data.csv)
- Потребление топлива. [petrol_consumption.csv](https://raw.githubusercontent.com/likarajo/petrol_consumption/master/data/petrol_consumption.csv)
- Качество красного вина. [winequality-red.csv](https://raw.githubusercontent.com/aniruddhachoudhury/Red-Wine-Quality/master/winequality-red.csv)
- Ирисы Фишера. [iris.csv](https://gist.githubusercontent.com/netj/8836201/raw/6f9306ad21398ea43cba4f7d537619d0e07d5ae3/iris.csv)
- Покупатели торгового центра. [Mall_Customers.csv](https://raw.githubusercontent.com/lucko515/clustering-python/master/Customer%20in%20Mall%20clusterng/Mall_Customers.csv)
- Учебный набор Boston Housing. [scikit-learn 1.1.3](https://raw.githubusercontent.com/scikit-learn/scikit-learn/1.1.3/sklearn/datasets/data/boston_house_prices.csv)
- Наборы изображений. [MNIST](https://keras.io/api/datasets/mnist/) · [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html)

## Операционные системы

[Шесть практических работ по ОС — исходный код, результаты запусков и отчёты в PDF](operating-systems/).

## Компьютерные сети

Практические работы № 1–7 по Cisco Packet Tracer и Wireshark. В разделе собраны проекты, конфигурации IOS, захват трафика и отчёты в PDF и Word. [Открыть работы](computer-networks/README.md)
