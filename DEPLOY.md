# Star Office UI - 墨爪的像素办公室

## 🚀 一键部署到 Render（永久免费）

### 步骤 1：准备代码

```bash
# 在你的电脑上执行
cd ~/.openclaw/workspace/Star-Office-UI
git init
git add .
git commit -m "init: 像素办公室"
```

### 步骤 2：推送到 GitHub

1. 访问 https://github.com/new
2. Repository name: `star-office-ui`
3. 选择 Public，点击 Create repository
4. 复制下面的命令执行：

```bash
cd ~/.openclaw/workspace/Star-Office-UI
git remote add origin https://github.com/ashu5032/star-office-ui.git
git branch -M main
git push -u origin main
```

### 步骤 3：一键部署

点击下面的按钮直接部署到 Render：

👉 **[Deploy to Render](https://render.com/deploy?repo=https://github.com/ashu5032/star-office-ui)**

或手动部署：
1. 访问 https://dashboard.render.com/
2. 点击 New + → Web Service
3. 选择 `ashu5032/star-office-ui` 仓库
4. Render 会自动读取 `render.yaml` 配置
5. 点击 Create Web Service

### 完成！

部署完成后你会获得一个永久地址：
`https://star-office-ui-xxx.onrender.com`

手机和电脑都能访问！

---

## 📱 使用方法

设置状态（本地执行）：
```bash
cd ~/.openclaw/workspace/Star-Office-UI
python3 set_state.py idle "摸鱼中..."
python3 set_state.py writing "在写代码..."
python3 set_state.py researching "查资料中..."
```

然后刷新网页就能看到小人移动和状态更新。

---

## 🎮 功能

- 像素风办公室背景
- 小人根据状态自动移动（休息区/办公桌）
- 眨眼、冒气泡说话动画
- 打字机效果显示当前任务
- 移动端适配

---

**状态选项：**
- `idle` - 待命（休息区）
- `writing` - 写文档（办公桌）
- `researching` - 查资料（办公桌）
- `executing` - 执行任务（办公桌）
- `syncing` - 同步中（休息区）
- `error` - 出错了（休息区）
