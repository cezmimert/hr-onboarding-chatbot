"""
Fake Authentication System
Kullanıcı bilgilerini JSON formatında tutar ve rol/departman bilgilerini döner.
"""

from typing import Optional

FAKE_USERS = {
    "elif.kara@company.com": {
        "department": "Pricing",
        "role": "Junior",
        "full_name": "Elif Kara",
        "password": "demo123"  # Demo amaçlı
    },
    "cem.yildiz@company.com": {
        "department": "IT",
        "role": "Senior",
        "full_name": "Cem Yıldız",
        "password": "demo123"
    },
    "ayse.demir@company.com": {
        "department": "Pricing",
        "role": "Senior",
        "full_name": "Ayşe Demir",
        "password": "demo123"
    },
    "mehmet.kaya@company.com": {
        "department": "IT",
        "role": "Junior",
        "full_name": "Mehmet Kaya",
        "password": "demo123"
    }
}


def authenticate_user(email: str, password: str) -> Optional[dict]:
    """
    Kullanıcıyı doğrular ve bilgilerini döner.
    
    Args:
        email: Kullanıcı e-posta adresi
        password: Kullanıcı şifresi
        
    Returns:
        Kullanıcı bilgileri dict veya None
    """
    user = FAKE_USERS.get(email)
    if user and user.get("password") == password:
        return {
            "email": email,
            "department": user["department"],
            "role": user["role"],
            "full_name": user["full_name"],
            "role_key": f"{user['role']}_{user['department']}"  # "Junior_Pricing", "Senior_IT" gibi
        }
    return None


def get_user_by_email(email: str) -> Optional[dict]:
    """
    E-posta ile kullanıcı bilgilerini döner (şifre kontrolü olmadan).
    Session yönetimi için kullanılabilir.
    """
    user = FAKE_USERS.get(email)
    if user:
        return {
            "email": email,
            "department": user["department"],
            "role": user["role"],
            "full_name": user["full_name"],
            "role_key": f"{user['role']}_{user['department']}"
        }
    return None


