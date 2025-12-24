import os
import subprocess
import shutil
from datetime import datetime

class MemberCardManager:
    def __init__(self, repo_path="./vrchat-membercard"):
        self.repo_path = repo_path
        self.members_dir = os.path.join(repo_path, "members")
        self.invalid_card = os.path.join(repo_path, "invalid.png")
        
    def add_member(self, user_id, member_name=None, rank="REGULAR"):
        """新規会員を追加"""
        print(f"Adding member: {user_id}")
        
        # 会員証画像を作成
        os.chdir(self.repo_path)
        create_member_card(user_id, member_name, rank)
        
        # Git commit & push
        card_path = f"members/{user_id}.png"
        subprocess.run(["git", "add", card_path])
        subprocess.run(["git", "commit", "-m", f"Add member: {user_id}"])
        subprocess.run(["git", "push"])
        
        url = f"https://akaw1210.github.io/vrchat-membercard/members/{user_id}.png"
        print(f"Member added! URL: {url}")
        return url
    
    def revoke_member(self, user_id):
        """会員を無効化（統一無効画像で上書き）"""
        print(f"Revoking member: {user_id}")
        
        os.chdir(self.repo_path)
        member_card_path = f"members/{user_id}.png"
        
        # 統一無効画像でコピー
        shutil.copy(self.invalid_card, member_card_path)
        
        # Git commit & push
        subprocess.run(["git", "add", member_card_path])
        subprocess.run(["git", "commit", "-m", f"Revoke member: {user_id}"])
        subprocess.run(["git", "push"])
        
        print(f"Member revoked: {user_id}")
    
    def restore_member(self, user_id, member_name=None, rank="REGULAR"):
        """会員を再有効化（新しい会員証を再生成）"""
        print(f"Restoring member: {user_id}")
        self.add_member(user_id, member_name, rank)
    
    def list_members(self):
        """全会員をリスト表示"""
        os.chdir(self.members_dir)
        members = [f for f in os.listdir() if f.startswith('usr_')]
        return members

# 使用例
manager = MemberCardManager()

# 新規会員追加
manager.add_member("usr_12345678-abcd-efgh-ijkl-mnopqrstuvwx", 
                   "Player1", "GOLD")

# 会員無効化（統一無効画像で上書き）
manager.revoke_member("usr_12345678-abcd-efgh-ijkl-mnopqrstuvwx")

# 再有効化
manager.restore_member("usr_12345678-abcd-efgh-ijkl-mnopqrstuvwx",
                       "Player1", "GOLD")
