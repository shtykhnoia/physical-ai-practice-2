import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from practice2 import experiments


def report():
    runs = {name: json.loads(Path("logs", name, "evaluation.json").read_text()) for name in experiments}
    fig, axes = plt.subplots(2, 1, figsize=(10, 8), layout="constrained")
    for name, run in runs.items():
        steps, rewards = zip(*sorted(dict(run["curve"]).items()))
        axes[0].plot(steps, rewards, label=name, linestyle="--" if name == "half_iters" else "-")
        errors = [100 * ep["distance"] for ep in run["episodes"]]
        axes[1].plot(range(1, 11), errors, marker=".", label=name)
    axes[0].set(xlabel="Итерация", ylabel="Средняя награда")
    axes[1].axhline(5, color="black", linestyle="--", label="Порог успеха")
    axes[1].set(xlabel="Эпизод", ylabel="До цели, см", xticks=range(1, 11))
    for ax in axes:
        ax.grid(alpha=0.15)
        ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    fig.savefig("curves.png", dpi=150)
    plt.close(fig)
    template = Path("practice2.md").read_text(encoding="utf-8")
    table = Path("results.md").read_text(encoding="utf-8").split("\n", 2)[2].strip()
    Path("REPORT.md").write_text(template.replace("[Сводная таблица](results.md)", table), encoding="utf-8")


if __name__ == "__main__":
    report()
