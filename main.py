import json
from math import exp, log
from pathlib import Path


def trend(z):
    m = len(z)
    if m < 2:
        return 0, log(z[0]) if m else 0
    y = list(map(log, z))
    x = (m - 1) / 2
    r = 12 * sum((i - x) * y[i] for i in range(m)) / (m * (m * m - 1))
    return r, sum(y) / m + r * x


if __name__ == "__main__":
    Path("/output").mkdir(exist_ok=True)
    for p in Path("/input").iterdir():
        rows = [(g["visits"], g, z, *trend(z))
            for g in json.loads(p.read_bytes())["games"]
            for z in ([v for v in g["daily_visits"] if v],)]
        s = sorted([r for v, _, _, r, _ in rows if v >= 25000]
            or [r for _, _, _, r, _ in rows])
        w = s[len(s) // 2] if s else 0
        pairs = sorted(
            (-(log(v + 30 * exp((e + log(z[-1])) / 2))
                + 15 * ((r - 0.12 * (m == 2)) * (m - 1) / (m + 3))
                + 0.64 * log(min(0.1, max(0.005, g["favorites"] / max(1, v))))
                + 0.53 * log(min(22, max(1, g["avg_session_min"])))
                + 27 * w - 0.85 * (1 < m < 5)), g["id"])
            for v, g, z, r, e in rows
            if w >= -0.017 and v < 25000 and (m := len(z))
            and all(z[i + 1] < 3 * z[i] for i in range(m - 1))
            and z[-1] * 2 >= max(z))
        Path(f"/output/{p.stem}.out").write_text(json.dumps(
            [i for ns, i in pairs[:10] if ns < -11.1]
            or [i for _, i in pairs[:1]]))
