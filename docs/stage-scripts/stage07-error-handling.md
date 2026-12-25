# 《Zero To Production In Rust》Stage 07：`thiserror` + `anyhow` 错误链与初版群发接口 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-07-error-handling`）  
> **分片目录**：`part7a-stage07-errors`、`part7b-stage07-newsletter`  
> **预计总时长**：约 148 秒（32 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 7A · Stage 07（上）：`thiserror` + `anyhow` 错误链与故障注入

- **分支**：`stage-07-error-handling`
- **预计时长**：约 88 秒（19 个段落）
- **文件准备**：从 `stage-07-error-handling` 拷出 `src/routes/subscriptions.rs`、`tests/api/subscriptions.rs` 到 `part7a-stage07-errors/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/subscriptions.rs, lang: rust }
blocks:
  sub_test: { file: ./code/subscriptions_test.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s07a_01
    text: "第七阶段是另一大重难点：搭建生产级 Rust 错误处理体系"
    duration: 4.6
    focus: { from: 31, to: 42 }

  - id: s07a_02
    text: "错误有两类受众：客户端要安全状态码，运维排障要完整根因链"
    duration: 4.8
    focus: { from: 31, to: 35 }

  - id: s07a_03
    text: "先用 {thiserror} 定义强类型错误枚举，决定不同分支怎么处理"
    say: "先用 thiserror 定义强类型错误枚举，决定不同分支怎么处理"
    duration: 4.8
    focus: { from: 35, to: 42 }
    inline: "thiserror::Error"

  - id: s07a_04
    text: "{ValidationError} 对应输入不合法，而未知系统故障统一装进 {anyhow}"
    say: "ValidationError 对应输入不合法，而未知系统故障统一装进 anyhow"
    duration: 5.0
    focus: { from: 37, to: 42 }
    inline: "#[error(transparent)]"

  - id: s07a_05
    text: "{transparent} 直接透传底层文案，同时完整保留整条错误原因链"
    say: "transparent 直接透传底层文案，同时完整保留整条错误原因链"
    duration: 4.8
    focus: { from: 39, to: 42 }

  - id: s07a_06
    text: "再覆写 {Debug}，把日志输出统一交给 {error_chain_fmt}"
    say: "再覆写 Debug，把日志输出统一交给 error_chain_fmt"
    duration: 4.6
    focus: { from: 44, to: 49 }
    inline: { text: "error_chain_fmt(self, f)", line: 47 }

  - id: s07a_07
    text: "并实现 {ResponseError}，在编译期用 {match} 精确映射 {400} 和 {500}"
    say: "并实现 ResponseError，在编译期用 match 精确映射 400 和 500"
    duration: 4.8
    focus: { from: 51, to: 58 }
    inline: { text: "ResponseError", line: 51 }

  - id: s07a_08
    text: "效果立竿见影：路由签名升级为 {Result<HttpResponse, SubscribeError>}"
    say: "效果立竿见影：路由签名升级为 Result HttpResponse SubscribeError"
    duration: 5.0
    focus: { from: 69, to: 75 }
    inline: "Result<HttpResponse, SubscribeError>"

  - id: s07a_09
    text: "原来满屏的 {if is_err()} 全消失了，主干逻辑一路 {?} 写到底"
    say: "原来满屏的 if is_err 全消失了，主干逻辑一路问号写到底"
    duration: 4.8
    focus:
      - { at: 0.0, from: 75, to: 82 }
      - { at: 1.4, from: 75, to: 99 }

  - id: s07a_10
    text: "每一步用 {.context()} 附加上下文，类似 Go 的 {fmt.Errorf %w}"
    say: "每一步用 dot context 附加上下文，类似 Go 的 fmt Errorf 包装"
    duration: 5.0
    focus: { from: 76, to: 90 }
    inline: { text: ".context(", line: 79 }

  - id: s07a_11
    text: "往下滑动揭秘底层：{thiserror} 并没有施展什么黑魔法"
    say: "往下滑动揭秘底层：thiserror 并没有施展什么黑魔法"
    duration: 4.4
    focus: { from: 180, to: 187 }

  - id: s07a_12
    text: "这里特意手写了 {StoreTokenError}，实现 {Error::source()}"
    say: "这里特意手写了 StoreTokenError，实现 Error source"
    duration: 4.6
    focus: { from: 181, to: 187 }
    inline: "fn source(&self)"

  - id: s07a_13
    text: "返回 {Some(&self.0)}，把底层 {sqlx::Error} 挂成它的上一级原因"
    say: "返回 Some self dot 0，把底层 sqlx Error 挂成它的上一级原因"
    duration: 4.8
    focus: { from: 181, to: 187 }
  - id: s07a_14
    text: "再看 {error_chain_fmt}：不过是一个顺着 {source()} 爬链表的循环"
    say: "再看 error_chain_fmt：不过是一个顺着 source 爬链表的循环"
    duration: 4.8
    focus: { from: 205, to: 216 }
    inline: "while let Some(cause) = current"

  - id: s07a_15
    text: "逐层打印 {Caused by:}，把业务语境和数据库原错全部串成一串"
    say: "逐层打印 Caused by，把业务语境和数据库原错全部串成一串"
    duration: 4.8
    focus: { from: 209, to: 215 }

  - id: s07a_16
    text: "只测正常路径永远验不到错误链，这里引入数据库故障注入测试"
    duration: 4.8
    scene: card
    card: { block: sub_test, focus: { from: 46, to: 55 } }

  - id: s07a_17
    text: "在当前测试专属临时库里直接 {DROP COLUMN email}，人为制造灾难"
    say: "在当前测试专属临时库里直接 drop column email，人为制造灾难"
    duration: 4.8
    scene: card
    card: { block: sub_test, focus: { from: 49, to: 55 } }

  - id: s07a_18
    text: "用 {TEST_LOG=true} 跑一遍，JSON 日志里的 {Caused by} 链清晰可见"
    say: "用 TEST_LOG 等于 true 跑一遍，JSON 日志里的 Caused by 链清晰可见"
    duration: 5.2
    scene: terminal
    focus: { from: 205, to: 216 }
    terminal:
      lines:
        - "$ TEST_LOG=true cargo test subscribe_fails_if_there_is_a_fatal_database_error -- --nocapture"
        - "error.cause_chain: Failed to insert new subscriber in the database."
        - "  Caused by: error returned from database: column \"email\" of relation \"subscriptions\" does not exist"
        - "HTTP response to client: 500 Internal Server Error (zero SQL leaked)"
      reveal: [0.2, 1.0, 2.0, 3.0]
      highlight: 3
      highlightAt: 3.6

  - id: s07a_19
    text: "客户端只看到安全 500，运维日志精确到哪张表少了哪一列"
    duration: 4.6
    focus: { from: 51, to: 58 }
```

---

## Part 7B · Stage 07（下）：初版群发接口与作用域 Mock（`mount_as_scoped`）

- **分支**：`stage-07-error-handling`
- **预计时长**：约 60 秒（13 个段落）
- **文件准备**：从 `stage-07-error-handling` 拷出 `src/routes/newsletters.rs`、`tests/api/newsletter.rs` 到 `part7b-stage07-newsletter/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/newsletters.rs, lang: rust }
blocks:
  nl_test: { file: ./code/newsletter_test.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s07b_01
    text: "有了错误处理底座，马上推进第二条用户故事：群发 {POST /newsletters}"
    say: "有了错误处理底座，马上推进第二条用户故事：群发 POST newsletters"
    duration: 4.8
    focus: { from: 15, to: 33 }
    inline: { text: "PublishError", line: 30 }

  - id: s07b_02
    text: "接收 JSON 标题与 HTML/纯文本双正文，先查全部已确认订阅者"
    say: "接收 JSON 标题与 HTML 纯文本双正文，先查全部已确认订阅者"
    duration: 4.6
    focus: { from: 55, to: 61 }

  - id: s07b_03
    text: "注意查询返回了双层 {Result}：外层管查库，内层管单条邮箱解析"
    say: "注意查询返回了双层 Result：外层管查库，内层管单条邮箱解析"
    duration: 4.8
    focus: { from: 90, to: 109 }
    inline: "Vec<Result<ConfirmedSubscriber, anyhow::Error>>"

  - id: s07b_04
    text: "逐条发信时用 {with_context} 惰性拼错误，只有出错才分配字符串"
    say: "逐条发信时用 with_context 惰性拼错误，只有出错才分配字符串"
    duration: 4.8
    focus: { from: 63, to: 75 }
    inline: ".with_context"

  - id: s07b_05
    text: "如果库里混进了历史脏邮箱，绝不能让这一条拖垮整批群发"
    duration: 4.6
    focus: { from: 76, to: 83 }

  - id: s07b_06
    text: "而是用 {tracing::warn!} 打出 {error.cause_chain} 后安全跳过"
    say: "而是用 tracing warn 打出 error cause chain 后安全跳过"
    duration: 4.6
    focus: { from: 77, to: 82 }
    inline: "error.cause_chain = ?error"

  - id: s07b_07
    text: "再看群发集成测试里的精妙技巧：如何隔离前置准备的 Mock？"
    say: "再看群发集成测试里的精妙技巧：如何隔离前置准备的 Mock？"
    duration: 4.6
    scene: card
    card: { block: nl_test, focus: { from: 7, to: 18 } }

  - id: s07b_08
    text: "造测试用户时本身会发一封确认邮件，普通 {mount} 会一直残留"
    say: "造测试用户时本身会发一封确认邮件，普通 mount 会一直残留"
    duration: 4.8
    scene: card
    card: { block: nl_test, focus: { from: 86, to: 98 } }

  - id: s07b_09
    text: "用 {mount_as_scoped} 返回守卫 {_mock_guard}，辅助函数结束自动卸载"
    say: "用 mount_as_scoped 返回守卫 mock_guard，辅助函数结束自动卸载"
    duration: 5.0
    scene: card
    card: { block: nl_test, focus: { from: 90, to: 97 } }

  - id: s07b_10
    text: "于是外层才能精准断言：未确认发 {0} 封、已确认发 {1} 封"
    duration: 4.6
    scene: card
    card: { block: nl_test, focus: { from: 31, to: 42 } }

  - id: s07b_11
    text: "但初版群发故意留了两颗雷：第一，裸奔无鉴权，谁都能调用"
    duration: 4.6
    focus: { from: 54, to: 60 }

  - id: s07b_12
    text: "第二，同步循环发信不幂等，发到一半超时重试就会重复骚扰"
    duration: 4.8
    focus: { from: 61, to: 75 }

  - id: s07b_13
    text: "它们正是 Stage 08 到 10 认证、Session 与幂等 Worker 要攻克的硬骨头"
    say: "它们正是 Stage 08 到 10 认证、Session 与幂等 Worker 要攻克的硬骨头"
    duration: 5.0
    focus: { from: 1, to: 5 }
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part7a-stage07-errors
  part7b-stage07-newsletter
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
  ../projects/zero2prod-s05-07/part7a-stage07-errors/out.mp4 \
  ../projects/zero2prod-s05-07/part7b-stage07-newsletter/out.mp4 \
  -o ../projects/zero2prod-s05-07/zero2prod-stage07.mp4
```
