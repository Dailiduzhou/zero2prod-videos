# 《Zero To Production In Rust》Stage 04：`tracing` 结构化链路日志与泛型 `sink` 注入 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-04-telemetry-and-logging`）  
> **分片目录**：`part4-stage04`  
> **预计总时长**：约 102 秒（21 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 4 · Stage 04：`tracing` 结构化链路日志与泛型 `sink` 注入（重难加长）

- **分支**：`stage-04-telemetry-and-logging`
- **预计时长**：约 102 秒（21 个段落）
- **文件准备**：从 `stage-04-telemetry-and-logging` 拷出 `src/routes/subscriptions.rs`、`src/startup.rs`、`src/telemetry.rs`、`tests/api/helpers.rs` 到 `part4-stage04/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/subscriptions.rs, lang: rust }
blocks:
  startup: { file: ./code/startup.rs, lang: rust }
  telemetry: { file: ./code/telemetry.rs, lang: rust }
  helpers: { file: ./code/helpers.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s04_01
    text: "第四阶段收掉 {println!}，先用一条真实日志看懂什么是 {tracing}"
    say: "第四阶段收掉 println 宏，先用一条真实日志看懂什么是 tracing"
    duration: 4.8
    scene: terminal
    focus: { from: 14, to: 26 }
    terminal:
      lines:
        - "{\"msg\":\"[ADDING A NEW SUBSCRIBER - START]\",\"request_id\":\"7f3a...\",\"subscriber_email\":\"ursula@gmail.com\"}"
        - "{\"msg\":\"[SAVING NEW SUBSCRIBER... - START]\",\"request_id\":\"7f3a...\"}"
        - "{\"msg\":\"[SAVING NEW SUBSCRIBER... - END]\",\"request_id\":\"7f3a...\",\"elapsed_milliseconds\":4}"
        - "{\"msg\":\"[ADDING A NEW SUBSCRIBER - END]\",\"request_id\":\"7f3a...\",\"elapsed_milliseconds\":6}"
      reveal: [0.2, 1.0, 1.9, 2.8]
      highlight: 3
      highlightAt: 3.4

  - id: s04_02
    text: "普通日志只记「某一瞬间发生了什么」，并发一高根本分不清谁是谁"
    duration: 4.8
    focus: { from: 14, to: 25 }

  - id: s04_03
    text: "而 {tracing} 核心是 {Span}：一个有开始、有结束、能嵌套的时间区间"
    say: "而 tracing 核心是 Span：一个有开始、有结束、能嵌套的时间区间"
    duration: 5.0
    focus: { from: 18, to: 25 }

  - id: s04_04
    text: "刚才 JSON 里每个区间都自带 {START/END}、耗时毫秒数和同一条 {request_id}"
    say: "刚才 JSON 里每个区间都自带 START END、耗时毫秒数和同一条 request id"
    duration: 7.0
    focus: { from: 18, to: 25 }

  - id: s04_05
    text: "不用像 Go 那样把 {context.Context} 层层透传，子 Span 自动继承父上下文"
    say: "不用像 Go 那样把 context 层层透传，子 Span 自动继承父上下文"
    duration: 5.0
    focus: { from: 18, to: 25 }

  - id: s04_06
    text: "具体怎么埋点？入口层挂 {TracingLogger} 中间件，自动分配 {request_id}"
    say: "具体怎么埋点？入口层挂 TracingLogger 中间件，自动分配 request id"
    duration: 4.8
    scene: card
    card: { block: startup, focus: { from: 14, to: 21 } }

  - id: s04_07
    text: "进入 {subscribe} 时，养成先全 {skip} 再白名单挑字段的安全习惯"
    say: "进入 subscribe 时，养成先全 skip 再白名单挑字段的安全习惯"
    duration: 4.8
    focus: { from: 18, to: 25 }
    inline: { text: "skip(form, pool)", line: 20 }

  - id: s04_08
    text: "用 {%} 走 {Display} 格式化，只记录业务需要的姓名和邮箱"
    say: "用百分号走 Display 格式化，只记录业务需要的姓名和邮箱"
    duration: 4.4
    focus: { from: 21, to: 24 }
    inline: "%form.email"

  - id: s04_09
    text: "再把写库拆成 {insert_subscriber}，单独包一层数据库子 {Span}"
    say: "再把写库拆成 insert_subscriber，单独包一层数据库子 Span"
    duration: 4.6
    focus: { from: 34, to: 38 }
    inline: "Saving new subscriber details"

  - id: s04_10
    text: "失败时用 {tracing::error!} 记录事件，自动挂在当前 SQL Span 下"
    say: "失败时用 tracing error 宏记录事件，自动挂在当前 SQL Span 下"
    duration: 4.8
    focus: { from: 51, to: 54 }
    inline: "tracing::error!"

  - id: s04_11
    text: "日志收集管道怎么拼？打开 {telemetry.rs} 看三层积木"
    say: "日志收集管道怎么拼？打开 telemetry.rs 看三层积木"
    duration: 4.2
    scene: card
    card: { block: telemetry, focus: { from: 17, to: 35 } }

  - id: s04_12
    text: "{EnvFilter} 读 {RUST_LOG} 动态调级别，{JsonStorage} 暂存父子字段"
    say: "EnvFilter 读 RUST_LOG 动态调级别，JsonStorage 暂存父子字段"
    duration: 4.8
    scene: card
    card: { block: telemetry, focus: { from: 27, to: 35 } }

  - id: s04_13
    text: "最外层 {BunyanFormattingLayer} 负责把整棵上下文树打成单行 JSON"
    say: "最外层 BunyanFormattingLayer 负责把整棵上下文树打成单行 JSON"
    duration: 4.8
    scene: card
    card: { block: telemetry, focus: { from: 29, to: 35 } }

  - id: s04_14
    text: "{LogTracer::init()} 顺手把老式 {log} 依赖也桥接进同一管道"
    say: "LogTracer init 顺手把老式 log 依赖也桥接进同一管道"
    duration: 4.6
    scene: card
    card: { block: telemetry, focus: { from: 38, to: 42 } }

  - id: s04_15
    text: "重点细看这个泛型参数 {sink}：为什么不直接写死输出到 {stdout}？"
    say: "重点细看这个泛型参数 sink：为什么不直接写死输出到 stdout？"
    duration: 4.8
    scene: card
    card: { block: telemetry, focus: { from: 17, to: 25 } }

  - id: s04_16
    text: "约束 {for<'a> MakeWriter<'a>} 意思是：日志层每次写入都能跨线程借出目标流"
    say: "约束 MakeWriter 意思是：日志层每次写入都能跨线程借出目标流"
    duration: 5.2
    scene: card
    card: { block: telemetry, focus: { from: 22, to: 25 } }

  - id: s04_17
    text: "这种依赖注入让同一套管道无缝适配三种场景：生产、静默测试和排障"
    duration: 5.0
    scene: card
    card: { block: telemetry, focus: { from: 17, to: 30 } }

  - id: s04_18
    text: "生产入口传入 {std::io::stdout}，交给 Docker 和日志平台统一采集"
    say: "生产入口传入 std io stdout，交给 Docker 和日志平台统一采集"
    duration: 4.6
    scene: card
    card: { block: helpers, focus: { from: 12, to: 22 } }

  - id: s04_19
    text: "测试侧用 {LazyLock} 保证只初始化一次，默认传 {std::io::sink} 黑洞丢弃"
    say: "测试侧用 LazyLock 保证只初始化一次，默认传 std io sink 黑洞丢弃"
    duration: 5.0
    scene: card
    card: { block: helpers, focus: { from: 12, to: 22 } }

  - id: s04_20
    text: "日常 {cargo test} 干干净净；要查单条失败用例，加 {TEST_LOG=true} 秒切 {stdout}"
    say: "日常 cargo test 干干净净；要查单条失败用例，加 TEST_LOG 等于 true 秒切 stdout"
    duration: 7.0
    scene: terminal
    focus: { from: 18, to: 56 }
    terminal:
      lines:
        - "$ cargo test                                                # 默认走 std::io::sink 静默"
        - "$ TEST_LOG=true RUST_LOG=sqlx=debug,zero2prod=info \\"
        - "    cargo test subscribe_returns_a_200 -- --nocapture       # 按需切 stdout 排障"
      reveal: [0.2, 1.3, 2.3]
      highlight: 2
      highlightAt: 3.1

  - id: s04_21
    text: "至此四大底座就位，下期进入 Stage 05 领域建模与属性测试"
    duration: 4.4
    focus: { from: 18, to: 31 }
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part4-stage04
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
