#!/bin/bash

# Claude Code 日志实时查看工具
# 用法: ./claude-log.sh [选项]
#   -d, --debug    查看调试日志 (默认)
#   -p, --projects 查看项目会话日志
#   -a, --app      查看应用日志
#   -h, --help     显示帮助

CLAUDE_LOG_DIR="$HOME/.claude"
DEBUG_DIR="$CLAUDE_LOG_DIR/debug"
PROJECTS_DIR="$CLAUDE_LOG_DIR/projects"
APP_LOG_DIR="$HOME/Library/Logs/Claude"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

show_help() {
    echo "Claude Code 日志实时查看工具"
    echo ""
    echo "用法: $0 [选项]"
    echo ""
    echo "选项:"
    echo "  -d, --debug      查看调试日志 (默认)"
    echo "  -p, --projects   查看项目会话日志"
    echo "  -a, --app        查看应用日志"
    echo "  -l, --list       列出所有日志文件"
    echo "  -h, --help       显示帮助"
    echo ""
    echo "示例:"
    echo "  $0                # 查看调试日志"
    echo "  $0 -d             # 查看调试日志"
    echo "  $0 -p             # 查看项目会话日志"
    echo "  $0 -a             # 查看应用日志"
    echo "  $0 -l             # 列出所有日志文件"
}

list_logs() {
    echo -e "${BLUE}=== 调试日志 ===${NC}"
    if [ -d "$DEBUG_DIR" ]; then
        ls -lh "$DEBUG_DIR" 2>/dev/null | head -20
    else
        echo "目录不存在: $DEBUG_DIR"
    fi

    echo ""
    echo -e "${BLUE}=== 项目会话日志 ===${NC}"
    if [ -d "$PROJECTS_DIR" ]; then
        ls -lth "$PROJECTS_DIR" 2>/dev/null | head -10
    else
        echo "目录不存在: $PROJECTS_DIR"
    fi

    echo ""
    echo -e "${BLUE}=== 应用日志 ===${NC}"
    if [ -d "$APP_LOG_DIR" ]; then
        ls -lh "$APP_LOG_DIR" 2>/dev/null
    else
        echo "目录不存在: $APP_LOG_DIR"
    fi
}

tail_debug() {
    echo -e "${GREEN}监听调试日志: $DEBUG_DIR${NC}"
    echo -e "${YELLOW}按 Ctrl+C 退出${NC}"
    echo ""

    if [ -d "$DEBUG_DIR" ]; then
        # 按修改时间排序，tail 最新的文件
        latest_file=$(ls -t "$DEBUG_DIR" 2>/dev/null | head -1)
        if [ -n "$latest_file" ]; then
            echo -e "${BLUE}>>> 最新日志文件: $latest_file${NC}"
            tail -f "$DEBUG_DIR/$latest_file"
        else
            echo "没有找到调试日志文件"
        fi
    else
        echo "调试日志目录不存在: $DEBUG_DIR"
    fi
}

tail_projects() {
    echo -e "${GREEN}监听项目会话日志: $PROJECTS_DIR${NC}"
    echo -e "${YELLOW}按 Ctrl+C 退出${NC}"
    echo ""

    if [ -d "$PROJECTS_DIR" ]; then
        latest_file=$(ls -t "$PROJECTS_DIR" 2>/dev/null | head -1)
        if [ -n "$latest_file" ]; then
            echo -e "${BLUE}>>> 最新会话: $latest_file${NC}"
            tail -f "$PROJECTS_DIR/$latest_file" | while read -r line; do
                # 尝试格式化 JSONL
                echo "$line" | python3 -m json.tool 2>/dev/null || echo "$line"
            done
        else
            echo "没有找到项目会话日志文件"
        fi
    else
        echo "项目会话日志目录不存在: $PROJECTS_DIR"
    fi
}

tail_app() {
    echo -e "${GREEN}监听应用日志: $APP_LOG_DIR${NC}"
    echo -e "${YELLOW}按 Ctrl+C 退出${NC}"
    echo ""

    if [ -d "$APP_LOG_DIR" ]; then
        latest_file=$(ls -t "$APP_LOG_DIR"/*.log 2>/dev/null | head -1)
        if [ -n "$latest_file" ]; then
            echo -e "${BLUE}>>> 最新日志文件: $(basename "$latest_file")${NC}"
            tail -f "$latest_file"
        else
            echo "没有找到应用日志文件"
        fi
    else
        echo "应用日志目录不存在: $APP_LOG_DIR"
    fi
}

# 主逻辑
case "${1:-}" in
    -d|--debug)
        tail_debug
        ;;
    -p|--projects)
        tail_projects
        ;;
    -a|--app)
        tail_app
        ;;
    -l|--list)
        list_logs
        ;;
    -h|--help)
        show_help
        ;;
    *)
        tail_debug
        ;;
esac
