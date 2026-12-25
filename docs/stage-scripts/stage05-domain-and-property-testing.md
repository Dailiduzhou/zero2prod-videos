# 《Zero To Production In Rust》Stage 05：强类型边界（Parse, don't validate）与属性测试 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-05-domain-and-property-testing`）  
> **分片目录**：`part5-stage05`  
> **预计总时长**：约 106 秒（23 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 5 · Stage 05：强类型边界（Parse, don't validate）与属性测试（加长版）

- **分支**：`stage-05-domain-and-property-testing`
- **预计时长**：约 106 秒（23 个段落）
- **文件准备**：从 `stage-05-domain-and-property-testing` 拷出 `src/domain/subscriber_name.rs`、`src/domain/subscriber_email.rs`、`src/domain/new_subscriber.rs`、`src/routes/subscriptions.rs` 到 `part5-stage05/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/subscriber_name.rs, lang: rust }
blocks:
  email: { file: ./code/subscriber_email.rs, lang: rust }
  new_sub: { file: ./code/new_subscriber.rs, lang: rust }
  route: { file: ./code/subscriptions.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s05_01
    text: "到 Stage 04 为止，空姓名或假邮箱都能直接写进数据库"
    say: "到 Stage 04 为止，空姓名或假邮箱都能直接写进数据库"
    duration: 4.4
    focus: { from: 1, to: 8 }

  - id: s05_02
    text: "传统写法叫「校验 Validate」：写个 {is_valid} 返回布尔值"
    say: "传统写法叫校验 Validate：写个 is_valid 返回布尔值"
    duration: 4.6
    focus: { from: 5, to: 7 }

  - id: s05_03
    text: "但校验完它依然只是裸 {String}，是否合法这个信息直接扔掉了"
    say: "但校验完它依然只是裸 String，是否合法这个信息直接扔掉了"
    duration: 4.8
    focus: { from: 5, to: 7 }

  - id: s05_04
    text: "以后新增导入接口调用入库函数，谁忘调校验，脏数据立刻漏进来"
    duration: 4.8
    focus: { from: 5, to: 7 }

  - id: s05_05
    text: "第五阶段换一种哲学：{Parse, don't validate}——解析而非校验"
    say: "第五阶段换一种哲学：Parse don't validate，解析而非校验"
    duration: 4.8
    focus: { from: 6, to: 7 }
    inline: "SubscriberName(String)"

  - id: s05_06
    text: "核心是两条原则：第一，在系统最外层边界提前完成一次性解析"
    duration: 4.8
    focus: { from: 6, to: 7 }

  - id: s05_07
    text: "第二，把「已合法」的证据编码进强类型，内部字段私有绝不外泄"
    duration: 4.8
    focus: { from: 6, to: 7 }

  - id: s05_08
    text: "如果外部想绕过 {parse} 硬塞空串，编译器会当场拒绝通过"
    duration: 4.6
    scene: terminal
    focus: { from: 6, to: 13 }
    terminal:
      lines:
        - "$ cargo check"
        - "error[E0603]: tuple struct constructor `SubscriberName` is private"
        - "  --> src/routes/subscriptions.rs:36:15"
        - "   | let bad = SubscriberName(\"\".to_string());"
      reveal: [0.2, 0.9, 1.5, 2.1]
      highlight: 2
      highlightAt: 2.7

  - id: s05_09
    text: "唯一合法入口是 {SubscriberName::parse}，把三条业务规则守死"
    say: "唯一合法入口是 SubscriberName parse，把三条业务规则守死"
    duration: 4.6
    focus:
      - { at: 0.0, from: 13, to: 13 }
      - { at: 0.9, from: 13, to: 25 }

  - id: s05_10
    text: "长度上限 256 不用 {s.len()}，因为那算的是 UTF-8 字节数"
    say: "长度上限 256 不用 s dot len，因为那算的是 UTF 八 字节数"
    duration: 4.8
    focus: { from: 15, to: 16 }
    inline: "s.graphemes(true).count()"

  - id: s05_11
    text: "而是用扩展字素簇 {graphemes}，按人类肉眼看到的字符数计数"
    say: "而是用扩展字素簇 graphemes，按人类肉眼看到的字符数计数"
    duration: 4.6
    focus: { from: 15, to: 16 }

  - id: s05_12
    text: "再挡掉 9 个注入和路径特殊字符，全过才返回 {Ok(Self(s))}"
    say: "再挡掉 9 个注入和路径特殊字符，全过才返回 Ok Self s"
    duration: 4.8
    focus: { from: 17, to: 24 }
    inline: { text: "forbidden_characters", line: 17 }

  - id: s05_13
    text: "对外实现 {AsRef<str>} 暴露只读借用，方便传参又不交修改权"
    say: "对外实现 AsRef str 暴露只读借用，方便传参又不交修改权"
    duration: 4.8
    focus: { from: 28, to: 32 }
    inline: "AsRef<str>"

  - id: s05_14
    text: "往下看毫秒级单测：带组合音标的字符重复 256 次依然合法"
    duration: 4.6
    focus: { from: 39, to: 43 }
    inline: "repeat(256)"

  - id: s05_15
    text: "切到邮箱值对象 {SubscriberEmail}，格式校验交给 {validator}"
    say: "切到邮箱值对象 SubscriberEmail，格式校验交给 validator"
    duration: 4.6
    scene: card
    card: { block: email, focus: { from: 6, to: 18 } }

  - id: s05_16
    text: "但手写三五个正常邮箱只是「举例测试」，测不到你没想到的边界"
    duration: 4.8
    scene: card
    card: { block: email, focus: { from: 41, to: 57 } }

  - id: s05_17
    text: "所以引入属性测试 {Property-based Testing}：不写死样例，只声明不变量"
    say: "所以引入属性测试 Property based Testing：不写死样例，只声明不变量"
    duration: 5.2
    scene: card
    card: { block: email, focus: { from: 60, to: 75 } }

  - id: s05_18
    text: "我们声明一条性质：「任意合规的随机邮箱，都必须能被 {parse} 接受」"
    duration: 5.0
    scene: card
    card: { block: email, focus: { from: 71, to: 75 } }

  - id: s05_19
    text: "用 {Arbitrary} 接上 {fake} 随机生成器，{quickcheck} 自动轰炸 100 组输入"
    say: "用 Arbitrary 接上 fake 随机生成器，quickcheck 自动轰炸 100 组输入"
    duration: 5.2
    scene: card
    card: { block: email, focus: { from: 63, to: 75 } }

  - id: s05_20
    text: "一旦撞出反例，框架还会自动缩减到最小失败输入，专门抓盲区 Bug"
    duration: 5.0
    scene: card
    card: { block: email, focus: { from: 63, to: 75 } }
  - id: s05_21
    text: "看边界收口：HTTP 入口用 {TryFrom} 提前解析，失败直接返回 {400}"
    say: "看边界收口：HTTP 入口用 TryFrom 提前解析，失败直接返回 400"
    duration: 4.8
    scene: card
    card: { block: route, focus: { from: 16, to: 39 } }

  - id: s05_22
    text: "核心入库函数只收 {&NewSubscriber}：不合法的数据根本造不出来"
    say: "核心入库函数只收 NewSubscriber 引用：不合法的数据根本造不出来"
    duration: 4.8
    scene: card
    card: { block: route, focus: { from: 52, to: 65 } }

  - id: s05_23
    text: "单测、属性测试与黑盒集成测试各司其职，组成稳固的测试金字塔"
    duration: 4.6
    scene: terminal
    focus: { from: 39, to: 43 }
    terminal:
      lines:
        - "$ cargo test --lib domain"
        - "running 10 tests"
        - "test domain::subscriber_email::tests::valid_emails_are_parsed_successfully ... ok"
        - "test result: ok. 10 passed; 0 failed; finished in 0.01s"
      reveal: [0.2, 0.8, 1.5, 2.3]
      highlight: 4
      highlightAt: 2.9
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part5-stage05
)

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s05-07/$p"
  bun scripts/build-highlight.mjs  "$PROJ"
  bun scripts/build-timeline.mjs   "$PROJ"
  bun scripts/validate-timeline.mjs "$PROJ"
done

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s05-07/$p"
  # <你的 TTS> --srt "$PROJ/build/tts.srt" --fit
  bun scripts/check-tts-report.mjs "$PROJ" --report "$PROJ/build/report.json"
done

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s05-07/$p"
  bun scripts/render.mjs "$PROJ" --shards 4
  python3 <ffmpeg-skill>/scripts/sequence.py \
    --dir "$PROJ/build/frames" --pattern "frame_%05d.png" --fps 60 \
    -o "$PROJ/video.mp4"
  python3 <ffmpeg-skill>/scripts/audio.py \
    --video "$PROJ/video.mp4" --audio "$PROJ/build/timeline.wav" \
    -o "$PROJ/out.mp4"
done
```
