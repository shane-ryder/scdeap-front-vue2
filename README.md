# scdeap-front-vue2

SCDEAP Vue 2 页面、路由、接口、视图配置、后台菜单和角色授权生成 skill。

## Install

将本仓库直接 clone 到目标 agent 的 skill 目录即可。仓库根目录本身就是 skill 根目录。

```powershell
# 通用 / OpenCode
git clone <repo-url> "$HOME\.agents\skills\scdeap-front-vue2"

# Claude Code
git clone <repo-url> "$HOME\.claude\skills\scdeap-front-vue2"

# Codex
git clone <repo-url> "$HOME\.codex\skills\scdeap-front-vue2"
```

安装后重新打开 agent 会话即可使用。

## Update

```powershell
git -C "$HOME\.agents\skills\scdeap-front-vue2" pull
```

如果安装在 `.claude\skills` 或 `.codex\skills`，把上面的路径替换成对应目录。

## Layout

```text
SKILL.md
agents/
assets/
references/
scripts/
agent-adapters/
```
