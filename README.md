# Hivision ID Photo Layout Node for ComfyUI

一个用于证件照排版布局的ComfyUI自定义节点，支持自定义相纸尺寸和排版布局。

## 功能特性

- ✅ 自定义相纸尺寸（宽度和高度）
- ✅ 横版/竖版切换
- ✅ 自定义行列数控制
- ✅ 水平和垂直间距控制
- ✅ 边距设置
- ✅ 多种背景颜色选择
- ✅ 网格显示选项
- ✅ 布局信息输出

## 安装方法

1. 将本文件夹复制到ComfyUI的`custom_nodes`目录下
2. 重启ComfyUI
3. 在节点浏览器中找到 `AIFSH/Hivision_ID_Photos` 类别

## 输入参数说明

### 主要参数
- `input_img`: 输入的证件照图像
- `paper_width`: 相纸宽度（像素）
- `paper_height`: 相纸高度（像素）
- `photo_width`: 单张证件照宽度（像素）
- `photo_height`: 单张证件照高度（像素）
- `rows`: 竖排数量（行数）
- `cols`: 横排数量（列数）
- `orientation`: 排版方向（horizontal/vertical）

### 间距参数
- `horizontal_spacing`: 水平间距（像素）
- `vertical_spacing`: 垂直间距（像素）
- `margin`: 边距（像素）

### 样式参数
- `bg_color`: 背景颜色（white/gray/transparent）
- `show_grid`: 是否显示网格
- `grid_color`: 网格颜色
- `grid_thickness`: 网格线粗细

### 可选参数
- `normal_params`: 额外的参数字典

## 输出
- `image`: 排版后的图像
- `layout_info`: JSON格式的布局信息

## 使用示例

1. 连接证件照生成节点到`input_img`
2. 设置相纸尺寸（如A4：2480x3508）
3. 设置证件照尺寸（如1寸：413x579）
4. 设置排版布局（如4行3列）
5. 根据需要调整间距和边距
6. 选择横版或竖版布局

## 预设值参考

### 常见证件照尺寸
- 1寸：413x579像素（2.5x3.5cm，300dpi）
- 2寸：626x826像素（3.5x4.5cm，300dpi）
- 小1寸：354x472像素
- 小2寸：567x756像素

### 常见相纸尺寸（300dpi）
- A4：2480x3508像素
- 6寸：1800x1200像素
- 5寸：1500x1050像素

## 许可证

MIT License