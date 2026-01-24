import torch
import numpy as np
from PIL import Image, ImageDraw
import nodes
import folder_paths
import json
import os

class Hivision_ID_Photo_Layout:
    """
    AIFSH Hivision ID Photos - 证件照排版布局节点
    支持自定义相纸尺寸和排版布局
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_img": ("IMAGE",),
                "paper_width": ("INT", {
                    "default": 2480,
                    "min": 100,
                    "max": 10000,
                    "step": 10,
                    "display": "number"
                }),
                "paper_height": ("INT", {
                    "default": 3508,
                    "min": 100,
                    "max": 10000,
                    "step": 10,
                    "display": "number"
                }),
                "photo_width": ("INT", {
                    "default": 413,
                    "min": 10,
                    "max": 5000,
                    "step": 1,
                    "display": "number"
                }),
                "photo_height": ("INT", {
                    "default": 579,
                    "min": 10,
                    "max": 5000,
                    "step": 1,
                    "display": "number"
                }),
                "rows": ("INT", {
                    "default": 4,
                    "min": 1,
                    "max": 20,
                    "step": 1,
                    "display": "number"
                }),
                "cols": ("INT", {
                    "default": 3,
                    "min": 1,
                    "max": 20,
                    "step": 1,
                    "display": "number"
                }),
                "horizontal_spacing": ("INT", {
                    "default": 20,
                    "min": 0,
                    "max": 500,
                    "step": 1,
                    "display": "number"
                }),
                "vertical_spacing": ("INT", {
                    "default": 20,
                    "min": 0,
                    "max": 500,
                    "step": 1,
                    "display": "number"
                }),
                "margin": ("INT", {
                    "default": 50,
                    "min": 0,
                    "max": 500,
                    "step": 1,
                    "display": "number"
                }),
                "orientation": (["horizontal", "vertical"], {
                    "default": "vertical"
                }),
                "bg_color": (["white", "gray", "transparent"], {
                    "default": "white"
                }),
                "show_grid": ("BOOLEAN", {
                    "default": False
                }),
                "grid_color": ("STRING", {
                    "default": "#000000",
                    "multiline": False
                }),
                "grid_thickness": ("INT", {
                    "default": 1,
                    "min": 1,
                    "max": 10,
                    "step": 1
                }),
            },
            "optional": {
                "normal_params": ("DICT", {"default": None}),
            }
        }
    
    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("image", "layout_info")
    FUNCTION = "create_layout"
    CATEGORY = "AIFSH/Hivision_ID_Photos"
    
    def __init__(self):
        pass
    
    def create_layout(self, input_img, paper_width, paper_height, photo_width, photo_height,
                     rows, cols, horizontal_spacing, vertical_spacing, margin,
                     orientation, bg_color, show_grid, grid_color, grid_thickness, normal_params=None):
        
        # 获取输入图像的批次大小
        batch_size = input_img.shape[0]
        if batch_size > 1:
            # 如果有多张图片，使用第一张进行排版
            input_img = input_img[0:1]
        
        # 从tensor转换为PIL图像
        img_tensor = input_img[0]
        img_array = (img_tensor.cpu().numpy() * 255).astype(np.uint8)
        if img_array.shape[2] == 4:  # RGBA
            photo_img = Image.fromarray(img_array, 'RGBA')
        else:  # RGB
            photo_img = Image.fromarray(img_array, 'RGB')
        
        # 调整证件照尺寸
        photo_img = photo_img.resize((photo_width, photo_height), Image.Resampling.LANCZOS)
        
        # 根据方向确定实际的行列数
        if orientation == "horizontal":
            # 横版：交换行列数
            actual_rows = cols
            actual_cols = rows
        else:
            # 竖版：保持原行列数
            actual_rows = rows
            actual_cols = cols
        
        # 计算总宽度和高度（包括边距）
        total_width = actual_cols * photo_width + (actual_cols - 1) * horizontal_spacing + 2 * margin
        total_height = actual_rows * photo_height + (actual_rows - 1) * vertical_spacing + 2 * margin
        
        # 创建相纸背景
        if bg_color == "white":
            background = Image.new('RGB', (paper_width, paper_height), (255, 255, 255))
        elif bg_color == "gray":
            background = Image.new('RGB', (paper_width, paper_height), (240, 240, 240))
        else:  # transparent
            background = Image.new('RGBA', (paper_width, paper_height), (0, 0, 0, 0))
        
        # 计算开始位置（居中放置）
        start_x = (paper_width - total_width) // 2
        start_y = (paper_height - total_height) // 2
        
        # 确保开始位置不小于0
        start_x = max(0, start_x)
        start_y = max(0, start_y)
        
        # 创建绘图对象用于绘制网格
        if show_grid:
            draw = ImageDraw.Draw(background)
        
        # 排布照片
        for row in range(actual_rows):
            for col in range(actual_cols):
                # 计算当前照片位置
                x = start_x + margin + col * (photo_width + horizontal_spacing)
                y = start_y + margin + row * (photo_height + vertical_spacing)
                
                # 粘贴照片
                if photo_img.mode == 'RGBA':
                    background.paste(photo_img, (x, y), photo_img)
                else:
                    background.paste(photo_img, (x, y))
                
                # 绘制网格
                if show_grid:
                    # 绘制照片边框
                    draw.rectangle(
                        [x, y, x + photo_width, y + photo_height],
                        outline=grid_color,
                        width=grid_thickness
                    )
        
        # 绘制总布局边框
        if show_grid and start_x > 0 and start_y > 0:
            draw.rectangle(
                [start_x, start_y, start_x + total_width, start_y + total_height],
                outline=grid_color,
                width=grid_thickness * 2
            )
        
        # 转换回tensor格式
        background_array = np.array(background).astype(np.float32) / 255.0
        
        if background_array.shape[2] == 4:  # RGBA
            background_tensor = torch.from_numpy(background_array)[None, :, :, :]
        else:  # RGB
            background_tensor = torch.from_numpy(background_array)[None, :, :, :]
            if background_tensor.shape[3] == 3:
                background_tensor = background_tensor.permute(0, 3, 1, 2)
                background_tensor = background_tensor.permute(0, 2, 3, 1)
        
        # 创建布局信息文本
        layout_info = json.dumps({
            "paper_size": f"{paper_width}x{paper_height}",
            "photo_size": f"{photo_width}x{photo_height}",
            "layout": f"{actual_rows}x{actual_cols}",
            "orientation": orientation,
            "spacing": f"{horizontal_spacing}x{vertical_spacing}",
            "margin": margin,
            "total_photos": actual_rows * actual_cols,
            "background_color": bg_color
        }, ensure_ascii=False, indent=2)
        
        return (background_tensor, layout_info)
    
    @classmethod
    def IS_CHANGED(cls, **kwargs):
        return float("nan")

# 节点注册
NODE_CLASS_MAPPINGS = {
    "Hivision_ID_Photo_Layout": Hivision_ID_Photo_Layout
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Hivision_ID_Photo_Layout": "Hivision ID Photo Layout"
}