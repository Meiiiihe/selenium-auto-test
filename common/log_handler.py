# common/log_handler.py
import logging
import os
import time


def get_logger(name="AutoTest"):
    """
    创建一个全局通用的日志记录器
    """
    logger = logging.getLogger(name)

    # 如果已经有处理器了，就不重复添加（防止日志重复打印）
    if not logger.handlers:
        logger.setLevel(logging.INFO)  # 设置全局日志级别为 INFO

        # 1. 定义统一的日志打印格式
        formatter = logging.Formatter('【%(asctime)s】 [%(levelname)s] (%(filename)s:%(lineno)d) - %(message)s')

        # 2. 创建一个“控制台处理器”：让日志在 PyCharm 控制台亮起来
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # 3. 创建一个“文件处理器”：自动在本地创建一个 logs 文件夹，并按天保存日志文件
        log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)  # 如果没有 logs 文件夹，自动创建

        log_file_path = os.path.join(log_dir, f"test_run_{time.strftime('%Y%m%d')}.log")
        file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


# 实例化一个全局日志对象，别人直接导入使用即可
logger = get_logger()

# 调试一下看看效果
if __name__ == '__main__':
    logger.info("测试一下：这是一条普通的通知日志")
    logger.error("测试一下：这是一条报错日志")