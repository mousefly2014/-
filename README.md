# 贪食蛇游戏

你要找的游戏文件就在项目目录里：
- `index.html`（游戏页面本体）
- `serve_snake.py`（一键启动本地服务并打开游戏）
- `start_snake.bat`（Windows 双击启动）

## 快速确认“文件到底在哪”

在项目目录执行：

```bash
python serve_snake.py --where
```

会打印绝对路径，例如：

```text
Game file: /your/path/index.html
Serve root: /your/path
```

## 运行方式

### 方法 1：直接打开
- 直接双击 `index.html` 即可开始游戏。

### 方法 2：本地 HTTP 服务（推荐）

```bash
python serve_snake.py
```

浏览器打开：

```text
http://127.0.0.1:8000/index.html
```

> 如果你看到目录列表而不是游戏，请确认 URL 是 `/index.html`，并且服务目录是项目目录。

## 操作说明
- 方向键或 `W A S D` 控制移动
- 吃到食物加分并变长
- 撞墙或咬到自己后游戏结束
- 点击“重新开始”可重开
