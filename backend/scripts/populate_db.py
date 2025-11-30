import sys
import os
from datetime import datetime, timedelta

# Add the backend directory to the path so we can import app modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, engine, Base
from app.models.user import User
from app.models.role import Role
from app.models.item import Item, ItemType, ItemStatus, Category
from app.models.claim import Claim, ClaimStatus
from app.models.report import Report
from app.models.item_image import ItemImage
from app.models.activity import UserActivity
from app.core.security import get_password_hash

def populate():
    db = SessionLocal()
    try:
        # Create Roles
        admin_role = db.query(Role).filter(Role.name == "admin").first()
        if not admin_role:
            admin_role = Role(name="admin", permissions={"all": True})
            db.add(admin_role)
        
        user_role = db.query(Role).filter(Role.name == "user").first()
        if not user_role:
            user_role = Role(name="user", permissions={"read": True, "write": True})
            db.add(user_role)
        
        db.commit()
        db.refresh(admin_role)
        db.refresh(user_role)

        # Create Categories
        categories = ["Electronics", "Wallet", "Keys", "Bag", "Jewelry", "Documents", "Pets", "Other"]
        cat_map = {}
        for cat_name in categories:
            cat = db.query(Category).filter(Category.name == cat_name).first()
            if not cat:
                cat = Category(name=cat_name, icon=cat_name.lower())
                db.add(cat)
            cat_map[cat_name] = cat
        
        db.commit()
        # Refresh categories to get IDs
        for name, cat in cat_map.items():
             db.refresh(cat)

        # Create Users
        users = []
        # Admin
        admin = db.query(User).filter((User.email == "admin@example.com") | (User.username == "admin")).first()
        if not admin:
            admin = User(
                email="admin@example.com",
                username="admin",
                hashed_password=get_password_hash("admin123"),
                full_name="Admin User",
                role_id=admin_role.id,
                is_active=True,
                is_verified=True
            )
            db.add(admin)
            users.append(admin)
        else:
            users.append(admin)
        
        # Regular User 1
        user1 = db.query(User).filter((User.email == "john@example.com") | (User.username == "johndoe")).first()
        if not user1:
            user1 = User(
                email="john@example.com",
                username="johndoe",
                hashed_password=get_password_hash("password123"),
                full_name="John Doe",
                role_id=user_role.id,
                is_active=True,
                is_verified=True
            )
            db.add(user1)
            users.append(user1)
        else:
            users.append(user1)

        # Regular User 2
        user2 = db.query(User).filter((User.email == "jane@example.com") | (User.username == "janedoe")).first()
        if not user2:
            user2 = User(
                email="jane@example.com",
                username="janedoe",
                hashed_password=get_password_hash("password123"),
                full_name="Jane Doe",
                role_id=user_role.id,
                is_active=True,
                is_verified=True
            )
            db.add(user2)
            users.append(user2)
        else:
            users.append(user2)
        
        db.commit()
        
        # Re-query users to ensure we have objects
        user1 = db.query(User).filter(User.username == "johndoe").first()
        user2 = db.query(User).filter(User.username == "janedoe").first()
        
        # Create Items with proper images
        items_data = [
            {
                "title": "Lost iPhone 13 Pro",
                "description": "Black iPhone 13 Pro with a clear case. Lost near Central Park. Has a small crack on the screen. Reward offered for return.",
                "type": ItemType.LOST,
                "status": ItemStatus.ACTIVE,
                "location": "Central Park, NY",
                "category": cat_map["Electronics"],
                "user": user1,
                "date_lost": datetime.now() - timedelta(days=2),
                "images": [
                    "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Found Brown Leather Wallet",
                "description": "Brown leather wallet found on the subway. Contains some cash, credit cards, and an ID. Please contact if this is yours.",
                "type": ItemType.FOUND,
                "status": ItemStatus.ACTIVE,
                "location": "Subway Station, NY",
                "category": cat_map["Wallet"],
                "user": user2,
                "date_lost": datetime.now() - timedelta(days=1),
                "images": [
                    "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1579014134953-1580d7f123f3?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Lost Car Keys with Keychain",
                "description": "Toyota car keys with a red keychain. Lost at the shopping mall. Very urgent - need to get home!",
                "type": ItemType.LOST,
                "status": ItemStatus.ACTIVE,
                "location": "Shopping Mall, Downtown",
                "category": cat_map["Keys"],
                "user": user1,
                "date_lost": datetime.now() - timedelta(days=5),
                "images": [
                    "https://images.unsplash.com/photo-1609587415882-97552f39c6c2?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1609587415882-97552f39c6c2?w=800&h=600&fit=crop&q=80"
                ]
            },
            {
                "title": "Found Blue Nike Backpack",
                "description": "Blue Nike backpack found in the library. Contains books, a laptop, and some personal items. Looking for the owner.",
                "type": ItemType.FOUND,
                "status": ItemStatus.ACTIVE,
                "location": "City Library, Main Branch",
                "category": cat_map["Bag"],
                "user": user2,
                "date_lost": datetime.now() - timedelta(hours=5),
                "images": [
                    "https://images.unsplash.com/photo-1614179689702-355944cd0918?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Lost Golden Retriever",
                "description": "Friendly golden retriever named Max. Last seen near the park. Wearing a blue collar with tags. Please help us find him!",
                "type": ItemType.LOST,
                "status": ItemStatus.ACTIVE,
                "location": "Riverside Park, NY",
                "category": cat_map["Pets"],
                "user": user1,
                "date_lost": datetime.now() - timedelta(days=1),
                "images": [
                    "https://images.unsplash.com/photo-1551717743-49959800b1f6?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1601758228041-f3b2795255f1?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Found Silver Watch",
                "description": "Silver wristwatch found at the coffee shop. Looks expensive. Please contact with description to claim.",
                "type": ItemType.FOUND,
                "status": ItemStatus.ACTIVE,
                "location": "Starbucks, 5th Avenue",
                "category": cat_map["Jewelry"],
                "user": user2,
                "date_lost": datetime.now() - timedelta(hours=12),
                "images": [
                    "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Lost Black Leather Handbag",
                "description": "Black leather handbag with gold hardware. Contains important documents and personal items. Reward for safe return.",
                "type": ItemType.LOST,
                "status": ItemStatus.ACTIVE,
                "location": "Grand Central Station",
                "category": cat_map["Bag"],
                "user": user1,
                "date_lost": datetime.now() - timedelta(days=3),
                "images": [
                    "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Found Set of House Keys",
                "description": "Set of house keys with a blue keychain found near the subway entrance. Multiple keys on the ring.",
                "type": ItemType.FOUND,
                "status": ItemStatus.ACTIVE,
                "location": "Main Street Subway Station",
                "category": cat_map["Keys"],
                "user": user2,
                "date_lost": datetime.now() - timedelta(hours=8),
                "images": [
                    "https://images.unsplash.com/photo-1609587415882-97552f39c6c2?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1609587415882-97552f39c6c2?w=800&h=600&fit=crop&q=80"
                ]
            },
            {
                "title": "Lost MacBook Pro",
                "description": "MacBook Pro 14-inch, Space Gray. Lost at the airport. Contains important work files. Please return if found.",
                "type": ItemType.LOST,
                "status": ItemStatus.ACTIVE,
                "location": "JFK Airport, Terminal 4",
                "category": cat_map["Electronics"],
                "user": user1,
                "date_lost": datetime.now() - timedelta(days=4),
                "images": [
                    "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&h=600&fit=crop"
                ]
            },
            {
                "title": "Found Passport and Documents",
                "description": "Passport and important documents found in a folder. Please contact immediately if these are yours.",
                "type": ItemType.FOUND,
                "status": ItemStatus.ACTIVE,
                "location": "Public Library, Reading Room",
                "category": cat_map["Documents"],
                "user": user2,
                "date_lost": datetime.now() - timedelta(hours=6),
                "images": [
                    "https://images.unsplash.com/photo-1450101499163-c8848c66ca85?w=800&h=600&fit=crop",
                    "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=800&h=600&fit=crop"
                ]
            }
        ]

        for item_data in items_data:
            # Check if item exists (simple check by title)
            existing = db.query(Item).filter(Item.title == item_data["title"]).first()
            if not existing:
                item = Item(
                    title=item_data["title"],
                    description=item_data["description"],
                    type=item_data["type"],
                    status=item_data["status"],
                    location=item_data["location"],
                    category_id=item_data["category"].id,
                    user_id=item_data["user"].id,
                    date_lost=item_data["date_lost"],
                    contact_method="email",
                    is_approved=True
                )
                db.add(item)
                db.flush() # Flush to get ID
                
                # Add images to the item
                images = item_data.get("images", [])
                for idx, image_url in enumerate(images):
                    image = ItemImage(
                        item_id=item.id,
                        image_url=image_url,
                        is_primary=(idx == 0),
                        upload_order=idx
                    )
                    db.add(image)
                
                # Add a fake claim for the found item
                if item.type == ItemType.FOUND and item.title == "Found Brown Leather Wallet":
                    claim = Claim(
                        item_id=item.id,
                        claimant_id=user1.id, # User1 claims User2's found item
                        status=ClaimStatus.PENDING,
                        proof_description="I lost a brown wallet with my ID in it. This matches the description perfectly.",
                        proof_image_url="https://images.unsplash.com/photo-1579014134953-1580d7f123f3?w=400&h=300&fit=crop"
                    )
                    db.add(claim)
        
        db.commit()
        print("Database populated successfully!")

    except Exception as e:
        print(f"Error populating database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    populate()
