# DST PNG to TEX Converter

饥荒联机版PNG转TEX和XML工具

## 作者信息
- 作者：橙小幸B站 https://space.bilibili.com/389114232
- GITHUB: https://github.com/Orangeluck888
- 禁止盗用

## 功能
- 自动扫描当前目录的PNG文件
- 自动调整图片为256x256尺寸
- 转换PNG为TEX格式
- 自动生成对应的XML文件
- 记住TextureConverter.exe路径

## 使用方法

### 方式1：Python脚本运行
1. 安装依赖：`pip install -r requirements.txt`
2. 将PNG文件放在工具目录
3. 运行：`python src/main.py` 或双击 `run.bat`
4. 首次使用需要指定TextureConverter.exe路径

### 方式2：EXE运行
1. 打包：运行 `build.bat`
2. 在dist文件夹找到生成的EXE
3. 将EXE和PNG文件放在同一目录
4. 双击EXE运行

## 配置文件
工具会自动创建 `config.json` 保存TextureConverter.exe路径，下次使用无需重新配置。
