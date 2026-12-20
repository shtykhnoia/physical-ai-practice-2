# Результаты PandaPickCube

|Опыт|Изменение|Запуск|mean_reward|SR|Δ reward|Δ SR, п.п.|Время, с|Поведение|
|---|---|---|---:|---:|---:|---:|---:|---|
|baseline|`—`|`python train.py --exp_name baseline`|462.160|0/10|+0.000|+0|1544|Подъём: 0/10, средняя ошибка 37.5 см|
|half_iters|`max_iters = 500`|`python train.py --exp_name half_iters --max_iters 500`|434.910|0/10|-27.251|+0|727|Подъём: 0/10, средняя ошибка 40.2 см|
|box_target_strong|`env_cfg.reward_config.scales.box_target = 40.0`|`python train.py --exp_name box_target_strong --box_target 40.0`|659.826|0/10|+197.665|+0|1339|Подъём: 0/10, средняя ошибка 36.8 см|
|qpos_strong|`env_cfg.reward_config.scales.robot_target_qpos = 30.0`|`python train.py --exp_name qpos_strong --robot_target_qpos 30.0`|4480.238|0/10|+4018.078|+0|1256|Подъём: 0/10, средняя ошибка 36.8 см|
|box_target_zero|`env_cfg.reward_config.scales.box_target = 0.0`|`python train.py --exp_name box_target_zero --box_target 0.0`|434.612|0/10|-27.548|+0|1391|Подъём: 0/10, средняя ошибка 36.7 см|
