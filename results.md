# Результаты PandaPickCube

|Опыт|Изменение|Команда обучения|mean_reward|SR|Δ награды|Δ SR, п.п.|Время, с|Подъём|Ошибка, см|
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
|baseline|`—`|`python train.py --exp_name baseline`|1401.664|10/10|+0.000|+0|4565|10/10|1.0|
|half_iters|`--max_iters 500`|`python train.py --exp_name half_iters --max_iters 500`|1361.167|8/10|-40.497|-20|2335|10/10|2.0|
|box_target_strong|`env_cfg.reward_config.scales.box_target = 40.0`|`python train.py --exp_name box_target_strong --box_target 40.0`|1038.265|0/10|-363.399|-100|4604|0/10|36.8|
|qpos_strong|`env_cfg.reward_config.scales.robot_target_qpos = 30.0`|`python train.py --exp_name qpos_strong --robot_target_qpos 30.0`|4530.099|0/10|+3128.435|-100|2096|0/10|36.8|
|box_target_zero|`env_cfg.reward_config.scales.box_target = 0.0`|`python train.py --exp_name box_target_zero --box_target 0.0`|612.079|0/10|-789.585|-100|4569|0/10|37.1|
