# 《Zero To Production In Rust》Stage 01：最小 Web 骨架与黑盒测试 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-01-web-skeleton`）  
> **分片目录**：`part1-stage01`  
> **预计总时长**：约 70 秒（16 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 1 · 仓库导览 & Stage 01：最小 Web 骨架与黑盒测试

- **分支**：`stage-01-web-skeleton`
- **预计时长**：约 70 秒（16 个段落）
- **文件准备**：从 `stage-01-web-skeleton` 拷出 `src/startup.rs`、`src/main.rs`、`tests/api/helpers.rs`、`tests/api/health_check.rs` 到 `part1-stage01/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/startup.rs, lang: rust }
blocks:
  entry: { file: ./code/main.rs, lang: rust }
  helpers: { file: ./code/helpers.rs, lang: rust }
  test: { file: ./code/health_check.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s01_01
    text: "不啃语法书，用 {zero2prod} 十个分支跑通 Rust 后端"
    say: "不啃语法书，用 zero2prod 十个分支跑通 Rust 后端"
    duration: 4.4
    scene: terminal
    focus: { from: 1, to: 1 }
    terminal:
      lines:
        - "$ git branch -a"
        - "  stage-01-web-skeleton"
        - "  stage-02-db-and-config"
        - "  stage-03-docker-and-offline-build"
        - "  stage-04-telemetry-and-logging  # ... stage-10"
      reveal: [0.2, 0.8, 1.3, 1.8, 2.3]
      highlight: 2
      highlightAt: 2.9

  - id: s01_02
    text: "今天先拆解前四个阶段，把工程底座一次搭齐"
    duration: 3.8
    focus: { from: 1, to: 6 }

  - id: s01_03
    text: "第一阶段不写业务，先做一个 {GET /health_check} 探针"
    say: "第一阶段不写业务，先做一个 GET health_check 探针"
    duration: 4.2
    focus: { from: 11, to: 13 }

  - id: s01_04
    text: "把核心装配拆进库里的 {run} 函数，而不是全塞进 {main}"
    duration: 4.4
    focus: { from: 11, to: 11 }
    inline: "listener: TcpListener"

  - id: s01_05
    text: "注意 {HttpServer::new} 接收的是闭包，而不是现成的 {App}"
    say: "注意 HttpServer new 接收的是闭包，而不是现成的 App"
    duration: 4.6
    focus: { from: 13, to: 13 }
    inline: "|| App::new()"

  - id: s01_06
    text: "因为 {actix-web} 会按 CPU 核数启动多个独立 Worker 线程"
    say: "因为 actix-web 会按 CPU 核数启动多个独立 Worker 线程"
    duration: 4.4
    focus: { from: 12, to: 16 }

  - id: s01_07
    text: "每个线程都会调用这个闭包，构造各自独立的 {App} 实例"
    duration: 4.4
    focus: { from: 13, to: 16 }
    inline: ".listen(listener)?"

  - id: s01_08
    text: "生产入口 {main.rs} 极薄，只靠 {#[tokio::main]} 拉起运行时"
    say: "生产入口 main.rs 极薄，只靠 tokio main 宏拉起运行时"
    duration: 4.6
    scene: card
    card: { block: entry, focus: { from: 7, to: 11 } }

  - id: s01_09
    text: "它绑定固定端口 {8000}，再把监听器移交给库里的 {run}"
    duration: 4.2
    scene: card
    card: { block: entry, focus: { from: 9, to: 10 } }

  - id: s01_10
    text: "为什么要把 {TcpListener} 抽到外部注入？看测试就知道"
    say: "为什么要把 TcpListener 抽到外部注入？看测试就知道"
    duration: 4.2
    scene: card
    card: { block: helpers, focus: { from: 12, to: 17 } }

  - id: s01_11
    text: "测试绑定端口 {0}，让内核自动分配随机空闲端口"
    duration: 4.0
    scene: card
    card: { block: helpers, focus: { from: 14, to: 14 } }

  - id: s01_12
    text: "必须先读出 {port} 再把 {listener} 移交给 {run}，否则编译报错"
    duration: 4.6
    scene: card
    card: { block: helpers, focus: { from: 16, to: 17 } }

  - id: s01_13
    text: "如果把这两行对调，所有权检查会当场拦住"
    duration: 4.0
    scene: terminal
    focus: { from: 11, to: 19 }
    terminal:
      lines:
        - "$ cargo test"
        - "error[E0382]: borrow of moved value: `listener`"
        - "  --> tests/api/helpers.rs:17:16"
        - "   | value moved into `run(listener)` before `.local_addr()`"
      reveal: [0.2, 0.9, 1.4, 1.9]
      highlight: 2
      highlightAt: 2.4

  - id: s01_14
    text: "后台服务随 {#[tokio::test]} 临时运行时结束自动回收"
    say: "后台服务随 tokio test 临时运行时结束自动回收"
    duration: 4.2
    scene: card
    card: { block: helpers, focus: { from: 19, to: 24 } }

  - id: s01_15
    text: "集成测试用 {reqwest} 发真实 HTTP 请求，彻底黑盒验证契约"
    say: "集成测试用 reqwest 发真实 HTTP 请求，彻底黑盒验证契约"
    duration: 4.6
    scene: card
    card: { block: test, focus: { from: 7, to: 21 } }

  - id: s01_16
    text: "第一天就配齐测试、{fmt}、{clippy} 与 {doc} 四道 CI 门禁"
    say: "第一天就配齐测试、fmt、clippy 与 doc 四道 CI 门禁"
    duration: 4.6
    scene: terminal
    focus: { from: 11, to: 19 }
    terminal:
      lines:
        - "$ cargo test && cargo clippy --all-targets -- -D warnings"
        - "running 1 test"
        - "test health_check::health_check_works ... ok"
        - "Finished clippy + rustfmt + rustdoc (0 warnings)"
      reveal: [0.2, 1.0, 1.6, 2.3]
      highlight: 3
      highlightAt: 2.9
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part1-stage01
)

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s01-04/$p"
  bun scripts/build-highlight.mjs  "$PROJ"
  bun scripts/build-timeline.mjs   "$PROJ"
  bun scripts/validate-timeline.mjs "$PROJ"
done

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s01-04/$p"
  # <你的 TTS> --srt "$PROJ/build/tts.srt" --fit
  bun scripts/check-tts-report.mjs "$PROJ" --report "$PROJ/build/report.json"
done

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s01-04/$p"
  bun scripts/render.mjs "$PROJ" --shards 4
  python3 <ffmpeg-skill>/scripts/sequence.py \
    --dir "$PROJ/build/frames" --pattern "frame_%05d.png" --fps 60 \
    -o "$PROJ/video.mp4"
  python3 <ffmpeg-skill>/scripts/audio.py \
    --video "$PROJ/video.mp4" --audio "$PROJ/build/timeline.wav" \
    -o "$PROJ/out.mp4"
done
```
