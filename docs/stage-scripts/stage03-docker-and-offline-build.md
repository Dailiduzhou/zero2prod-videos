# 《Zero To Production In Rust》Stage 03：`Secret` 防呆、12-Factor 配置与 Docker 分层缓存 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-03-docker-and-offline-build`）  
> **分片目录**：`part3-stage03`  
> **预计总时长**：约 112 秒（23 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 3 · Stage 03：`Secret` 防呆、12-Factor 配置与 Docker 分层缓存（重难加长）

- **分支**：`stage-03-docker-and-offline-build`
- **预计时长**：约 112 秒（23 个段落）
- **文件准备**：从 `stage-03-docker-and-offline-build` 拷出 `src/configuration.rs` 到 `part3-stage03/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/configuration.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s03_01
    text: "第三阶段趁早容器化，因为部署会反过来塑造配置与构建架构"
    duration: 4.6
    focus: { from: 1, to: 8 }

  - id: s03_02
    text: "在 Docker 里编译，第一个坑就是 {sqlx::query!} 连不上宿主机数据库"
    say: "在 Docker 里编译，第一个坑就是 sqlx query 宏连不上宿主机数据库"
    duration: 4.8
    scene: terminal
    focus: { from: 1, to: 8 }
    terminal:
      lines:
        - "$ cargo sqlx prepare --workspace -- --all-targets"
        - "query data written to `.sqlx/` in the current directory"
        - "$ ENV SQLX_OFFLINE=true  # Dockerfile 读取离线快照校验 SQL"
      reveal: [0.2, 1.1, 2.0]
      highlight: 3
      highlightAt: 2.7

  - id: s03_03
    text: "再看配置反序列化：环境变量读出来全都是字符串"
    duration: 4.2
    focus: { from: 18, to: 24 }

  - id: s03_04
    text: "所以端口号用 {serde-aux} 兼容数字和字符串两种形式"
    say: "所以端口号用 serde-aux 兼容数字和字符串两种形式"
    duration: 4.6
    focus: { from: 20, to: 22 }
    inline: { text: "deserialize_number_from_string", line: 21 }
  - id: s03_05
    text: "重点看数据库密码：为什么绝不能直接用普通 {String}？"
    say: "重点看数据库密码：为什么绝不能直接用普通 String？"
    duration: 4.6
    focus: { from: 27, to: 37 }
    inline: "Secret<String>"

  - id: s03_06
    text: "线上排障常把配置结构体打进日志，或在 panic 时打印上下文"
    say: "线上排障常把配置结构体打进日志，或在 panic 时打印上下文"
    duration: 4.8
    focus: { from: 30, to: 31 }

  - id: s03_07
    text: "只要字段是裸 {String}，一个不留神明文密码就会刷进 ELK 和告警群"
    say: "只要字段是裸 String，一个不留神明文密码就会刷进 ELK 和告警群"
    duration: 5.0
    focus: { from: 30, to: 31 }

  - id: s03_08
    text: "包进 {Secret<String>} 后，它的 {Debug} 永远只打印 {[REDACTED]}"
    say: "包进 Secret String 后，它的 Debug 永远只打印 REDACTED 脱敏占位"
    duration: 5.0
    focus: { from: 30, to: 31 }

  - id: s03_09
    text: "只有真正建连时，才必须显式调用 {expose_secret()} 取出明文"
    say: "只有真正建连时，才必须显式调用 expose_secret 取出明文"
    duration: 4.8
    focus: { from: 41, to: 53 }
    inline: "expose_secret()"

  - id: s03_10
    text: "不仅用类型系统防手误，Code Review 时一搜 {expose_secret} 就能审计所有明文点"
    say: "不仅用类型系统防手误，Code Review 时一搜 expose_secret 就能审计所有明文点"
    duration: 5.4
    focus: { from: 47, to: 52 }

  - id: s03_11
    text: "同时按 {require_ssl} 区分环境，本地优先加密、生产强制 TLS"
    say: "同时按 require_ssl 区分环境，本地优先加密、生产强制 TLS"
    duration: 4.6
    focus: { from: 42, to: 46 }

  - id: s03_12
    text: "接下来放慢节奏，逐行拆解 {get_configuration} 的分层加载流程"
    say: "接下来放慢节奏，逐行拆解 get_configuration 的分层加载流程"
    duration: 4.8
    focus: { from: 65, to: 68 }

  - id: s03_13
    text: "第一步先定位当前工作目录下的 {configuration} 文件夹"
    say: "第一步先定位当前工作目录下的 configuration 文件夹"
    duration: 4.4
    focus: { from: 66, to: 67 }

  - id: s03_14
    text: "第二步读取 {APP_ENVIRONMENT}，未设置时默认按 {local} 本地环境启动"
    say: "第二步读取 APP_ENVIRONMENT，未设置时默认按 local 本地环境启动"
    duration: 5.0
    focus: { from: 69, to: 74 }

  - id: s03_15
    text: "并通过 {TryFrom} 转成强类型 {Environment} 枚举，非法环境名启动即报错"
    say: "并通过 TryFrom 转成强类型 Environment 枚举，非法环境名启动即报错"
    duration: 5.0
    focus: { from: 94, to: 122 }

  - id: s03_16
    text: "第三步按顺序叠加三层配置源：先加载所有环境共享的 {base.yaml}"
    say: "第三步按顺序叠加三层配置源：先加载所有环境共享的 base yaml"
    duration: 5.0
    focus: { from: 76, to: 80 }

  - id: s03_17
    text: "再叠加 {local.yaml} 或 {production.yaml}，比如容器内必须监听 {0.0.0.0}"
    say: "再叠加 local yaml 或 production yaml，比如容器内必须监听 0 点 0 点 0 点 0"
    duration: 5.2
    focus: { from: 80, to: 82 }

  - id: s03_18
    text: "最后叠加 {APP_} 前缀环境变量，用双下划线 {__} 表示嵌套层级"
    say: "最后叠加 APP 下划线前缀环境变量，用双下划线表示嵌套层级"
    duration: 5.0
    focus: { from: 83, to: 88 }
    inline: "with_prefix"

  - id: s03_19
    text: "例如传入 {APP_APPLICATION__PORT=9000}，无需重编镜像几秒就能覆盖端口"
    say: "例如传入 APP_APPLICATION 双下划线 PORT 等于 9000，无需重编镜像几秒就能覆盖端口"
    duration: 7.0
    focus: { from: 88, to: 91 }

  - id: s03_20
    text: "底部内嵌毫秒级单测：生产配置若没注入密码，启动必须快速失败"
    duration: 4.6
    focus: { from: 163, to: 169 }

  - id: s03_21
    text: "最后看 Docker 构建优化：核心原则是「把不变的命令放前面，易变的放后面」"
    say: "最后看 Docker 构建优化：核心原则是把不变的命令放前面，易变的放后面"
    duration: 5.2
    scene: terminal
    focus: { from: 163, to: 169 }
    terminal:
      lines:
        - "# Docker 层缓存铁律：前层一变，后面所有层缓存全部失效！"
        - "[planner] COPY . . && cargo chef prepare --recipe-path recipe.json"
        - "[builder] COPY --from=planner recipe.json && cargo chef cook --release  # 不变的依赖放前面"
        - "[builder] COPY . . && SQLX_OFFLINE=true cargo build --release           # 易变的业务放最后"
      reveal: [0.2, 1.0, 2.0, 3.0]
      highlight: 3
      highlightAt: 3.6

  - id: s03_22
    text: "只要 {Cargo.lock} 不变，{recipe.json} 就不变，200 多个依赖秒级命中缓存"
    say: "只要 Cargo lock 不变，recipe json 就不变，200 多个依赖秒级命中缓存"
    duration: 5.2
    scene: terminal
    focus: { from: 163, to: 169 }
    terminal:
      lines:
        - "$ docker build -t zero2prod:local ."
        - "[builder 3/5] CACHED RUN cargo chef cook --release --recipe-path recipe.json"
        - "[runtime] FROM debian:bookworm-slim (USER app, 仅拷单二进制) => ~90MB"
      reveal: [0.2, 1.1, 2.2]
      highlight: 2
      highlightAt: 2.8

  - id: s03_23
    text: "配合无服务器 CD：先独立跑迁移再起容器冒烟，彻底避免多副本抢表锁"
    duration: 5.0
    scene: terminal
    focus: { from: 65, to: 91 }
    terminal:
      lines:
        - "# .github/workflows/cd.yml (Serverless CD)"
        - "$ SKIP_DOCKER=true ./scripts/init_db.sh   # 1. 发布前独立迁移"
        - "$ docker run -d -e APP_ENVIRONMENT=production zero2prod:smoke"
        - "$ curl -sf http://127.0.0.1:8000/health_check  => Smoke test passed!"
      reveal: [0.2, 0.9, 1.7, 2.5]
      highlight: 4
      highlightAt: 3.1
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part3-stage03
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
