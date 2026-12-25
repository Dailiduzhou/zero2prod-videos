# 《Zero To Production In Rust》Stage 09：Redis Session、中间件拆解、`ReqData` 与 `from_fn` 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-09-redis-session-and-middleware`）  
> **分片目录**：`part9-stage09-session`  
> **预计总时长**：约 116 秒（24 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 9 · Stage 09：Redis Session、中间件拆解、`ReqData` 与 `from_fn`（深度加长版）

- **分支**：`stage-09-redis-session-and-middleware`
- **预计时长**：约 116 秒（24 个段落）
- **文件准备**：从 `stage-09-redis-session-and-middleware` 拷出 `src/authentication/middleware.rs`、`src/session_state.rs`、`src/routes/login/post.rs`、`src/routes/admin/dashboard.rs`、`src/startup.rs` 到 `part9-stage09-session/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/middleware.rs, lang: rust }
blocks:
  session: { file: ./code/session_state.rs, lang: rust }
  login: { file: ./code/login_post.rs, lang: rust }
  dashboard: { file: ./code/dashboard.rs, lang: rust }
  startup: { file: ./code/startup.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s09_01
    text: "第九阶段接入 Redis 7，把后台升级为完整的浏览器会话与鉴权中间件"
    say: "第九阶段接入 Redis 七，把后台升级为完整的浏览器会话与鉴权中间件"
    duration: 4.8
    focus: { from: 1, to: 11 }

  - id: s09_02
    text: "先看会话存储：把登录态外置到 Redis，多副本不掉线且支持毫秒级踢人"
    say: "先看会话存储：把登录态外置到 Redis，多副本不掉线且支持毫秒级踢人"
    duration: 5.0
    scene: card
    card: { block: startup, focus: { from: 90, to: 102 } }

  - id: s09_03
    text: "同时用 {HMAC} 密钥签名 {CookieMessageStore}，实现一次性防篡改 Flash 提示"
    say: "同时用 HMAC 密钥签名 CookieMessageStore，实现一次性防篡改 Flash 提示"
    duration: 5.0
    scene: card
    card: { block: startup, focus: { from: 90, to: 97 } }

  - id: s09_04
    text: "为避免到处手写裸字符串 Key，用 {TypedSession} 封装成强类型提取器"
    say: "为避免到处手写裸字符串 Key，用 TypedSession 封装成强类型提取器"
    duration: 4.8
    scene: card
    card: { block: session, focus: { from: 11, to: 25 } }
  - id: s09_05
    text: "登录成功后立刻调 {session.renew()} 换发新 ID，防御会话固定攻击"
    say: "登录成功后立刻调 session renew 换发新 ID，防御会话固定攻击"
    duration: 4.8
    scene: card
    card: { block: login, focus: { from: 34, to: 44 } }

  - id: s09_06
    text: "校验失败则写一条错误 {FlashMessage}，再 {303} 重定向回登录页"
    say: "校验失败则写一条错误 FlashMessage，再 303 重定向回登录页"
    duration: 4.6
    scene: card
    card: { block: login, focus: { from: 55, to: 61 } }

  - id: s09_07
    text: "回到主代码，重点拆解鉴权中间件里的 {UserId} 与 {reject_anonymous_users}"
    say: "回到主代码，重点拆解鉴权中间件里的 UserId 与 reject_anonymous_users"
    duration: 5.0
    focus: { from: 13, to: 29 }
    inline: "UserId(Uuid)"

  - id: s09_08
    text: "为什么不直接往请求上下文塞裸 {Uuid}，而要专门包一层 {UserId}？"
    say: "为什么不直接往请求上下文塞裸 Uuid，而要专门包一层 UserId？"
    duration: 4.8
    focus: { from: 14, to: 16 }

  - id: s09_09
    text: "因为扩展表按类型索引，用专属 Newtype 既防冲突，又能区分业务语义"
    duration: 4.8
    focus: { from: 14, to: 21 }

  - id: s09_10
    text: "它派生 {Copy} 方便按值传递，实现 {Display} 方便打日志"
    say: "它派生 Copy 方便按值传递，实现 Display 方便打日志"
    duration: 4.6
    focus: { from: 14, to: 21 }

  - id: s09_11
    text: "再实现 {Deref<Target = Uuid>}，下游只需写 {*user_id} 就能直接解出内部 Uuid"
    say: "再实现 Deref Target 等于 Uuid，下游只需写星号 user_id 就能直接解出内部 Uuid"
    duration: 5.2
    focus: { from: 23, to: 29 }
    inline: "impl Deref for UserId"

  - id: s09_12
    text: "接着逐段拆解中间件 {reject_anonymous_users} 的构成"
    say: "接着逐段拆解中间件 reject_anonymous_users 的构成"
    duration: 4.4
    focus: { from: 31, to: 35 }
    inline: "reject_anonymous_users"

  - id: s09_13
    text: "签名非常简洁：收一个可变请求 {ServiceRequest} 和代表下一跳的 {Next}"
    say: "签名非常简洁：收一个可变请求 ServiceRequest 和代表下一跳的 Next"
    duration: 4.8
    focus: { from: 32, to: 35 }

  - id: s09_14
    text: "第一步用 {parts_mut()} 拆出请求头与载荷，手动调用 {TypedSession::from_request}"
    say: "第一步用 parts_mut 拆出请求头与载荷，手动调用 TypedSession from_request"
    duration: 5.2
    focus: { from: 36, to: 39 }

  - id: s09_15
    text: "第二步查 Redis 会话：如果 Redis 挂了，{map_err(e500)?} 直接报 500"
    say: "第二步查 Redis 会话：如果 Redis 挂了，map_err e500 直接报 500"
    duration: 4.8
    focus: { from: 41, to: 41 }

  - id: s09_16a
    text: "如果查到 {Some(user_id)}，把它包成 {UserId}"
    say: "如果查到 Some user_id，把它包成 UserId"
    duration: 2.8
    focus: { from: 42, to: 46 }

  - id: s09_16b
    text: "塞进 {req.extensions_mut()}，再调 {next.call}"
    say: "塞进 req extensions_mut，再调 next call"
    duration: 2.8
    focus: { from: 42, to: 46 }
    inline: "req.extensions_mut().insert"

  - id: s09_17
    text: "如果查不到，返回 {InternalError::from_response}：浏览器收到 {303}，日志留住原因"
    say: "如果查不到，返回 InternalError from_response：浏览器收到 303，日志留住原因"
    duration: 5.2
    focus: { from: 47, to: 52 }
    inline: { text: "see_other", line: 48 }

  - id: s09_18
    text: "下游路由怎么消费它？看 {admin_dashboard}：参数直接声明 {web::ReqData<UserId>}"
    say: "下游路由怎么消费它？看 admin_dashboard：参数直接声明 web ReqData UserId"
    duration: 5.2
    scene: card
    card: { block: dashboard, focus: { from: 11, to: 17 } }

  - id: s09_19
    text: "一行 {into_inner()} 加 {*user_id} 直接查库，比 Go 的运行时断言安全得多"
    say: "一行 into_inner 加星号 user_id 直接查库，比 Go 的运行时断言安全得多"
    duration: 5.0
    scene: card
    card: { block: dashboard, focus: { from: 15, to: 17 } }

  - id: s09_20
    text: "最后多停留一会儿，看 {startup.rs} 里怎么用 {from_fn} 挂上这个中间件"
    say: "最后多停留一会儿，看 startup.rs 里怎么用 from_fn 挂上这个中间件"
    duration: 4.8
    scene: card
    card: { block: startup, focus: { from: 95, to: 115 } }

  - id: s09_21
    text: "早期 {actix-web} 写中间件要手写 {Transform} 和 {Service} 两套复杂 Trait"
    say: "早期 actix-web 写中间件要手写 Transform 和 Service 两套复杂 Trait"
    duration: 5.0
    scene: card
    card: { block: startup, focus: { from: 104, to: 114 } }

  - id: s09_22
    text: "有了 {from_fn}，普通异步函数直接变身中间件，像 Go Gin 的 {r.Group} 一样清爽"
    say: "有了 from_fn，普通异步函数直接变身中间件，像 Go Gin 的 r dot Group 一样清爽"
    duration: 5.2
    scene: card
    card: { block: startup, focus: { from: 106, to: 114 } }

  - id: s09_23
    text: "外层日志与 Session 先跑完，进 {/admin} 作用域统一拦截，新增路由绝不漏鉴权"
    say: "外层日志与 Session 先跑完，进 admin 作用域统一拦截，新增路由绝不漏鉴权"
    duration: 5.2
    scene: card
    card: { block: startup, focus: { from: 97, to: 114 } }

  - id: s09_24
    text: "起 Postgres 加 Redis，登录、改密、登出与越权拦截测试全绿通过"
    say: "起 Postgres 加 Redis，登录、改密、登出与越权拦截测试全绿通过"
    duration: 4.8
    scene: terminal
    focus: { from: 32, to: 53 }
    terminal:
      lines:
        - "$ docker compose up -d && cargo test"
        - "test login::an_error_flash_message_is_set_on_failure ... ok"
        - "test admin_dashboard::you_must_be_logged_in_to_access_the_admin_dashboard ... ok"
        - "test change_password::changing_password_works ... ok"
      reveal: [0.2, 0.9, 1.6, 2.3]
      highlight: 3
      highlightAt: 2.9
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part9-stage09-session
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
