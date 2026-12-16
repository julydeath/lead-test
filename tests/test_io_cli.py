import numpy as np

from leadtest.cli import main
from leadtest.io import read_sweep
from leadtest.simulate import simulate_sweep


def test_read_semicolon_file_with_header(tmp_path):
    sweep = simulate_sweep(20, rng=np.random.default_rng(0))
    lines = ["Exported sweep", "Potential (V);Current (A)"]
    lines += [f"{v};{i * 1e-6}" for v, i in zip(sweep.potential_v, sweep.current_ua, strict=True)]
    path = tmp_path / "sweep.csv"
    path.write_text("\n".join(lines))
    back = read_sweep(path, current_scale=1e6)
    assert np.allclose(back.current_ua, sweep.current_ua)


def test_demo_runs(capsys):
    assert main(["demo", "--seed", "3"]) == 0
    out = capsys.readouterr().out
    assert "Not a health result" in out
    assert "Week-6 check" in out


def test_peak_command(tmp_path, capsys):
    sweep = simulate_sweep(30, rng=np.random.default_rng(4))
    path = tmp_path / "s.csv"
    path.write_text(
        "\n".join(f"{v},{i}" for v, i in zip(sweep.potential_v, sweep.current_ua, strict=True))
    )
    assert main(["peak", str(path)]) == 0
    assert "True" in capsys.readouterr().out
