<div align="center">

<img src="./assets/hero.svg" width="100%" alt="Sajith, Senior Engineer. Systems, infra, AI/ML, frontend." />

<img src="https://komarev.com/ghpvc/?username=Sajith15&style=for-the-badge&color=818cf8&label=visitors" alt="Visitors" />

<br/>

**I build backends that stay up, infra that stays cheap, and AI you can actually measure.**<br/>
<sub>Full-stack · distributed systems · cloud · AI/ML · data · security. If it runs in prod, I've built it, scaled it, or debugged it.</sub>

<img src="./assets/ticker.svg" width="100%" alt="Languages, frameworks, databases, AI and cloud tools I use." />

</div>

### `❯ tree ~/stack`

<img src="./assets/stack.svg" width="100%" alt="An isometric stack exploding into layers: UI, API, services, AI/ML, data, infra." />

### `❯ trace --request`

<img src="./assets/architecture.svg" width="100%" alt="One request, end to end: client, edge, gateway, services, then data, events and AI/ML, all reporting to observability." />

### `❯ git push origin main`

<img src="./assets/pipeline.svg" width="100%" alt="A CI/CD pipeline: commit, build, test, scan, canary, rollout." />

### `❯ ask "why did p99 spike at 3am?"`

<img src="./assets/rag.svg" width="100%" alt="A RAG pipeline: query, embed, retrieve, rerank, generate, grounded answer." />

### `❯ kubectl get pods -n sajith`

<img src="./assets/pods.svg" width="100%" alt="Every part of my stack, booting up and Running." />

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,py,go,rust,java,cpp,cs,js,php,ruby,solidity,bash,react,nextjs,redux,tailwind,threejs,vite,nodejs,fastapi,django,spring,rails,graphql,kafka,rabbitmq,postgres,mongodb,redis,elasticsearch,dynamodb,prisma,aws,gcp,azure,cloudflare,docker,kubernetes,terraform,githubactions,gitlab,jenkins,nginx,linux,grafana,prometheus,sentry,jest,vitest,figma&perline=14&theme=dark" alt="Tech icons" />
</p>

<details>
<summary><b>📦 open the full inventory</b></summary>
<br/>

| | |
|---|---|
| **Languages** | TypeScript · JavaScript · Python · Go · Rust · Java · C++ · C · C#/.NET · PHP · Ruby · Solidity · SQL · Bash |
| **Frontend** | React · Next.js · Redux · Zustand · React Query · Tailwind · shadcn/ui · SCSS · Vite · Framer Motion · GSAP · Three.js · PWA · WCAG · i18n |
| **Backend** | Node · Express · FastAPI · Django · Spring Boot · Rails · REST · GraphQL · gRPC · WebSockets · OpenAPI · SOAP · Lambda · Kafka · RabbitMQ · BullMQ · CICS · Web3 |
| **Data** | Postgres · MySQL · MSSQL · Oracle · MongoDB · Redis · Elasticsearch · DynamoDB · TimescaleDB · VSAM · IMS DB · Prisma · Drizzle |
| **AI / ML** | OpenAI · Anthropic · Gemini · Ollama · LangChain · LangGraph · MCP · RAG · pgvector · Pinecone · Weaviate · Hugging Face · vLLM · agents · evals · GPU inference |
| **Cloud** | AWS (EC2, S3, Lambda, RDS, SQS) · GCP (GCE, GCS, Cloud Run) · Cloudflare · Rackspace · Docker · Kubernetes · ArgoCD · Terraform · GitHub Actions · GitLab CI · Jenkins · Nginx · PM2 · IIS |
| **SRE** | OpenTelemetry · Grafana · Prometheus · Datadog · Dynatrace · Sentry · PagerDuty · SLOs · tracing · incident response |
| **Security** | OAuth 2.0 · OIDC · SAML · SSO · JWT · RBAC · OWASP · Auth0 · Entra ID · Cognito · Clerk · Authorize.Net |
| **Craft** | system design · DDD · CQRS · event sourcing · multi-region HA · caching · TDD · Jest · Vitest · Playwright · JCL · mentoring |

<sub>...and plenty more.</sub>

</details>

### `❯ ./incident --simulate`

<sub>Pick an alert. Here's what I'd do first.</sub>

<details>
<summary>🔥 <b>p99 doubled right after a deploy</b></summary>
<br/>

Roll back first, investigate second. Then diff the hot path: a new query, an N+1, a changed cache key, a call that quietly went sync. Traces beat logs here.

</details>

<details>
<summary>🐘 <b>Postgres pinned at 100% CPU</b></summary>
<br/>

`pg_stat_statements`, sorted by total time. It's almost always one query: a missing index, or a plan that flipped after stats changed. `EXPLAIN (ANALYZE, BUFFERS)` and go from there.

</details>

<details>
<summary>🤖 <b>The RAG bot got worse overnight</b></summary>
<br/>

Models don't "just get worse". Something changed: embeddings, chunking, the index, the prompt, or the upstream model. Run the golden set and check retrieval before blaming the LLM.

</details>

<details>
<summary>📬 <b>Kafka consumer lag keeps climbing</b></summary>
<br/>

Throughput problem or one hot partition? Check per-partition lag, rebalance storms, and slow calls inside the consumer. More consumers only help up to the partition count. After that, fix the key.

</details>

<details>
<summary>💸 <b>Cloud bill jumped 40% this month</b></summary>
<br/>

Group by service and tag, find the delta. Usual suspects: egress, an autoscaler that never scales down, logs nobody reads. The cheapest request is the one you cache.

</details>

### `❯ git diff how-i-work.md`

```diff
- clever
+ simple
- guessing
+ measuring
- p50 looks fine
+ what's the p99?
- quick patch
+ root cause
- impressive demo
+ boring, reliable prod
```

### `❯ watch sajith.prod`

<img src="./assets/dashboard.svg" width="100%" alt="A playful monitoring dashboard for me: throughput, p99, error budget, coffee level and an uptime heartbeat." />

### `❯ git log --since=1.year`

<img src="./assets/contrib.svg" width="100%" alt="My contribution graph for the last year, with a glowing worm crawling through it." />

<p align="center">
<img src="https://streak-stats.demolab.com?user=Sajith15&theme=github-dark-blue&background=0D1117&border=30363D&ring=818CF8&fire=22D3EE&currStreakLabel=22D3EE&sideLabels=C9D1D9&dates=8B949E&stroke=30363D&border_radius=14" alt="GitHub streak" />
</p>

<div align="center">
<br/>
<sub><code>exit 0</code> · built on coffee and a healthy fear of 3am pages</sub>
</div>
