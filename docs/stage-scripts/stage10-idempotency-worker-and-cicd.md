# 《Zero To Production In Rust》Stage 10：幂等状态机、事务型发件箱与 `FOR UPDATE SKIP LOCKED` 后台 Worker 代码讲解视频脚本（`code-video-master` 工作流修订版）

> **适配引擎**：[`Dailiduzhou/code-video-master`](https://github.com/Dailiduzhou/code-video-master)（1920×1080 @ 60fps，「如果代码会说话」风格）  
> **目标仓库**：[`Dailiduzhou/zero2prod`](https://github.com/Dailiduzhou/zero2prod)（`stage-10-idempotency-worker-and-cicd`）  
> **分片目录**：`part10a-stage10-idempotency`、`part10b-stage10-worker`  
> **预计总时长**：约 232 秒（46 个段落）  
> **画面构成**：仅由 **主代码页平滑滑动 + 行高亮色带 + 内联高亮框**、**底部滑入浮动终端（`scene: terminal`）**、**淡入淡出插入代码卡片（`scene: card`）** 与 **底部毛玻璃烧录字幕（含 `{code chip}`）** 四种视觉元素构成。

---

## Part 10A · Stage 10（上）：幂等状态机、行锁重放与事务型发件箱（慢节奏深度加长）

- **分支**：`stage-10-idempotency-worker-and-cicd`
- **预计时长**：约 120 秒（24 个段落）
- **文件准备**：从 `stage-10-idempotency-worker-and-cicd` 拷出 `src/idempotency/persistence.rs`、`src/routes/admin/newsletter/post.rs` 到 `part10a-stage10-idempotency/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/persistence.rs, lang: rust }
blocks:
  post: { file: ./code/newsletter_post.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s10a_01
    text: "终章 Stage 10 放慢节奏，讲透分布式后端最经典的两套保命架构"
    duration: 4.8
    focus: { from: 1, to: 9 }

  - id: s10a_02
    text: "先看第一个难题：作者手抖双击发布，或网络超时触发浏览器重试"
    duration: 4.8
    focus: { from: 99, to: 105 }

  - id: s10a_03
    text: "如果不做幂等，全体订阅者瞬间就会收到两封一模一样的邮件"
    duration: 4.6
    focus: { from: 99, to: 105 }

  - id: s10a_04
    text: "前端渲染表单时附带随机 UUID 作为 {idempotency_key}，用来识别同一次意图"
    say: "前端渲染表单时附带随机 UUID 作为 idempotency_key，用来识别同一次意图"
    duration: 5.2
    focus: { from: 106, to: 114 }

  - id: s10a_05
    text: "但最坑的是高并发竞态：两个带相同 Key 的请求在「同一毫秒」到达"
    duration: 5.0
    focus: { from: 106, to: 115 }

  - id: s10a_06
    text: "如果写朴素的「先 SELECT 查有没有，没有再 INSERT」，两个请求都会查到空"
    say: "如果写朴素的先 select 查有没有，没有再 insert，两个请求都会查到空"
    duration: 5.2
    focus: { from: 115, to: 128 }

  - id: s10a_07
    text: "于是两边同时放行，防线被并发瞬间击穿，照样发出去两遍邮件"
    duration: 4.8
    focus: { from: 115, to: 128 }

  - id: s10a_08
    text: "正确解法看 {try_processing}：一进来先开事务，把并发裁决权交给数据库"
    say: "正确解法看 try_processing：一进来先开事务，把并发裁决权交给数据库"
    duration: 5.2
    focus: { from: 110, to: 116 }

  - id: s10a_09
    text: "直接向幂等表执行 {INSERT ... ON CONFLICT DO NOTHING} 原子抢占主键"
    say: "直接向幂等表执行 insert on conflict do nothing 原子抢占主键"
    duration: 5.2
    focus: { from: 116, to: 128 }
    inline: { text: "ON CONFLICT DO NOTHING", line: 124 }

  - id: s10a_10
    text: "先抢到的请求拿到写锁，{rows_affected()} 等于 1，带着事务继续执行业务"
    say: "先抢到的请求拿到写锁，rows_affected 等于 1，带着事务继续执行业务"
    duration: 5.2
    focus: { from: 129, to: 132 }
    inline: "rows_affected()"

  - id: s10a_11
    text: "同一毫秒到达的第二个请求不会报错，而是被 PostgreSQL 主键行锁稳稳挂起"
    say: "同一毫秒到达的第二个请求不会报错，而是被 PostgreSQL 主键行锁稳稳挂起"
    duration: 5.4
    focus: { from: 106, to: 109 }
  - id: s10a_12
    text: "直到胜出者把最终响应快照写完并 {commit}，第二个请求才被唤醒"
    say: "直到胜出者把最终响应快照写完并 commit，第二个请求才被唤醒"
    duration: 5.0
    focus: { from: 89, to: 96 }
  - id: s10a_13
    text: "它醒来看到冲突被忽略、影响行数为 0，立刻去查库取出已保存的响应"
    duration: 5.2
    focus: { from: 132, to: 137 }

  - id: s10a_14
    text: "顺着看 {get_saved_response}：把存库的状态码、响应头和正文原样拼回重放"
    say: "顺着看 get_saved_response：把存库的状态码、响应头和正文原样拼回重放"
    duration: 5.2
    focus: { from: 19, to: 50 }

  - id: s10a_15
    text: "为了存任意多个 HTTP 头，用 {sqlx::Type} 映射了 PostgreSQL 自定义复合类型"
    say: "为了存任意多个 HTTP 头，用 sqlx Type 映射了 PostgreSQL 自定义复合类型"
    duration: 5.2
    focus: { from: 10, to: 16 }
    inline: "sqlx::Type"

  - id: s10a_16
    text: "而胜出者收尾时调 {save_response}：先拆开 {HttpResponse} 的头部和字节体"
    say: "而胜出者收尾时调 save_response：先拆开 HttpResponse 的头部和字节体"
    duration: 5.2
    focus: { from: 54, to: 71 }
    inline: { text: "Transaction<'static, Postgres>", line: 55 }

  - id: s10a_17
    text: "再在同一个事务里 {UPDATE} 回填快照并最终 {commit}，绝不留半成品中间态"
    say: "再在同一个事务里 update 回填快照并最终 commit，绝不留半成品中间态"
    duration: 5.2
    focus: { from: 78, to: 93 }
    inline: "transaction.commit().await?"
  - id: s10a_18
    text: "接着切到 {POST /admin/newsletters}，看「事务型发件箱」如何接棒"
    say: "接着切到 POST admin newsletters，看事务型发件箱如何接棒"
    duration: 4.8
    scene: card
    card: { block: post, focus: { from: 46, to: 58 } }

  - id: s10a_19
    text: "为什么不写完库再发 Kafka？因为如果写库成功、发队列前进程崩了就丢消息"
    say: "为什么不写完库再发 Kafka？因为如果写库成功、发队列前进程崩了就丢消息"
    duration: 5.4
    scene: card
    card: { block: post, focus: { from: 59, to: 67 } }

  - id: s10a_20
    text: "事务型发件箱的做法极稳：抢到事务后，先把期刊正文写进 {newsletter_issues}"
    say: "事务型发件箱的做法极稳：抢到事务后，先把期刊正文写进 newsletter_issues"
    duration: 5.2
    scene: card
    card: { block: post, focus: { from: 84, to: 99 } }
  - id: s10a_21
    text: "紧接着用一条 {INSERT ... SELECT}，把所有已确认订阅者批量插进发件队列表"
    say: "紧接着用一条 insert select，把所有已确认订阅者批量插进发件队列表"
    duration: 5.2
    scene: card
    card: { block: post, focus: { from: 109, to: 119 } }
  - id: s10a_22
    text: "幂等占位、写期刊、写发件队列、存响应快照，四步锁死在同一事务里原子提交"
    duration: 5.4
    scene: card
    card: { block: post, focus: { from: 59, to: 73 } }

  - id: s10a_23
    text: "HTTP 接口不用等邮件发完，毫秒级返回 {303}，彻底告别超时与双写不一致"
    say: "HTTP 接口不用等邮件发完，毫秒级返回 303，彻底告别超时与双写不一致"
    duration: 5.2
    scene: card
    card: { block: post, focus: { from: 68, to: 73 } }

  - id: s10a_24
    text: "看并发测试：用 {tokio::join!} 同毫秒连发两枪，行锁护航最终只发 1 封邮件"
    say: "看并发测试：用 tokio join 同毫秒连发两枪，行锁护航最终只发 1 封邮件"
    duration: 5.4
    scene: terminal
    focus: { from: 110, to: 138 }
    terminal:
      lines:
        - "$ cargo test concurrent_form_submission_is_handled_gracefully"
        - "  tokio::join!(app.post_publish_newsletter(&body), app.post_publish_newsletter(&body))"
        - "  Mock /email expect(1) satisfied — 两个响应一致，仅投递 1 封邮件"
        - "test newsletter::concurrent_form_submission_is_handled_gracefully ... ok"
      reveal: [0.2, 1.0, 2.0, 2.9]
      highlight: 3
      highlightAt: 3.5
```

---

## Part 10B · Stage 10（下）：`FOR UPDATE SKIP LOCKED` 后台 Worker 与全线收口（慢节奏深度加长）

- **分支**：`stage-10-idempotency-worker-and-cicd`
- **预计时长**：约 112 秒（22 个段落）
- **文件准备**：从 `stage-10-idempotency-worker-and-cicd` 拷出 `src/issue_delivery_worker.rs`、`src/main.rs` 到 `part10b-stage10-worker/code/`。

```yaml
spec: { width: 1920, height: 1080, fps: 60 }
code: { file: ./code/issue_delivery_worker.rs, lang: rust }
blocks:
  entry: { file: ./code/main.rs, lang: rust }

style:
  layout:
    cardBox: [140, 13, 1140, 655]
    cardX0: 200
    cardFs: 22

segments:
  - id: s10b_01
    text: "任务已经原子写进发件箱表，最后来看常驻后台 Worker 怎么把信稳稳发出去"
    duration: 5.0
    focus: { from: 1, to: 6 }

  - id: s10b_02
    text: "把发信挪到后台异步循环，哪怕下游 Postmark 抖动，也不会卡死用户界面"
    say: "把发信挪到后台异步循环，哪怕下游 Postmark 抖动，也不会卡死用户界面"
    duration: 5.0
    focus: { from: 15, to: 20 }

  - id: s10b_03
    text: "先看主循环 {worker_loop}：每轮调一次 {try_execute_task}，按结果决定节奏"
    say: "先看主循环 worker_loop：每轮调一次 try_execute_task，按结果决定节奏"
    duration: 5.0
    focus: { from: 22, to: 34 }

  - id: s10b_04
    text: "队列为空就休眠 10 秒省数据库资源，遇到瞬时故障睡 1 秒后再试"
    duration: 5.0
    focus: { from: 25, to: 30 }
    inline: "Duration::from_secs(10)"

  - id: s10b_05
    text: "只要刚完成一条任务就立刻接下一条，零空转把积压队列迅速清空"
    duration: 4.8
    focus: { from: 31, to: 33 }

  - id: s10b_06
    text: "进入单次执行 {try_execute_task}：先尝试出队，没任务直接回 {EmptyQueue}"
    say: "进入单次执行 try_execute_task：先尝试出队，没任务直接回 EmptyQueue"
    duration: 5.0
    focus: { from: 51, to: 58 }
    inline: { text: "ExecutionOutcome::EmptyQueue", line: 57 }

  - id: s10b_07
    text: "拿到任务立刻把期刊 ID 和目标邮箱录进 Span，每封邮件都有独立追踪链路"
    say: "拿到任务立刻把期刊 ID 和目标邮箱录进 Span，每封邮件都有独立追踪链路"
    duration: 5.2
    focus: { from: 59, to: 62 }

  - id: s10b_08
    text: "接下来慢下来看全篇最硬核的一条 SQL：多副本部署时怎么防止抢重？"
    say: "接下来慢下来看全篇最硬核的一条 SQL：多副本部署时怎么防止抢重？"
    duration: 5.0
    focus: { from: 97, to: 112 }

  - id: s10b_09
    text: "假设线上跑了三个应用副本，三个 Worker 同时去捞 {issue_delivery_queue}"
    say: "假设线上跑了三个应用副本，三个 Worker 同时去捞 issue_delivery_queue"
    duration: 5.0
    focus: { from: 100, to: 112 }

  - id: s10b_10
    text: "靠 PostgreSQL 的并发队列利器：{FOR UPDATE SKIP LOCKED LIMIT 1}"
    say: "靠 PostgreSQL 的并发队列利器：for update skip locked limit 1"
    duration: 8.0
    focus: { from: 101, to: 112 }
    inline: { text: "SKIP LOCKED", line: 107 }

  - id: s10b_11
    text: "{FOR UPDATE} 给领到的第一行加上行级排他锁，不让别人动它"
    say: "for update 给领到的第一行加上行级排他锁，不让别人动它"
    duration: 4.8
    focus: { from: 105, to: 109 }

  - id: s10b_12
    text: "关键在 {SKIP LOCKED}：其他 Worker 看到这行被锁了，直接跳过领下一行"
    say: "关键在 skip locked：其他 Worker 看到这行被锁了，直接跳过领下一行"
    duration: 5.2
    focus: { from: 105, to: 109 }

  - id: s10b_13
    text: "于是三个副本各领各的，既绝不重复发给同一个人，也不会互相锁死干等"
    duration: 5.0
    focus: { from: 114, to: 123 }

  - id: s10b_14
    text: "注意这里没有立刻提交，而是把打开的 {transaction} 连同任务一起返回"
    say: "注意这里没有立刻提交，而是把打开的 transaction 连同任务一起返回"
    duration: 5.0
    focus: { from: 114, to: 120 }

  - id: s10b_15
    text: "等外层把邮件真正发完，才调 {delete_task} 在同一个事务里删行并 {commit}"
    say: "等外层把邮件真正发完，才调 delete_task 在同一个事务里删行并 commit"
    duration: 5.2
    focus: { from: 130, to: 143 }
    inline: "transaction.commit().await?"

  - id: s10b_16
    text: "想一想容错效果：如果发信中途进程 OOM 崩了，事务没提交就会自动回滚"
    say: "想一想容错效果：如果发信中途进程 OOM 崩了，事务没提交就会自动回滚"
    duration: 5.2
    focus: { from: 63, to: 91 }

  - id: s10b_17
    text: "行锁瞬间释放，其他存活的 Worker 立刻接手重发，天然达成「至少一次」投递"
    duration: 5.4
    focus: { from: 63, to: 91 }

  - id: s10b_18
    text: "最后切到 {main.rs}：用 {tokio::spawn} 把 API 服务和后台 Worker 同时拉起"
    say: "最后切到 main.rs：用 tokio spawn 把 API 服务和后台 Worker 同时拉起"
    duration: 5.0
    scene: card
    card: { block: entry, focus: { from: 10, to: 20 } }

  - id: s10b_19
    text: "再用 {tokio::select!} 互为监控：任意一方异常退出就记错并结束进程"
    say: "再用 tokio select 互为监控：任意一方异常退出就记错并结束进程"
    duration: 5.0
    scene: card
    card: { block: entry, focus: { from: 20, to: 25 } }

  - id: s10b_20
    text: "不留「Web 活着但 Worker 早死了」的半残进程，直接交由容器编排器重启"
    duration: 5.2
    scene: card
    card: { block: entry, focus: { from: 29, to: 48 } }

  - id: s10b_21
    text: "至此十个阶段全线收口：42 个测试全绿，CI 补齐覆盖率与供应链安全审计"
    say: "至此十个阶段全线收口：42 个测试全绿，CI 补齐覆盖率与供应链安全审计"
    duration: 6.5
    scene: terminal
    focus: { from: 15, to: 34 }
    terminal:
      lines:
        - "$ cargo test && cargo deny check advisories bans sources"
        - "test result: ok. 16 unit/property/mock + 26 e2e integration tests passed"
        - "advisories ok, bans ok, sources ok (cargo-llvm-cov + GHCR CD ready)"
      reveal: [0.2, 1.1, 2.2]
      highlight: 2
      highlightAt: 2.9

  - id: s10b_22
    text: "欢迎克隆 {Dailiduzhou/zero2prod}，跟着十个分支亲手跑通每一关"
    say: "欢迎克隆 Dailiduzhou zero2prod，跟着十个分支亲手跑通每一关"
    duration: 4.8
    focus: { from: 1, to: 6 }
```

---

## 构建、TTS 对时与合成命令

```bash
cd <code-video-master目录>

PARTS=(
  part10a-stage10-idempotency
  part10b-stage10-worker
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

python3 <ffmpeg-skill>/scripts/join.py --copy \
  ../projects/zero2prod-s08-10/part10a-stage10-idempotency/out.mp4 \
  ../projects/zero2prod-s08-10/part10b-stage10-worker/out.mp4 \
  -o ../projects/zero2prod-s08-10/zero2prod-stage10.mp4
```
