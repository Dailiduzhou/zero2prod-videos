# 《Zero To Production In Rust》Stage 02：表单解析（对照 Gin）、编译期 SQL 校验与测试隔离 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-02-db-and-config`）  
> **分片目录**：`part2-stage02`  
> **预计总时长**：约 88 秒（19 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 2 · Stage 02：表单解析（对照 Gin）、编译期 SQL 校验与测试隔离

- **分支**：`stage-02-db-and-config`
- **预计时长**：约 88 秒（19 个段落）
- **文件准备**：从 `stage-02-db-and-config` 拷出 `src/routes/subscriptions.rs`、`src/startup.rs`、`tests/api/helpers.rs`、`tests/api/subscriptions.rs` 到 `part2-stage02/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/subscriptions.rs, lang: rust }
blocks:
  startup: { file: ./code/startup.rs, lang: rust }
  helpers: { file: ./code/helpers.rs, lang: rust }
  sub_test: { file: ./code/subscriptions_test.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s02_01
    text: "进入第二阶段，落地订阅接口 {POST /subscriptions}"
    say: "进入第二阶段，落地订阅接口 POST subscriptions"
    duration: 4.2
    focus: { from: 7, to: 12 }

  - id: s02_02
    text: "给 {FormData} 派生 {Deserialize}，由 {serde} 编译期生成解析代码"
    say: "给 FormData 派生 Deserialize，由 serde 编译期生成解析代码"
    duration: 4.8
    focus: { from: 8, to: 12 }
    inline: "serde::Deserialize"

  - id: s02_03
    text: "再看函数签名：只需写一行参数 {web::Form<FormData>}"
    say: "再看函数签名：只需写一行参数 web Form FormData"
    duration: 4.4
    focus: { from: 17, to: 17 }
    inline: "web::Form<FormData>"

  - id: s02_04
    text: "对照 Go 的 {Gin}：平时要手写 {c.ShouldBind} 再判断 {err != nil}"
    say: "对照 Go 的 Gin：平时要手写 c dot ShouldBind 再判断 err 不等于 nil"
    duration: 5.2
    scene: terminal
    focus: { from: 17, to: 17 }
    terminal:
      lines:
        - "// Go Gin: 运行时反射读 struct tag，需在 handler 内手写判错"
        - "var form FormData"
        - "if err := c.ShouldBind(&form); err != nil { c.Status(400); return }"
        - "// Rust actix-web: FromRequest 提取器 + serde 零反射，进函数前自动拦截 400"
      reveal: [0.2, 1.0, 1.8, 2.8]
      highlight: 4
      highlightAt: 3.5

  - id: s02_05
    text: "{Gin} 依赖运行时反射读取 tag，而 {actix-web} 靠编译期单态化"
    say: "Gin 依赖运行时反射读取 tag，而 actix-web 靠编译期单态化"
    duration: 4.8
    focus: { from: 14, to: 17 }

  - id: s02_06
    text: "请求到达时先跑提取器，缺 {name} 或 {email} 直接返回 {400}，根本不进函数体"
    duration: 5.0
    scene: card
    card: { block: sub_test, focus: { from: 33, to: 44 } }

  - id: s02_07
    text: "测试侧用了表格驱动测试，把三组缺参载荷集中循环断言"
    duration: 4.4
    scene: card
    card:
      block: sub_test
      focus:
        - { at: 0.0, from: 35, to: 44 }
        - { at: 2.0, from: 45, to: 59 }

  - id: s02_08
    text: "回到主逻辑，持久化核心是 {sqlx::query!} 编译期宏"
    say: "回到主逻辑，持久化核心是 sqlx query 宏"
    duration: 4.4
    focus:
      - { at: 0.0, from: 19, to: 19 }
      - { at: 1.0, from: 19, to: 28 }
    inline: { text: "sqlx::query!", line: 19 }

  - id: s02_09
    text: "如果把表名 {subscriptions} 拼错少个 {s}，不用运行直接编译报错"
    duration: 4.8
    scene: terminal
    focus: { from: 19, to: 28 }
    terminal:
      lines:
        - "$ cargo check"
        - "error: error returned from database: relation \"subscription\" does not exist"
        - "  --> src/routes/subscriptions.rs:19:11"
        - "   | INSERT INTO subscription (id, email, name, subscribed_at)"
      reveal: [0.2, 1.0, 1.6, 2.2]
      highlight: 2
      highlightAt: 2.8

  - id: s02_10
    text: "再看连接是怎么传进来的：{pool.get_ref()} 借出只读 {&PgPool}"
    say: "再看连接是怎么传进来的：pool dot get_ref 借出只读 PgPool 引用"
    duration: 4.6
    focus: { from: 29, to: 31 }
    inline: "pool.get_ref()"

  - id: s02_11
    text: "为什么不用单个 {PgConnection}？因为多 Worker 闭包要求能 {Clone}"
    say: "为什么不用单个 PgConnection？因为多 Worker 闭包要求能 Clone"
    duration: 4.8
    scene: card
    card: { block: startup, focus: { from: 10, to: 20 } }

  - id: s02_12
    text: "就算包进 {web::Data}（底层 {Arc}），单连接执行需要 {&mut}，编译器依然拒绝"
    say: "就算包进 web Data，底层是 Arc，单连接执行需要可变引用，编译器依然拒绝"
    duration: 5.2
    scene: card
    card: { block: startup, focus: { from: 11, to: 19 } }

  - id: s02_13
    text: "编译器在编译期堵死了单连接并发冲突，把我们自然推向 {PgPool}"
    say: "编译器在编译期堵死了单连接并发冲突，把我们自然推向 PgPool"
    duration: 4.8
    scene: card
    card: { block: startup, focus: { from: 12, to: 20 } }

  - id: s02_14
    text: "测试不仅断言 {200}，还要直接查库确认数据真的落盘了"
    duration: 4.4
    scene: card
    card: { block: sub_test, focus: { from: 22, to: 30 } }

  - id: s02_15
    text: "但数据库是巨大的全局变量，共用同个库第二遍测试就会撞唯一键"
    duration: 4.8
    scene: card
    card: { block: helpers, focus: { from: 22, to: 26 } }

  - id: s02_16
    text: "所以每次 {spawn_app} 都用 {Uuid::new_v4()} 现建独立临时库"
    say: "所以每次 spawn_app 都用 UUID v 四 现建独立临时库"
    duration: 4.6
    scene: card
    card: { block: helpers, focus: { from: 16, to: 25 } }

  - id: s02_17
    text: "建完立刻跑全量迁移，连续跑两遍 {cargo test} 依然全绿"
    duration: 4.6
    scene: terminal
    focus: { from: 19, to: 38 }
    terminal:
      lines:
        - "$ cargo test && cargo test"
        - "test health_check::health_check_works ... ok"
        - "test subscriptions::subscribe_returns_a_200_for_valid_form_data ... ok"
        - "test subscriptions::subscribe_returns_a_400_when_data_is_missing ... ok"
      reveal: [0.2, 0.9, 1.5, 2.1]
      highlight: 3
      highlightAt: 2.7

  - id: s02_18
    text: "最后留个伏笔：这里的 {println!} 在生产高并发下很快就会失控"
    say: "最后留个伏笔：这里的 println 宏在生产高并发下很快就会失控"
    duration: 4.6
    focus: { from: 34, to: 37 }
    inline: "println!"
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part2-stage02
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
