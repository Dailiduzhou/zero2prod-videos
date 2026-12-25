# 《Zero To Production In Rust》Stage 08：时序攻击、Argon2id/PHC 密码学与阻塞隔离 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-08-password-and-basic-auth`）  
> **分片目录**：`part8-stage08-auth`  
> **预计总时长**：约 115 秒（24 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 8 · Stage 08：时序攻击、Argon2id/PHC 密码学与阻塞隔离（深度加长版）

- **分支**：`stage-08-password-and-basic-auth`
- **预计时长**：约 115 秒（24 个段落）
- **文件准备**：从 `stage-08-password-and-basic-auth` 拷出 `src/authentication/password.rs`、`src/telemetry.rs`、`src/routes/newsletters.rs` 到 `part8-stage08-auth/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/password.rs, lang: rust }
blocks:
  telemetry: { file: ./code/telemetry.rs, lang: rust }
  newsletters: { file: ./code/newsletters.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s08_01
    text: "第八阶段给群发接口上锁，先看密码校验里最隐蔽的「时序攻击」"
    duration: 4.8
    focus: { from: 49, to: 66 }

  - id: s08_02
    text: "举个真实攻击例子：黑客想猜系统里有没有 {root}、{alice} 或 {admin}"
    say: "举个真实攻击例子：黑客想猜系统里有没有 root、alice 或 admin"
    duration: 5.0
    scene: terminal
    focus: { from: 49, to: 66 }
    terminal:
      lines:
        - "# 若查不到用户就提前返回 401（存在时序侧信道）："
        - "POST /newsletters (user=root)  -> 401 in  2ms  # 查库即返回，用户不存在！"
        - "POST /newsletters (user=alice) -> 401 in  2ms  # 查库即返回，用户不存在！"
        - "POST /newsletters (user=admin) -> 401 in 82ms  # 跑了密码哈希，admin 真实存在！"
      reveal: [0.2, 1.0, 1.9, 2.9]
      highlight: 4
      highlightAt: 3.5

  - id: s08_03
    text: "仅凭 2 毫秒和 82 毫秒的耗时差，攻击者不用破密码就能枚举全站账号"
    duration: 5.0
    focus: { from: 53, to: 66 }
    inline: { text: "expected_password_hash", line: 54 }

  - id: s08_04
    text: "所以开头先备好一条假的 {Dummy Hash}：哪怕查不到用户，也照样算满一遍"
    say: "所以开头先备好一条假的 Dummy Hash：哪怕查不到用户，也照样算满一遍"
    duration: 5.2
    focus: { from: 53, to: 66 }

  - id: s08_05
    text: "算完后再检查 {user_id}，把两条路径的响应耗时彻底拉平"
    say: "算完后再检查 user_id，把两条路径的响应耗时彻底拉平"
    duration: 4.6
    focus: { from: 68, to: 77 }
    inline: "Unknown username."

  - id: s08_06
    text: "接着聊密码存库：为什么不能用 AES 对称加密，也不能用 MD5 或 SHA-256？"
    say: "接着聊密码存库：为什么不能用 AES 对称加密，也不能用 MD5 或 SHA 二五六？"
    duration: 6.5
    focus: { from: 54, to: 59 }

  - id: s08_07
    text: "AES 是可逆的，一旦拖库加密钥泄露，全体用户明文密码瞬间裸奔"
    say: "AES 是可逆的，一旦拖库加密钥泄露，全体用户明文密码瞬间裸奔"
    duration: 5.0
    focus: { from: 54, to: 59 }

  - id: s08_08
    text: "而 MD5 和 SHA-256 的设计目标是「算得越快越好」，恰恰是密码存储大敌"
    say: "而 MD5 和 SHA 二五六的设计目标是算得越快越好，恰恰是密码存储大敌"
    duration: 5.2
    focus: { from: 54, to: 59 }

  - id: s08_09
    text: "现代 GPU 每秒能算几十亿次 SHA-256，不加随机盐还能直接撞彩虹表"
    say: "现代 GPU 每秒能算几十亿次 SHA 二五六，不加随机盐还能直接撞彩虹表"
    duration: 5.2
    focus: { from: 54, to: 59 }

  - id: s08_10
    text: "密码哈希需要刻意变慢——我们选用密码哈希竞赛冠军算法 {Argon2id}"
    say: "密码哈希需要刻意变慢，我们选用密码哈希竞赛冠军算法 Argon 二 ID"
    duration: 5.0
    focus: { from: 54, to: 59 }
    inline: "$argon2id$v=19$m=15000,t=2,p=1$"

  - id: s08_11
    text: "它最核心的特性是「内存密集 Memory-hard」：算一次必须吃掉几十 MB 内存"
    say: "它最核心的特性是内存密集 Memory hard：算一次必须吃掉几十兆内存"
    duration: 5.2
    focus: { from: 55, to: 57 }

  - id: s08_12
    text: "GPU 虽有几千个核心，但受显存带宽和容量卡脖子，无法大规模并行暴力破解"
    say: "GPU 虽有几千个核心，但受显存带宽和容量卡脖子，无法大规模并行暴力破解"
    duration: 5.4
    focus: { from: 55, to: 57 }

  - id: s08_13
    text: "而这串美元符号分隔的文本叫 {PHC} 格式：一套自描述的密码哈希标准"
    say: "而这串美元符号分隔的文本叫 PHC 格式：一套自描述的密码哈希标准"
    duration: 5.0
    scene: terminal
    focus: { from: 54, to: 59 }
    terminal:
      lines:
        - "$argon2id$v=19$m=15000,t=2,p=1$<random_salt>$<hash_output>"
        - "  ├─ argon2id / v=19 : 算法变体与版本号"
        - "  ├─ m=15000,t=2,p=1 : 内存 15MB、迭代 2 轮、并行度 1"
        - "  └─ salt + hash     : 每人独立随机盐与摘要，未来调参无缝兼容旧密码"
      reveal: [0.2, 1.0, 2.0, 3.0]
      highlight: 3
      highlightAt: 3.6

  - id: s08_14
    text: "但也因为 Argon2 刻意耗时几十毫秒，绝不能直接跑在 Tokio 异步线程里"
    say: "但也因为 Argon 二 刻意耗时几十毫秒，绝不能直接跑在 Tokio 异步线程里"
    duration: 5.0
    focus: { from: 68, to: 73 }
    inline: { text: "spawn_blocking_with_tracing", line: 69 }

  - id: s08_15
    text: "异步工作线程数量有限，一旦被 CPU 计算霸占，其他并发请求全会排队雪崩"
    say: "异步工作线程数量有限，一旦被 CPU 计算霸占，其他并发请求全会排队雪崩"
    duration: 6.5
    focus: { from: 68, to: 73 }

  - id: s08_16
    text: "所以卸荷到阻塞线程池；但直接调 {spawn_blocking} 会弄丢 {tracing Span}"
    say: "所以卸荷到阻塞线程池；但直接调 spawn_blocking 会弄丢 tracing Span"
    duration: 5.0
    scene: card
    card: { block: telemetry, focus: { from: 36, to: 46 } }

  - id: s08_17
    text: "切线程前先捕获 {Span::current()}，进闭包用 {in_scope} 恢复，链路不断"
    say: "切线程前先捕获 Span current，进闭包用 in_scope 恢复，链路不断"
    duration: 5.0
    scene: card
    card: { block: telemetry, focus: { from: 43, to: 46 } }

  - id: s08_18
    text: "回到校验函数：解析 {PHC} 字符串，交给 {Argon2} 完成恒定时间比对"
    say: "回到校验函数：解析 PHC 字符串，交给 Argon 二 完成恒定时间比对"
    duration: 5.0
    focus: { from: 84, to: 98 }
    inline: "Argon2::default()"

  - id: s08_19
    text: "切到群发接口：从 {Authorization} 头解码 {Basic} 凭据"
    say: "切到群发接口：从 Authorization 头解码 Basic 凭据"
    duration: 4.6
    scene: card
    card: { block: newsletters, focus: { from: 117, to: 131 } }

  - id: s08_20
    text: "拆分账号密码必须用 {splitn(2, ':')}，防止密码本身带冒号被误切"
    say: "拆分账号密码必须用 splitn 二 冒号，防止密码本身带冒号被误切"
    duration: 5.0
    scene: card
    card: { block: newsletters, focus: { from: 132, to: 147 } }

  - id: s08_21
    text: "鉴权失败覆写 {error_response}，返回 {401} 并附带 {WWW-Authenticate}"
    say: "鉴权失败覆写 error_response，返回 401 并附带 WWW Authenticate"
    duration: 5.0
    scene: card
    card: { block: newsletters, focus: { from: 47, to: 63 } }

  - id: s08_22
    text: "校验通过后，把 {username} 和 {user_id} 补录进当前请求 Span"
    say: "校验通过后，把 username 和 user_id 补录进当前请求 Span"
    duration: 4.8
    scene: card
    card: { block: newsletters, focus: { from: 78, to: 88 } }

  - id: s08_23
    text: "Basic Auth 适合脚本调用，下阶段切入 Redis Session 保护管理后台"
    say: "Basic Auth 适合脚本调用，下阶段切入 Redis Session 保护管理后台"
    duration: 4.8
    scene: terminal
    focus: { from: 49, to: 78 }
    terminal:
      lines:
        - "$ cargo test newsletter"
        - "test newsletter::requests_missing_authorization_are_rejected ... ok"
        - "test newsletter::non_existing_user_is_rejected ... ok"
        - "test newsletter::invalid_password_is_rejected ... ok"
      reveal: [0.2, 0.9, 1.6, 2.3]
      highlight: 3
      highlightAt: 2.9
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part8-stage08-auth
)

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s08-10/$p"
  bun scripts/build-highlight.mjs  "$PROJ"
  bun scripts/build-timeline.mjs   "$PROJ"
  bun scripts/validate-timeline.mjs "$PROJ"
done

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s08-10/$p"
  # <你的 TTS> --srt "$PROJ/build/tts.srt" --fit
  bun scripts/check-tts-report.mjs "$PROJ" --report "$PROJ/build/report.json"
done

for p in "${PARTS[@]}"; do
  PROJ="../projects/zero2prod-s08-10/$p"
  bun scripts/render.mjs "$PROJ" --shards 4
  python3 <ffmpeg-skill>/scripts/sequence.py \
    --dir "$PROJ/build/frames" --pattern "frame_%05d.png" --fps 60 \
    -o "$PROJ/video.mp4"
  python3 <ffmpeg-skill>/scripts/audio.py \
    --video "$PROJ/video.mp4" --audio "$PROJ/build/timeline.wav" \
    -o "$PROJ/out.mp4"
done
```
