"""
示例模块：展示基本的AI学习代码
"""

import numpy as np
import matplotlib.pyplot as plt
from learn_ai.font_config import setup_chinese_font

# 配置中文字体支持
setup_chinese_font()


def hello_ai():
    """简单的AI学习示例"""
    print("欢迎学习AI！")
    
    # 创建一个简单的数据集
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    # 可视化
    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label='sin(x)')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('AI学习示例：正弦函数')
    plt.legend()
    plt.grid(True)
    plt.show()
    
    return x, y


if __name__ == "__main__":
    hello_ai()
