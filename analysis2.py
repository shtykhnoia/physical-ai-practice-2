import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from practice2 import experiments


def report():
    runs = {name: json.loads(Path("logs", name, "evaluation.json").read_text()) for name in experiments}
    scores = {name: sum(ep["success"] for ep in run["episodes"]) for name, run in runs.items()}
    base = scores["baseline"]
    fig, axes = plt.subplots(2, 1, figsize=(10, 9))
    for name, run in runs.items():
        steps, rewards = zip(*run["curve"])
        axes[0].plot(steps, rewards, label=name)
        axes[1].plot(range(1, 11), [100 * ep["distance"] for ep in run["episodes"]], marker=".", label=name)
    axes[0].set(xlabel="Итерация", ylabel="Средняя награда")
    axes[0].legend()
    axes[1].axhline(5, color="black", linestyle="--")
    axes[1].set(xlabel="Эпизод", ylabel="Расстояние до цели, см")
    fig.tight_layout()
    fig.savefig("curves.png")
    plt.close(fig)
    lines = [Path("practice2.md").read_text(encoding="utf-8"), Path("results.md").read_text(encoding="utf-8"),
             "![Награда и расстояние до цели](curves.png)", "## Сравнение с baseline"]
    for name, explanation in [
        ("half_iters", "Сокращение обучения до 500 итераций меняет объём опыта, сохраняя исходную цель."),
        ("box_target_strong", "Усиление box_target повышает ценность приближения куба к цели после касания."),
        ("qpos_strong", "Усиление robot_target_qpos поощряет близость к исходной позе, которая может конкурировать с переносом куба."),
        ("box_target_zero", "Отключение box_target убирает прямое поощрение переноса.")]:
        delta = runs[name]["reward"] - runs["baseline"]["reward"]
        lines.append(f"**{name}.** {explanation} Изменение SR: {(scores[name]-base)*10:+d} п.п., изменение награды: {delta:+.3f}.")
    largest = max(abs(value-base) for value in scores.values())
    leaders = ", ".join(name for name, value in scores.items() if abs(value-base) == largest)
    lines.append(f"Наибольшее отклонение SR: {leaders} ({largest*10} п.п.)." if largest else "По SR варианты не различаются. По одной награде выбрать лучшую политику нельзя.")
    reward_test = "снизилась" if runs["box_target_zero"]["reward"] < runs["baseline"]["reward"] else "не снизилась"
    sr_test = "снижение SR не проверить из-за нулевого baseline" if not base else ("SR снизился" if scores["box_target_zero"] < base else "SR не снизился")
    if not any(scores.values()) and not any(ep["grasp"] for run in runs.values() for ep in run["episodes"]):
        ratio = runs["qpos_strong"]["reward"] / runs["baseline"]["reward"]
        saving = 100 * (1 - runs["half_iters"]["seconds"] / runs["baseline"]["seconds"])
        lines.append(f"**Время и поведение.** Сокращение числа итераций сэкономило {saving:.1f}% времени. Ни одна политика не подняла куб выше порога захвата за 50 эпизодов. Даже при награде в {ratio:.1f} раза выше исходной в qpos_strong перенос не состоялся. Это согласуется с поощрением стартовой позы, но по конечному расстоянию нельзя установить, оставалась ли рука неподвижной.")
    lines.append(f"**Гипотеза.** При нулевом box_target средняя награда {reward_test}; {sr_test}. Один seed обучения и десять эпизодов дают лишь предварительную оценку: один успех меняет SR на 10 п.п.")
    Path("REPORT.md").write_text("\n\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    report()
