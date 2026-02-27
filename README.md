# Claude Code 日志查看器

实时查看 Claude Code 执行日志的工具，支持命令行和 Web 界面两种方式。

## 功能特性

- 📊 **调试日志** - 查看 Claude 运行时详细信息
- 💬 **项目会话** - 按项目查看对话历史记录
- 📱 **应用日志** - 查看主程序运行状态
- 🔴 **实时同步** - Web 界面支持实时推送最新日志
- 🔍 **搜索功能** - 支持关键词高亮搜索
- ⌨️ **快捷键** - 快速操作提升效率

## 快速开始

### 方式一：Web 界面（推荐）

1. **安装依赖**

```bash
# 需要 Python 3.x
pip3 install flask
```

2. **启动服务**

```bash
cd claude-log-viewer/web
python3 claude-log-web.py
```

3. **访问**

打开浏览器访问：http://localhost:5001

> ⚠️ 如果端口被占用，可能需要改用其他端口（如 5001）

---

### 方式二：命令行

```bash
cd claude-log-viewer/cli
chmod +x claude-log.sh

# 查看调试日志（默认）
./claude-log.sh

# 查看项目会话日志
./claude-log.sh -p

# 查看应用日志
./claude-log.sh -a

# 列出所有日志文件
./claude-log.sh -l
```

## 使用说明

### Web 界面

| 操作 | 说明 |
|------|------|
| 点击日志文件 | 查看日志内容 |
| 点击「实时」按钮 | 开启/停止实时同步 |
| 点击「刷新」按钮 | 手动刷新内容 |
| 搜索框 | 搜索日志内容 |
| Tab 切换 | 切换日志分类 |

### 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Enter` | 开启/停止实时同步 |
| `Esc` | 停止实时同步 |
| `R` | 刷新当前日志 |
| `⌘F` / `Ctrl+F` | 聚焦搜索框 |

### 日志分类说明

| 分类 | 路径 | 用途 |
|------|------|------|
| 调试日志 | `~/.claude/debug/` | 运行时详细信息，适合排查问题 |
| 项目会话 | `~/.claude/projects/` | 对话历史记录 |
| 应用日志 | `~/Library/Logs/Claude/` | 主程序运行日志 |

### 日志级别

| 级别 | 颜色 | 含义 |
|------|------|------|
| DEBUG | 灰色 | 调试信息 |
| INFO | 绿色 | 一般信息 |
| WARN | 黄色 | 警告 |
| ERROR | 红色 | 错误 |

## 项目结构

```
claude-log-viewer/
├── cli/
│   └── claude-log.sh          # 命令行版本
├── web/
│   └── claude-log-web.py     # Web 后端服务
├── templates/
│   ├── index.html             # 主界面
│   └── help.html             # 帮助文档
└── README.md
```

## 常见问题

### Q: Web 界面无法启动，提示端口被占用

A: macOS 的 AirPlay Receiver 会占用 5000 端口。可以：
1. 在系统设置中关闭 AirPlay Receiver
2. 或修改 `claude-log-web.py` 中的端口号

### Q: 日志文件在哪里？

A: Claude Code 的日志文件默认保存在：
- 调试日志：`~/.claude/debug/`
- 项目会话：`~/.claude/projects/`
- 应用日志：`~/Library/Logs/Claude/`

### Q: 如何查看帮助？

A: 在 Web 界面中点击顶部的「查看帮助 ↗」链接，或直接访问 http://localhost:5001/help

## 注意事项

- 所有数据都保存在本地，不会上传到任何服务器
- 日志文件由 Claude Code 自动生成和管理
- 某些日志内容可能涉及隐私，请注意保护

## 许可证

MIT License
