import json
import subprocess
import sys
import time
from pathlib import Path

experiments = {
    "baseline": ("", "—"),
    "half_iters": ("--max_iters 500", "--max_iters 500"),
    "box_target_strong": ("--box_target 40.0", "env_cfg.reward_config.scales.box_target = 40.0"),
    "qpos_strong": ("--robot_target_qpos 30.0", "env_cfg.reward_config.scales.robot_target_qpos = 30.0"),
    "box_target_zero": ("--box_target 0.0", "env_cfg.reward_config.scales.box_target = 0.0"),
}


def evaluate(checkpoint):
    import inference as sim
    import torch

    torch.set_num_threads(2)
    runner = sim.build_runner(str(checkpoint), "cpu")
    policy = runner.get_inference_policy(device="cpu")
    cfg = sim.registry.get_default_config(sim.ENV_NAME)
    sim.apply_mjx_overrides_to_playground_cfg(cfg)
    env = sim.registry.load(sim.ENV_NAME, config=cfg)
    reset, step = sim.jax.jit(env.reset), sim.jax.jit(env.step)
    episodes = []
    for seed in range(42, 52):
        _, _, grasp, success, error = sim.rollout_single_episode(
            env, policy, sim.jax.random.PRNGKey(seed), cfg.episode_length,
            isinstance(env.observation_size, dict), reset, step
        )
        episodes.append(dict(seed=seed, grasp=bool(grasp), success=bool(success), distance=error))
    return episodes


def run():
    rows = []
    for name, (flags, change) in experiments.items():
        folder = Path("logs") / name
        folder.mkdir(parents=True, exist_ok=True)
        command = f"train.py --exp_name {name} {flags}".strip()
        result = folder / "evaluation.json"
        if not result.exists():
            duration = folder / "seconds.txt"
            if not duration.exists():
                start = time.monotonic()
                with (folder / "training.log").open("w") as stream:
                    subprocess.run([sys.executable, "-X", "utf8", "-u", *command.split()], stdout=stream, check=True)
                duration.write_text(str(round(time.monotonic() - start)))
            from tensorboard.backend.event_processing.event_accumulator import EventAccumulator
            events = EventAccumulator(str(folder)).Reload()
            curve = events.Scalars("Train/mean_reward")
            checkpoint = folder / ("model_499.pt" if name == "half_iters" else "model_1000.pt")
            data = dict(seconds=int(duration.read_text()), reward=curve[-1].value,
                        episodes=evaluate(checkpoint), curve=[[point.step, point.value] for point in curve])
            result.write_text(json.dumps(data))
        data = json.loads(result.read_text())
        wins = sum(ep["success"] for ep in data["episodes"])
        lifts = sum(ep["grasp"] for ep in data["episodes"])
        distance = sum(ep["distance"] for ep in data["episodes"]) * 10
        reward = data["reward"]
        if name == "baseline":
            base_reward, base_wins = reward, wins
        rows.append(
            f"|{name}|`{change}`|`python {command}`|"
            f"{reward:.3f}|{wins}/10|{reward-base_reward:+.3f}|{(wins-base_wins)*10:+d}|"
            f"{data['seconds']}|{lifts}/10|{distance:.1f}|"
        )
    Path("results.md").write_text(
        "# Результаты PandaPickCube\n\n"
        "|Опыт|Изменение|Команда обучения|mean_reward|SR|Δ награды|Δ SR, п.п.|Время, с|Подъём|Ошибка, см|\n"
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|\n"
        + "\n".join(rows) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    run()
