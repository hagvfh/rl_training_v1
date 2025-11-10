# Repository Guidelines

## Project Structure & Module Organization
Library code lives under `source/rl_training`, split into assets, tasks, mdp utilities, and the optional UI extension. Robot meshes and URDFs are stored in `source/rl_training/data/Robots`. Command-line utilities (training, playback, tools) are inside `scripts/`, while experiment logs default to `logs/` and supporting media resides in `docs/`. Mirror changes across both Lite3 and M20 task folders in `.../tasks/manager_based/locomotion/velocity` to keep capabilities aligned.

## Build, Test, and Development Commands
- `python -m pip install -e source/rl_training`: installs the package against an Isaac Lab interpreter for local edits.
- `python scripts/tools/list_envs.py`: verifies the extension is discoverable and lists available environments.
- `python scripts/reinforcement_learning/rsl_rl/train.py --task=Rough-Deeprobotics-Lite3-v0 --headless`: baseline training run; add `--num_envs 2048 --distributed` and launch via `python -m torch.distributed.run --nproc_per_node=<gpus>` for multi-GPU jobs.
- `python scripts/reinforcement_learning/rsl_rl/play.py --task=Rough-Deeprobotics-M20-v0 --num_envs=10 --keyboard`: replays trained policies with optional manual control.
- `tensorboard --logdir=logs`: inspects run metrics.

## Coding Style & Naming Conventions
Use Python 3.11, 4-space indentation, and snake_case file names. Classes remain PascalCase, configs use descriptive snake_case (e.g., `rough_env_cfg.py`). Run `isort --profile black --line-length 120` and format to match Black-style output; type-check targeted modules with `pyright`. Keep environment IDs consistent with the schema `Rough-Deeprobotics-<Robot>-v0`.

## Testing Guidelines
No unit framework is enforced; rely on task-specific rollouts. After modifying tasks, agents, or rewards, run the matching `train.py` scenario for several thousand steps and monitor reward curves via TensorBoard. Re-run `list_envs.py` whenever registry files change. When editing shared utilities, test both Lite3 and M20 variants for parity, documenting any scenario-specific adjustments in PR notes.

## Commit & Pull Request Guidelines
Git history favors concise imperative commits (“Update README.md”, “Add Lite3 assets”). Reference associated issues or experiment IDs in the body when relevant. PRs should summarize touched modules, enumerate validation commands (train/play, TensorBoard, tooling), and include screenshots or logs whenever behavior changes. Request reviews from robot owners and ensure large binaries stay outside Git—reference shared storage links when needed.

## Security & Configuration Tips
Extend the `Extension Search Paths` in Omniverse to include both this repo and the Isaac Lab install before enabling the UI extension. Clean temporary USD caches via `rm -rf /tmp/IsaacLab/usd_*` to prevent disk pressure after long training sessions. Keep credentials and proprietary assets in external secrets storage; never commit them to this repository.

## Interaction rules
- Always preview edits before applying them.
- Require explicit user approval before writing changes to files.
- Do not auto-apply code modifications without review.

## Language preference
- Always respond in Simplified Chinese.
- When the user asks questions in English, still reply in Chinese unless explicitly told otherwise.



