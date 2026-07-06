# Minimal Agent

从零实现的最小可用 AI Agent。

---

## 运行方式

### 环境要求
- Python 3.8+
- 阿里云百炼 API Key（通义千问）

### 安装依赖
```bash
pip install requests
```

### 配置文件
在 `config.py` 中配置你的 API Key、模型名称和 API 地址。

### 启动程序
```bash
python main.py
```

---

## 系统设计

### 整体架构
```
用户输入 → SessionManager（获取历史）→ Agent（调用 LLM）→ 解析器 → 执行工具 → 返回结果
```

### 核心模块

| 文件 | 职责 |
|------|------|
| `main.py` | 命令行交互入口，处理用户输入和会话切换 |
| `agent.py` | Agent 核心：调用 LLM、解析响应、执行工具 |
| `tools.py` | 工具注册表和具体实现（calculator、weather、todo） |
| `session_manager.py` | 会话管理：创建、查找、添加消息、获取历史 |
| `config.py` | 配置信息（API Key、模型、地址） |

### 工具调用流程
1. 用户输入问题
2. Agent 将问题 + 工具说明书发给 LLM
3. LLM 返回 JSON 格式响应，包含 `thought`（思考过程）和 `tool`/`answer`
4. 解析器执行对应工具或直接返回答案
5. 结果返回给用户

---

## Memory 设计

### 召回时机
每次用户输入后，Agent 从 `SessionManager` 中取出该会话的 `history`，作为上下文一起发送给 LLM。

### 放置方式
`history` 作为 `messages` 列表的一部分，放在系统提示词之后、当前用户输入之前：
```python
messages = [{"role": "system", "content": system_prompt}]
messages.extend(history)
messages.append({"role": "user", "content": user_input})
```

### 记忆策略
- 每个会话独立存储，通过 `session_id` 隔离
- 每个会话最多保留最近 10 条消息
- 超过限制时，自动丢弃最早的消息
- 支持跨轮次追问