# The-same-characters

找相同八字：抓取 Bilibili 评论区中的八字图片，识别八字后匹配与目标用户相同的八字，并返回评论跳转链接。

## 当前完成度

- ✅ 后端 API 已完成（`/health`, `/match`）。
- ✅ 豆包插件描述文件已提供（`doubao_plugin/openapi.yaml`, `doubao_plugin/plugin.json`）。
- ✅ 增加 Docker 一键部署文件（`Dockerfile`, `docker-compose.yml`, `render.yaml`）。
- ✅ 提供 Android 客户端示例工程（`android-client/`），可直接打包 APK 调用服务。

## 一、最快体验（不用本地电脑长期开机）

### 方案 A：Render 一键部署（推荐）

1. 把本仓库推送到 GitHub。
2. 在 Render 新建 `Web Service`，选择该仓库。
3. Render 会读取 `render.yaml` 并用 Docker 部署。
4. 部署后拿到公网 HTTPS 域名（例如 `https://xxx.onrender.com`）。

部署完成后先测试：

```bash
curl https://xxx.onrender.com/health
```

### 方案 B：任意服务器 Docker 部署

```bash
docker compose up -d --build
curl http://127.0.0.1:8000/health
```

---

## 二、豆包插件接入（线上体验）

仓库内已提供插件文件：

- `doubao_plugin/openapi.yaml`
- `doubao_plugin/plugin.json`

需要做的替换：

1. 把 `doubao_plugin/openapi.yaml` 里的 `servers.url` 改成你的真实域名。
2. 把该文件发布到：`https://你的域名/.well-known/openapi.yaml`。
3. 修改 `doubao_plugin/plugin.json` 的：
   - `api.url`
   - `logo_url`
   - `contact_email`
4. 在豆包插件平台导入 `plugin.json`。

---

## 三、Android 打包（你说的“直接打包成 app”）

本仓库新增了 `android-client/`（原生 Kotlin，最小可用客户端）：

- 输入服务地址
- 输入 B 站视频链接
- 输入目标八字
- 调用 `/match` 并展示原始 JSON 结果

### Android Studio 打包步骤

1. 打开 Android Studio，选择 `Open`，打开 `android-client/`。
2. 等 Gradle 同步完成。
3. 连接手机或启动模拟器，点 `Run`。
4. 需要 APK 时：`Build > Build APK(s)`。

> 注意：Android 客户端本身只是“前端壳”，核心爬虫与 OCR 仍在服务端执行，所以仍需要一个公网 API 服务。

---

## 四、API 使用

### 启动（本地开发）

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
python src/main.py
```

### 健康检查

```bash
curl http://127.0.0.1:8000/health
```

### 匹配八字评论

```bash
curl -X POST http://127.0.0.1:8000/match \
  -H 'Content-Type: application/json' \
  -d '{
    "video_url": "https://www.bilibili.com/video/BV1xx411c7mD",
    "target_bazi": "甲子-乙丑-丙寅-丁卯",
    "max_pages": 3
  }'
```

## 注意事项

- B 站评论接口可能限流或策略变动，生产环境建议补充 cookie/header 与重试。
- OCR 依赖本地 `tesseract` 与中文语言包 `chi_sim`（容器镜像里如需 OCR，请在 Dockerfile 中额外安装）。
- 仅用于合规场景，请遵守平台条款和隐私要求。
