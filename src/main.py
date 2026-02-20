#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DST PNG to TEX Converter
作者：橙小幸B站 https://space.bilibili.com/389114232
GITHUB: https://github.com/Orangeluck888
禁止盗用
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from PIL import Image
import xml.etree.ElementTree as ET

CONFIG_FILE = "config.json"

def load_config():
    """加载配置文件"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_config(config):
    """保存配置文件"""
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

def get_texture_converter_path(config):
    """获取TextureConverter.exe路径"""
    if 'converter_path' in config and os.path.exists(config['converter_path']):
        return config['converter_path']
    
    print("\n请输入TextureConverter.exe的完整路径:")
    print("(例如: C:\\Program Files\\DST Mod Tools\\TextureConverter.exe)")
    path = input("> ").strip().strip('"')
    
    if not os.path.exists(path):
        print("错误：文件不存在！")
        return None
    
    config['converter_path'] = path
    save_config(config)
    return path

def find_png_files():
    """查找当前目录的PNG文件"""
    return [f for f in os.listdir('.') if f.lower().endswith('.png')]

def resize_image(png_path):
    """调整图片尺寸为256x256"""
    img = Image.open(png_path)
    if img.size != (256, 256):
        img = img.resize((256, 256), Image.Resampling.LANCZOS)
        img.save(png_path)
        return True
    return False

def convert_to_tex(png_file, converter_path):
    """转换PNG为TEX"""
    try:
        # 获取文件名（不含扩展名）
        base_name = os.path.splitext(png_file)[0]
        tex_file = f"{base_name}.tex"
        
        # 获取绝对路径
        abs_png = os.path.abspath(png_file)
        abs_tex = os.path.abspath(tex_file)
        abs_converter = os.path.abspath(converter_path)
        
        print(f"  调用转换器: {abs_converter}")
        print(f"  输入: {abs_png}")
        print(f"  输出: {abs_tex}")
        
        # 构建完整命令（DST标准参数）
        cmd = [
            abs_converter,
            "-i", abs_png,           # 输入文件
            "-o", abs_tex,           # 输出文件
            "-p", "opengl",          # 平台：OpenGL（PC版）
            "-f", "argb",            # 格式：ARGB
            "-t", "2d",              # 类型：2D纹理
            "--mipmap"               # 生成mipmap
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        print(f"  返回码: {result.returncode}")
        if result.stdout:
            print(f"  输出: {result.stdout.strip()}")
        if result.stderr:
            print(f"  错误: {result.stderr.strip()}")
        
        # 检查TEX文件是否生成
        if os.path.exists(tex_file):
            print(f"  ✓ TEX文件已生成")
            return True
        else:
            print(f"  ✗ TEX文件未生成")
            return False
            
    except Exception as e:
        print(f"  异常: {e}")
        import traceback
        traceback.print_exc()
        return False

def generate_xml(png_file):
    """生成XML文件"""
    base_name = os.path.splitext(png_file)[0]
    xml_file = f"{base_name}.xml"
    tex_filename = f"{base_name}.tex"
    
    # 手动构建XML字符串以获得精确格式
    xml_content = f'''<Atlas><Texture filename="{tex_filename}" /><Elements><Element name="{tex_filename}" u1="0" u2="1" v1="0" v2="1" /></Elements></Atlas>'''
    
    with open(xml_file, 'w', encoding='utf-8') as f:
        f.write(xml_content)
    
    return xml_file

def main():
    print("=" * 60)
    print("DST PNG to TEX Converter")
    print("作者：橙小幸B站 https://space.bilibili.com/389114232")
    print("GITHUB: https://github.com/Orangeluck888")
    print("禁止盗用")
    print("=" * 60)
    
    config = load_config()
    converter_path = get_texture_converter_path(config)
    
    if not converter_path:
        print("\n无法继续，请提供有效的TextureConverter.exe路径")
        input("按回车键退出...")
        return
    
    png_files = find_png_files()
    
    if not png_files:
        print("\n当前目录没有找到PNG文件")
        input("按回车键退出...")
        return
    
    print(f"\n找到 {len(png_files)} 个PNG文件:")
    for f in png_files:
        print(f"  - {f}")
    
    print("\n开始处理...")
    success_count = 0
    fail_count = 0
    
    for png_file in png_files:
        print(f"\n处理: {png_file}")
        
        # 调整尺寸
        if resize_image(png_file):
            print("  ✓ 已调整为256x256")
        else:
            print("  ✓ 尺寸已是256x256")
        
        # 转换为TEX
        if convert_to_tex(png_file, converter_path):
            print("  ✓ TEX转换成功")
            
            # 生成XML
            xml_file = generate_xml(png_file)
            print(f"  ✓ XML生成成功: {xml_file}")
            
            success_count += 1
        else:
            print("  ✗ TEX转换失败")
            fail_count += 1
    
    print("\n" + "=" * 60)
    print(f"处理完成！成功: {success_count}, 失败: {fail_count}")
    print("=" * 60)
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()
