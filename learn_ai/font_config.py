"""
中文字体配置工具
解决 matplotlib 在 Windows 上显示中文的问题
"""

import matplotlib.pyplot as plt
import platform


def setup_chinese_font():
    """
    配置 matplotlib 支持中文显示
    
    Windows: 使用系统自带的中文字体
    Linux: 使用文泉驿或思源字体
    macOS: 使用系统自带的中文字体
    """
    system = platform.system()
    
    if system == 'Windows':
        # Windows 常见中文字体（按优先级排序）
        fonts = ['SimHei', 'Microsoft YaHei', 'SimSun', 'KaiTi', 'FangSong']
        plt.rcParams['font.sans-serif'] = fonts
    elif system == 'Darwin':  # macOS
        plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'PingFang SC', 'STHeiti']
    else:  # Linux
        plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC', 'DejaVu Sans']
    
    # 解决负号显示问题
    plt.rcParams['axes.unicode_minus'] = False
    
    print(f"已配置中文字体支持（系统: {system}）")


def get_available_fonts():
    """获取系统可用的字体列表"""
    from matplotlib import font_manager
    
    fonts = [f.name for f in font_manager.fontManager.ttflist]
    chinese_fonts = [f for f in fonts if any(keyword in f for keyword in 
                   ['SimHei', 'YaHei', 'SimSun', 'KaiTi', 'FangSong', 'Microsoft', 
                    'PingFang', 'STHeiti', 'WenQuanYi', 'Noto', 'CJK'])]
    
    return chinese_fonts


if __name__ == "__main__":
    setup_chinese_font()
    print("\n可用的中文字体：")
    fonts = get_available_fonts()
    if fonts:
        for font in fonts[:10]:  # 显示前10个
            print(f"  - {font}")
    else:
        print("  未找到中文字体")
