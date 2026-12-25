# 《Zero To Production In Rust》Stage 06：外部 HTTP 客户端、Wiremock、零停机迁移与 RAII 事务 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-06-http-client-mock-and-tx`）  
> **分片目录**：`part6a-stage06-client`、`part6b-stage06-tx`  
> **预计总时长**：约 176 秒（37 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 6A · Stage 06（上）：外部 HTTP 客户端（对照 Go `http.Client`）与 Wiremock（重难加长）

- **分支**：`stage-06-http-client-mock-and-tx`
- **预计时长**：约 100 秒（21 个段落）
- **文件准备**：从 `stage-06-http-client-mock-and-tx` 拷出 `src/email_client.rs` 到 `part6a-stage06-client/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/email_client.rs, lang: rust }

segments:
  - id: s06a_01
    text: "第六阶段是第一个重难点：把订阅升级为双重确认闭环"
    duration: 4.4
    focus: { from: 1, to: 9 }

  - id: s06a_02
    text: "否则恶意脚本能拿别人邮箱刷接口，把你的域名送进黑名单"
    duration: 4.6
    focus: { from: 10, to: 16 }

  - id: s06a_03
    text: "先看外部邮件客户端 {EmailClient}，直接对照 Go 的 {http.Client}"
    say: "先看外部邮件客户端 EmailClient，直接对照 Go 的 http Client"
    duration: 4.8
    focus: { from: 11, to: 16 }
    inline: "http_client: Client"

  - id: s06a_04
    text: "第一，跟 Go 复用同一个 {http.Client} 共享 {Transport} 连接池一样"
    say: "第一，跟 Go 复用同一个 http Client 共享 Transport 连接池一样"
    duration: 4.8
    focus: { from: 11, to: 16 }

  - id: s06a_05
    text: "这里把 {reqwest::Client} 放进结构体长期持有，避免高并发耗尽端口"
    say: "这里把 reqwest Client 放进结构体长期持有，避免高并发耗尽端口"
    duration: 4.8
    focus: { from: 11, to: 16 }

  - id: s06a_06
    text: "第二，Go 的 {http.DefaultClient} 和 {reqwest::Client::new()} 默认都没超时"
    say: "第二，Go 的 http DefaultClient 和 reqwest Client new 默认都没超时"
    duration: 5.2
    focus: { from: 20, to: 33 }
    inline: ".timeout(timeout)"

  - id: s06a_07
    text: "所以构造时必须像 Go 显式配 {Timeout} 一样强制传入 {timeout}"
    say: "所以构造时必须像 Go 显式配 Timeout 一样强制传入 timeout"
    duration: 4.8
    focus: { from: 26, to: 26 }

  - id: s06a_08
    text: "第三也是最隐蔽的坑：上游回 {500}，Go 的 {client.Do} 和 Rust 的 {send} 都不报错"
    say: "第三也是最隐蔽的坑：上游回 500，Go 的 client Do 和 Rust 的 send 都不报错"
    duration: 5.4
    focus: { from: 51, to: 62 }
    inline: ".error_for_status()?"

  - id: s06a_09
    text: "Go 要手动判 {resp.StatusCode >= 400}，Rust 则必须补上 {error_for_status()?}"
    say: "Go 要手动判 StatusCode 大于等于 400，Rust 则必须补上 error_for_status"
    duration: 5.2
    scene: terminal
    focus: { from: 58, to: 62 }
    terminal:
      lines:
        - "// Go http.Client vs Rust reqwest 三大生产共识："
        - "1. 复用客户端连接池: &http.Client{}          <-> struct EmailClient { http_client: Client }"
        - "2. 必须显式设超时:     Timeout: 10*time.Second <-> Client::builder().timeout(timeout)"
        - "3. 显式检查状态码:     if resp.StatusCode>=400 <-> .send().await?.error_for_status()?"
      reveal: [0.2, 1.0, 2.0, 3.0]
      highlight: 4
      highlightAt: 3.6

  - id: s06a_10
    text: "接下来放慢节奏，逐行拆解这个请求体 {SendEmailRequest<'a>}"
    say: "接下来放慢节奏，逐行拆解这个请求体 SendEmailRequest 生命周期 a"
    duration: 4.8
    focus: { from: 66, to: 75 }
    inline: "SendEmailRequest<'a>"

  - id: s06a_11
    text: "{#[derive(Serialize)]} 负责在编译期生成高效的 JSON 序列化代码"
    say: "derive Serialize 负责在编译期生成高效的 JSON 序列化代码"
    duration: 4.6
    focus: { from: 67, to: 68 }

  - id: s06a_12
    text: "{rename_all = \"PascalCase\"} 自动把蛇形 {html_body} 转成网关要求的 {HtmlBody}"
    say: "rename_all PascalCase 自动把蛇形 html_body 转成网关要求的 HtmlBody"
    duration: 5.2
    focus: { from: 68, to: 74 }

  - id: s06a_13
    text: "最巧妙的是五个字段全用 {&'a str} 借用切片，而不是拥有的 {String}"
    say: "最巧妙的是五个字段全用引用切片 str，而不是拥有的 String"
    duration: 5.0
    focus: { from: 69, to: 75 }

  - id: s06a_14
    text: "发信时它只是序列化一瞬间的临时壳，不需要把正文和邮箱全部堆拷贝一遍"
    duration: 5.0
    focus: { from: 44, to: 57 }

  - id: s06a_15
    text: "生命周期 {'a} 向编译器保证：这个临时壳活得绝不会比借用的原始字符串更久"
    say: "生命周期 a 向编译器保证：这个临时壳活得绝不会比借用的原始字符串更久"
    duration: 5.2
    focus: { from: 69, to: 75 }

  - id: s06a_16
    text: "再看如何测试外部 API：引入 {wiremock} 在本地随机端口起假服务器"
    say: "再看如何测试外部 API：引入 wiremock 在本地随机端口起假服务器"
    duration: 4.8
    focus: { from: 90, to: 105 }
    inline: "wiremock::Match"

  - id: s06a_17
    text: "自定义匹配器只验 5 个 {PascalCase} 键存在，不把测试和具体文案绑死"
    say: "自定义匹配器只验 5 个 PascalCase 键存在，不把测试和具体文案绑死"
    duration: 4.8
    focus: { from: 94, to: 103 }

  - id: s06a_18
    text: "测试把超时设成 {200ms}，挂上 Token 头、路径与请求体契约断言"
    say: "测试把超时设成 200 毫秒，挂上 Token 头、路径与请求体契约断言"
    duration: 4.8
    focus: { from: 119, to: 148 }

  - id: s06a_19
    text: "再分别模拟 {200} 成功与 {500} 失败，验证 {error_for_status} 生效"
    say: "再分别模拟 200 成功与 500 失败，验证 error_for_status 生效"
    duration: 4.8
    focus: { from: 168, to: 184 }

  - id: s06a_20
    text: "最后用 {set_delay} 模拟下游卡顿 3 分钟，验证客户端 200ms 果断超时"
    say: "最后用 set_delay 模拟下游卡顿 3 分钟，验证客户端 200 毫秒果断超时"
    duration: 5.0
    focus: { from: 186, to: 203 }
    inline: ".set_delay"

  - id: s06a_21
    text: "四类外部网络场景无外网毫秒级全覆盖，客户端彻底稳了"
    duration: 4.6
    scene: terminal
    focus: { from: 186, to: 203 }
    terminal:
      lines:
        - "$ cargo test --lib email_client"
        - "test email_client::tests::send_email_sends_the_expected_request ... ok"
        - "test email_client::tests::send_email_fails_if_the_server_returns_500 ... ok"
        - "test email_client::tests::send_email_times_out_if_the_server_takes_too_long ... ok"
      reveal: [0.2, 0.9, 1.6, 2.3]
      highlight: 4
      highlightAt: 2.9
```

---

## Part 6B · Stage 06（下）：零停机迁移、RAII 数据库事务与确认闭环

- **分支**：`stage-06-http-client-mock-and-tx`
- **预计时长**：约 76 秒（16 个段落）
- **文件准备**：从 `stage-06-http-client-mock-and-tx` 拷出 `src/routes/subscriptions.rs`、`src/routes/subscriptions_confirm.rs` 到 `part6b-stage06-tx/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/subscriptions.rs, lang: rust }
blocks:
  confirm: { file: ./code/subscriptions_confirm.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s06b_01
    text: "邮件发得出去了，但给存量表加非空 {status} 列不能一步到位"
    say: "邮件发得出去了，但给存量表加非空 status 列不能一步到位"
    duration: 4.8
    scene: terminal
    focus: { from: 123, to: 128 }
    terminal:
      lines:
        - "# 渐进式零停机迁移（3 个独立 migration 文件）"
        - "1. ALTER TABLE subscriptions ADD COLUMN status TEXT NULL;"
        - "2. BEGIN; UPDATE subscriptions SET status='confirmed' WHERE status IS NULL; SET NOT NULL; COMMIT;"
        - "3. CREATE TABLE subscription_tokens (subscription_token TEXT PRIMARY KEY, subscriber_id uuid REFERENCES subscriptions(id));"
      reveal: [0.2, 0.9, 1.8, 2.7]
      highlight: 3
      highlightAt: 3.3
  - id: s06b_02
    text: "先加可空列兼容老容器，再事务回填并收紧 {NOT NULL}"
    say: "先加可空列兼容老容器，再事务回填并收紧 not null"
    duration: 4.6
    focus: { from: 38, to: 43 }

  - id: s06b_03
    text: "再看注入参数：{base_url} 用 {ApplicationBaseUrl} Newtype 包装"
    say: "再看注入参数：base_url 用 ApplicationBaseUrl Newtype 包装"
    duration: 4.8
    focus: { from: 38, to: 43 }
    inline: { text: "ApplicationBaseUrl", line: 42 }

  - id: s06b_04
    text: "因为 {actix-web} 按类型索引全局数据，裸 {String} 容易互相覆盖"
    say: "因为 actix-web 按类型索引全局数据，裸 String 容易互相覆盖"
    duration: 4.8
    focus: { from: 41, to: 43 }

  - id: s06b_05
    text: "现在一次订阅要写两张表：订阅记录表和确认 Token 表"
    duration: 4.4
    focus: { from: 48, to: 64 }

  - id: s06b_06
    text: "如果写完第一张表时网络抖动，库里就会留下没 Token 的僵尸记录"
    duration: 4.8
    focus: { from: 49, to: 61 }

  - id: s06b_07
    text: "所以用 {pool.begin().await} 开启数据库事务，绑定两步写入"
    say: "所以用 pool begin await 开启数据库事务，绑定两步写入"
    duration: 4.6
    focus: { from: 48, to: 51 }
    inline: "pool.begin().await"

  - id: s06b_08
    text: "Rust 事务靠 {Drop} 实现 RAII：中途提前返回没提交就自动回滚"
    say: "Rust 事务靠 Drop 实现 RAII：中途提前返回没提交就自动回滚"
    duration: 5.0
    focus: { from: 52, to: 61 }

  - id: s06b_09
    text: "两步都成功后才 {transaction.commit()}，彻底保证 ACID 原子性"
    say: "两步都成功后才 transaction commit，彻底保证 ACID 原子性"
    duration: 4.8
    focus: { from: 62, to: 64 }
    inline: "transaction.commit().await"

  - id: s06b_10
    text: "特别注意：是先提交事务，再调用 {send_confirmation_email}"
    say: "特别注意：是先提交事务，再调用 send_confirmation_email"
    duration: 4.6
    focus: { from: 65, to: 75 }
    inline: { text: "send_confirmation_email", line: 65 }

  - id: s06b_11
    text: "绝不能把慢速外部 HTTP 请求包进数据库事务，否则会锁死连接池"
    say: "绝不能把慢速外部 HTTP 请求包进数据库事务，否则会锁死连接池"
    duration: 5.0
    focus: { from: 65, to: 75 }

  - id: s06b_12
    text: "往下看底层写入：入参从连接池换成 {&mut Transaction}"
    say: "往下看底层写入：入参从连接池换成可变 Transaction 引用"
    duration: 4.6
    focus: { from: 118, to: 135 }
    inline: { text: "Transaction<'_, Postgres>", line: 119 }

  - id: s06b_13
    text: "初始状态写死为 {pending_confirmation}，等用户点链接再转正"
    say: "初始状态写死为 pending_confirmation，等用户点链接再转正"
    duration: 4.6
    focus: { from: 123, to: 134 }
    inline: "'pending_confirmation'"

  - id: s06b_14
    text: "切到确认端点 {confirm}：收到查询参数后先按 Token 反查用户"
    say: "切到确认端点 confirm：收到查询参数后先按 Token 反查用户"
    duration: 4.8
    scene: card
    card: { block: confirm, focus: { from: 14, to: 28 } }

  - id: s06b_15
    text: "查不到直接回 {401}，查到就把状态更新为 {confirmed}"
    duration: 4.4
    scene: card
    card: { block: confirm, focus: { from: 19, to: 40 } }

  - id: s06b_16
    text: "但你看满屏重复的 {is_err()} 返回 500，根因全吞了——下阶段彻底治理"
    say: "但你看满屏重复的 is_err 返回 500，根因全吞了，下阶段彻底治理"
    duration: 5.2
    focus: { from: 49, to: 76 }
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part6a-stage06-client
  part6b-stage06-tx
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

python3 <ffmpeg-skill>/scripts/join.py --copy \
  ../projects/zero2prod-s05-07/part6a-stage06-client/out.mp4 \
  ../projects/zero2prod-s05-07/part6b-stage06-tx/out.mp4 \
  -o ../projects/zero2prod-s05-07/zero2prod-stage06.mp4
```
