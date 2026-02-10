import argparse
import logging
from datetime import datetime


# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    logger.info("=" * 50)
    logger.info("程序启动")
    logger.info(f"启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # 命令行参数解析
    parser = argparse.ArgumentParser(description="简单问候程序")
    parser.add_argument("--name", type=str, default="World", help="你的名字")

    args = parser.parse_args()

    name = args.name
    logger.info(f"从命令行参数获取名称: {name}")

    # 生成问候语
    if name == "admin":
        message = "Welcome, Admin!"
    else:
        message = f"Hello, {name}!"
    logger.info(f"生成问候消息: {message}")

    print(message)

    logger.info("程序成功执行完成")
    logger.info("程序结束")
    logger.info("=" * 50)


if __name__ == "__main__":
    main()


