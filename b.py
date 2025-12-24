from PIL import Image, ImageDraw, ImageFont
import os

def create_member_card(user_id, member_name=None, rank="REGULAR"):
    """個別の会員証を作成"""
    
    # ランク別の色設定
    rank_colors = {
        "GOLD": (255, 215, 0),
        "SILVER": (192, 192, 192),
        "REGULAR": (100, 149, 237)
    }
    
    bg_color = rank_colors.get(rank, (100, 149, 237))
    
    # 512x512の画像作成
    img = Image.new('RGB', (512, 512), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # 白い枠
    draw.rectangle([20, 20, 492, 492], outline=(255, 255, 255), width=5)
    
    # テキスト描画
    try:
        font_large = ImageFont.truetype("arial.ttf", 36)
        font_small = ImageFont.truetype("arial.ttf", 20)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # タイトル
    draw.text((256, 80), f"{rank} MEMBER", fill=(255, 255, 255),
              anchor='mm', font=font_large)
    
    # User ID（短縮表示）
    short_id = user_id.replace('usr_', '')[:8] + "..."
    draw.text((256, 350), short_id, fill=(255, 255, 255),
              anchor='mm', font=font_small)
    
    # 会員名（オプション）
    if member_name:
        draw.text((256, 200), member_name, fill=(255, 255, 255),
                  anchor='mm', font=font_large)
    
    # 保存
    filename = f"members/{user_id}.png"
    os.makedirs("members", exist_ok=True)
    img.save(filename)
    print(f"Created: {filename}")

# 使用例
create_member_card("usr_12345678-abcd-efgh-ijkl-mnopqrstuvwx", 
                   member_name="Player1", rank="GOLD")
create_member_card("usr_87654321-dcba-hgfe-lkji-xwvutsrqponm",
                   member_name="Player2", rank="REGULAR")