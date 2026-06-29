# common/yaml_handler.py
import yaml
import os

def read_yaml(file_path):
    """
    读取 YAML 配置文件
    """
    with open(file_path, "r", encoding="utf-8") as f:
        # 使用 safe_load 安全加载 yaml 字典
        data = yaml.safe_load(f)
    return data

# 动态获取当前项目的根目录，锁死绝对路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_CONFIG_PATH = os.path.join(BASE_DIR, "config", "environment.yaml")

# 实例化一个全局的配置字典，别人直接导入就能用里面的参数
config_data = read_yaml(ENV_CONFIG_PATH)

if __name__ == '__main__':
    print("读取到的全局配置：", config_data)