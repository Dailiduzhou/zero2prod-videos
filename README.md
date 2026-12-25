# Zero To Production In Rust 分 Stage 代码讲解视频

把《Zero To Production In Rust》10 个 Stage 各制作成一个独立视频：使用 `code-video-master` 生成画面和字幕时间轴，使用 `code-video-tts`（GPT-SoVITS v4）合成旁白并回灌时长，使用 `ffmpeg-skill` 完成编码、混音和拼接。

## 目录结构

```text
zero2prod-videos/
├── README.md                    # 共享规则、环境变量约定、工作流
├── pyproject.toml               # uv 管理的 Python 编排项目
├── uv.lock
├── .python-version
├── .gitignore
├── docs/
│   └── stage-scripts/           # 人工可读的 Markdown 文稿（10 份 Stage）
├── src/
│   └── zero2prod_videos/        # uv 编排 CLI（zv list / zv validate）
├── stages/
│   └── <stage-slug>/
│       ├── stage.yaml           # stage 清单：分支、commit、parts、输出
│       └── parts/
│           └── <part>/
│               ├── script.yaml  # code-video-master 唯一手写渲染输入
│               ├── code/        # 从源仓库对应分支拷贝的代码快照
│               └── build/       # 生成物（git 忽略）：highlight / timeline / srt / frames / tts
└── output/                      # 最终成片（git 忽略）
```

## Stage 映射

| Stage | 文稿 | 源分支 | Part 目录 | 最终输出 |
| :---: | :--- | :--- | :--- | :--- |
| 01 | [stage01-web-skeleton.md](./docs/stage-scripts/stage01-web-skeleton.md) | `stage-01-web-skeleton` | `part1-stage01` | `output/stage01-web-skeleton.mp4` |
| 02 | [stage02-db-and-config.md](./docs/stage-scripts/stage02-db-and-config.md) | `stage-02-db-and-config` | `part2-stage02` | `output/stage02-db-and-config.mp4` |
| 03 | [stage03-docker-and-offline-build.md](./docs/stage-scripts/stage03-docker-and-offline-build.md) | `stage-03-docker-and-offline-build` | `part3-stage03` | `output/stage03-docker-and-offline-build.mp4` |
| 04 | [stage04-telemetry-and-logging.md](./docs/stage-scripts/stage04-telemetry-and-logging.md) | `stage-04-telemetry-and-logging` | `part4-stage04` | `output/stage04-telemetry-and-logging.mp4` |
| 05 | [stage05-domain-and-property-testing.md](./docs/stage-scripts/stage05-domain-and-property-testing.md) | `stage-05-domain-and-property-testing` | `part5-stage05` | `output/stage05-domain-and-property-testing.mp4` |
| 06 | [stage06-http-client-mock-and-tx.md](./docs/stage-scripts/stage06-http-client-mock-and-tx.md) | `stage-06-http-client-mock-and-tx` | `part6a-stage06-client`<br>`part6b-stage06-tx` | `output/stage06-http-client-mock-and-tx.mp4` |
| 07 | [stage07-error-handling.md](./docs/stage-scripts/stage07-error-handling.md) | `stage-07-error-handling` | `part7a-stage07-errors`<br>`part7b-stage07-newsletter` | `output/stage07-error-handling.mp4` |
| 08 | [stage08-password-and-basic-auth.md](./docs/stage-scripts/stage08-password-and-basic-auth.md) | `stage-08-password-and-basic-auth` | `part8-stage08-auth` | `output/stage08-password-and-basic-auth.mp4` |
| 09 | [stage09-redis-session-and-middleware.md](./docs/stage-scripts/stage09-redis-session-and-middleware.md) | `stage-09-redis-session-and-middleware` | `part9-stage09-session` | `output/stage09-redis-session-and-middleware.mp4` |
| 10 | [stage10-idempotency-worker-and-cicd.md](./docs/stage-scripts/stage10-idempotency-worker-and-cicd.md) | `stage-10-idempotency-worker-and-cicd` | `part10a-stage10-idempotency`<br>`part10b-stage10-worker` | `output/stage10-idempotency-worker-and-cicd.mp4` |

Stage 06、07、10 在文稿中各有上下两段（如 6A/6B），因此每个 Stage 下有 2 个 part 工程；渲染完成后把两个 part 拼成一个 Stage 成片。其余 Stage 为单 part。

## 工具链与包管理

| 组件 | 包管理 / 调用方式 |
| :--- | :--- |
| Python 编排与校验 | `uv sync`，用 `uv run zv ...` 执行 |
| code-video-master（JS） | `bun install`；脚本用 `bun` 执行 |
| code-video-tts | 调用本机已装好的 `tts.sh`（GPT-SoVITS v4，默认 48 kHz） |
| ffmpeg-skill | Python 脚本仅依赖标准库，可用 `uv run python <script>` 调用 |

本机实际路径不写进仓库，统一通过环境变量传入（具体赋值见本机未被跟踪的 `AGENTS.md`）：

| 环境变量 | 含义 |
| :--- | :--- |
| `CODE_VIDEO_MASTER_DIR` | code-video-master 目录（含 `scripts/*.mjs` 与已安装依赖） |
| `FFMPEG_SKILL_DIR` | ffmpeg-skill 目录（含 `scripts/sequence.py` / `audio.py` / `join.py`） |
| `TTS_ROOT` | 本地 TTS 工作目录（含 GPT-SoVITS 仓库、模型与虚拟环境） |
| `TTS_SKILL` | `code-video-tts/scripts/tts.sh` 路径 |
| `CHROME_PATH` | Chrome/Chromium 可执行文件路径（可选，覆盖默认值） |
| `ZERO2PROD_SRC_REPO` | 源仓库路径（仅重新同步代码快照时使用，只读） |

## 环境变量与本地配置

仓库只提交共享规则；本机路径、绝对路径和私有偏好写入根目录 `AGENTS.md`，并通过 `.git/info/exclude` 排除，不提交。

## 标准工作流（单个 part）

```bash
PROJECT_ROOT="$(pwd)"
P="stages/stage01-web-skeleton/parts/part1-stage01"
PROJ="$PROJECT_ROOT/$P"

# 1. 校验目录与 script.yaml
uv sync
uv run zv validate

# 2. 生成高亮、时间轴与 SRT
cd "$CODE_VIDEO_MASTER_DIR"
bun scripts/build-highlight.mjs  "$PROJ"
bun scripts/build-timeline.mjs   "$PROJ"
bun scripts/validate-timeline.mjs "$PROJ"

# 3. TTS 合成旁白（默认 v4）
"$TTS_SKILL" --srt "$PROJ/build/tts.srt" --out-dir "$PROJ/build/tts"
bun scripts/check-tts-report.mjs "$PROJ" --report "$PROJ/build/tts/report.json"
# 有 overflow / 语速过高告警：改 script.yaml 对应 duration，重跑 build-timeline + TTS

# 4. 渲染帧并编码
bun scripts/render.mjs "$PROJ" --shards 4
cd "$PROJECT_ROOT"
uv run python "$FFMPEG_SKILL_DIR/scripts/sequence.py" \
  --dir "$PROJ/build/frames" --pattern "frame_%05d.png" --fps 60 \
  -o "$PROJ/out.mp4"

# 5. 混音
uv run python "$FFMPEG_SKILL_DIR/scripts/audio.py" \
  "$PROJ/out.mp4" --replace "$PROJ/build/tts/timeline.wav" \
  -o "$PROJ/out_audio.mp4"
```

### 多 part Stage

Stage 06 / 07 / 10 对每个 part 分别执行上面的 1–5 步，然后用 `join.py` 拼接：

```bash
uv run python "$FFMPEG_SKILL_DIR/scripts/join.py" --copy \
  "$PROJECT_ROOT/stages/stage06-http-client-mock-and-tx/parts/part6a-stage06-client/out_audio.mp4" \
  "$PROJECT_ROOT/stages/stage06-http-client-mock-and-tx/parts/part6b-stage06-tx/out_audio.mp4" \
  -o "$PROJECT_ROOT/output/stage06-http-client-mock-and-tx.mp4"
```

单 part Stage 把 `out_audio.mp4` 放到 `output/<slug>.mp4`。

## 硬约束

- `script.yaml` 是唯一手写渲染输入；`build/` 下的 `subtitles.srt`、`tts.srt`、`aligned.srt`、`timeline.json`、`frames/`、`tts/` 都是生成物，不要手改。
- 调整文案或 `duration` 时，先改 `docs/stage-scripts/` 的文稿，再同步到对应 `script.yaml`。
- `duration` 宁可估宽；TTS 报告里 `speed > 1.15` 需要关注，`overflow`（`--fit-max 1.30` 仍然超出）必须放宽或精简文案。
- TTS 默认走 v4；`--mlx` 只用于快速预览。
- `output/`、`stages/**/build/`、`*.wav`、`.venv/`、`node_modules/` 全部不入库。
- 源仓库只读：代码快照来自对应 `stage-*` 分支，不要为了做视频修改源仓库文件。
- 编码、混音、拼接统一使用 ffmpeg-skill 脚本，不手拼 ffmpeg 命令。
- 本地路径与私有配置只放在未被跟踪的 `AGENTS.md`（或 `.env.local`）中。

## 完成标准

- `uv run zv validate` 通过，`validate-timeline.mjs` 通过。
- TTS `report.json` 无 `overflow`、无过高加速。
- 每个 Stage 在 `output/<slug>.mp4` 有一份 1920×1080 @ 60fps 成片。
