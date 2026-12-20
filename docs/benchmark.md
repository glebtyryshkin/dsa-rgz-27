# Время проверок

Для сравнения взято Total duration в GitHub Actions. Код и тесты одинаковые. В обоих PR deploy не запускается.

| Вариант | Попытка 1, с | Попытка 2, с | Попытка 3, с | Среднее, с |
|---|---:|---:|---:|---:|
| Последовательно, без кэша | [107](https://github.com/glebtyryshkin/dsa-rgz-27/actions/runs/50640963473/attempts/1) | [124](https://github.com/glebtyryshkin/dsa-rgz-27/actions/runs/50640963473/attempts/2) | [102](https://github.com/glebtyryshkin/dsa-rgz-27/actions/runs/50640963473/attempts/3) | 111,00 |
| Параллельно, с кэшем pip | [38](https://github.com/glebtyryshkin/dsa-rgz-27/actions/runs/50641983502/attempts/1) | [40](https://github.com/glebtyryshkin/dsa-rgz-27/actions/runs/50641983502/attempts/2) | [44](https://github.com/glebtyryshkin/dsa-rgz-27/actions/runs/50641983502/attempts/3) | 40,67 |

В параллельном варианте использовался кэш, сохранённый в main. Среднее время сократилось на 70,33 с (63,36 %). Эффекты кэша и параллельного запуска отдельно не измерялись.
