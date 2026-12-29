# PandaPickCube · Tesla T4, 4096 сред

| Эксперимент | Изменение | mean_reward | Δ награды | SR | Δ SR, п.п. | Подъём | Ошибка, см | Время, с |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| baseline | 1001 итерация | 1401.664 | 0 | 10/10 | 0 | 10/10 | 1.0 | 4565 |
| half_iters | 500 итераций | 1361.167 | −40.497 | 8/10 | −20 | 10/10 | 2.0 | 2335 |
| box_target_strong | `box_target = 40` | 1038.265 | −363.399 | 0/10 | −100 | 0/10 | 36.8 | 4604 |
| qpos_strong | `robot_target_qpos = 30` | 4530.099 | +3128.435 | 0/10 | −100 | 0/10 | 36.8 | 2096 |
| box_target_zero | `box_target = 0` | 612.079 | −789.585 | 0/10 | −100 | 0/10 | 37.1 | 4569 |

Награда взята из последней записи `Train/mean_reward`. Ошибка — среднее расстояние до цели. Время указано по журналу обучения без оценки; для двух последних запусков оно может не учитывать часть работы до восстановления из чекпоинтов.

## Команды обучения

Базовые команды для чистого каталога запусков. При восстановлении двух последних опытов использовался `--resume`.

```bash
python train.py --exp_name baseline
python train.py --exp_name half_iters --max_iters 500
python train.py --exp_name box_target_strong --box_target 40.0
python train.py --exp_name qpos_strong --robot_target_qpos 30.0
python train.py --exp_name box_target_zero --box_target 0.0
```
