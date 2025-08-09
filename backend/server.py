from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from pydantic import BaseModel, Field
from typing import List, Optional
import os
from datetime import datetime
import uuid
from bson import ObjectId

app = FastAPI(title="Healthy Eating Blog API")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB Connection
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = MongoClient(MONGO_URL)
db = client.healthy_eating_blog

# Pydantic Models
class Product(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    image_url: str
    external_purchase_url: str
    price: Optional[str] = None
    category: str

class BlogPost(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    content: str
    excerpt: str
    author: str
    featured_image: str
    products: List[Product] = []
    tags: List[str] = []
    created_at: datetime = Field(default_factory=datetime.now)
    read_time: int = 5

class BlogPostCreate(BaseModel):
    title: str
    content: str
    excerpt: str
    author: str
    featured_image: str
    products: List[Product] = []
    tags: List[str] = []
    read_time: int = 5

# Initialize with sample data
async def init_sample_data():
    # Check if data already exists
    if db.blog_posts.count_documents({}) > 0:
        return
    
    # Sample products
    sample_products = [
        {
            "id": str(uuid.uuid4()),
            "name": "Extra Virgin Olive Oil",
            "description": "Premium cold-pressed olive oil from Mediterranean olives",
            "image_url": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzV8MHwxfHNlYXJjaHwxfHxvbGl2ZSUyMG9pbHxlbnwwfHx8fDE3NTQ3MDk4OTV8MA&ixlib=rb-4.1.0&q=85",
            "external_purchase_url": "https://amazon.com",
            "price": "$24.99",
            "category": "Oils"
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Organic Quinoa",
            "description": "Premium organic quinoa grains, perfect protein source",
            "image_url": "https://images.unsplash.com/photo-1586201375799-47cd24c3f595?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHwxfHxxdWlub2F8ZW58MHx8fHwxNzU0NzA5OTAwfDA&ixlib=rb-4.1.0&q=85",
            "external_purchase_url": "https://amazon.com",
            "price": "$19.99",
            "category": "Grains"
        }
    ]
    
    # Sample blog posts
    sample_posts = [
        {
            "id": str(uuid.uuid4()),
            "title": "The Health Benefits of Extra Virgin Olive Oil",
            "content": """<div class="prose prose-lg">
                <p>Extra virgin olive oil is more than just a cooking ingredient – it's a cornerstone of healthy eating that has been cherished for thousands of years. Rich in monounsaturated fats and powerful antioxidants, this liquid gold offers incredible health benefits that make it an essential part of any nutritious diet.</p>
                
                <h3>What Makes Extra Virgin Olive Oil Special?</h3>
                <p>Unlike regular olive oil, extra virgin olive oil is cold-pressed from fresh olives without any chemical processing. This gentle extraction method preserves the oil's natural antioxidants, vitamins, and beneficial compounds that give it both its distinctive flavor and remarkable health properties.</p>
                
                <h3>Key Health Benefits</h3>
                <ul>
                    <li><strong>Heart Health:</strong> Rich in monounsaturated fats that help reduce bad cholesterol</li>
                    <li><strong>Anti-inflammatory:</strong> Contains oleocanthal, a natural anti-inflammatory compound</li>
                    <li><strong>Brain Health:</strong> May help protect against cognitive decline</li>
                    <li><strong>Antioxidant Power:</strong> Loaded with vitamin E and polyphenols</li>
                </ul>
                
                <h3>How to Use It</h3>
                <p>Use extra virgin olive oil for drizzling over salads, finishing dishes, and low-heat cooking. For high-heat cooking, save your premium EVOO and use regular olive oil instead to preserve those delicate beneficial compounds.</p>
            </div>""",
            "excerpt": "Discover why extra virgin olive oil is considered liquid gold for your health, packed with antioxidants and heart-healthy monounsaturated fats.",
            "author": "Dr. Sarah Martinez",
            "featured_image": "https://images.unsplash.com/photo-1610547939489-73202bc6afda?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzV8MHwxfHNlYXJjaHwzfHxvbGl2ZSUyMG9pbHxlbnwwfHx8fDE3NTQ3MDk4OTV8MA&ixlib=rb-4.1.0&q=85",
            "products": [sample_products[0]],
            "tags": ["olive oil", "heart health", "antioxidants", "Mediterranean diet"],
            "created_at": datetime.now(),
            "read_time": 4
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Quinoa: The Complete Protein Superfood",
            "content": """<div class="prose prose-lg">
                <p>Quinoa has earned its reputation as a superfood, and for good reason. This ancient grain from South America is one of the few plant foods that provides all nine essential amino acids, making it a complete protein source that rivals animal products.</p>
                
                <h3>Nutritional Powerhouse</h3>
                <p>One cup of cooked quinoa contains about 8 grams of protein, 5 grams of fiber, and essential nutrients like iron, magnesium, and folate. It's also naturally gluten-free, making it perfect for those with celiac disease or gluten sensitivity.</p>
                
                <h3>Health Benefits</h3>
                <ul>
                    <li><strong>Complete Protein:</strong> Contains all essential amino acids your body needs</li>
                    <li><strong>High Fiber:</strong> Supports digestive health and helps maintain stable blood sugar</li>
                    <li><strong>Rich in Minerals:</strong> Excellent source of iron, magnesium, and phosphorus</li>
                    <li><strong>Gluten-Free:</strong> Safe for those with gluten sensitivities</li>
                </ul>
                
                <h3>Cooking Tips</h3>
                <p>Rinse quinoa before cooking to remove its natural coating called saponin, which can taste bitter. Use a 2:1 ratio of liquid to quinoa, and simmer for 15 minutes until the grains are fluffy and the white germ ring is visible.</p>
                
                <h3>Delicious Ways to Enjoy Quinoa</h3>
                <p>Try quinoa in Buddha bowls, salads, soups, or even breakfast porridge. Its mild, nutty flavor pairs well with both sweet and savory ingredients, making it incredibly versatile for any meal of the day.</p>
            </div>""",
            "excerpt": "Learn why quinoa is considered the ultimate superfood, offering complete protein and essential nutrients in every serving.",
            "author": "Chef Maria Rodriguez",
            "featured_image": "https://images.unsplash.com/photo-1615865417491-9941019fbc00?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHwyfHxxdWlub2F8ZW58MHx8fHwxNzU0NzA5OTAwfDA&ixlib=rb-4.1.0&q=85",
            "products": [sample_products[1]],
            "tags": ["quinoa", "protein", "superfood", "gluten-free", "nutrition"],
            "created_at": datetime.now(),
            "read_time": 6
        }
    ]
    
    # Insert sample data
    db.blog_posts.insert_many(sample_posts)
    db.products.insert_many(sample_products)

@app.on_event("startup")
async def startup_event():
    await init_sample_data()

# API Endpoints
@app.get("/api/blog-posts", response_model=List[BlogPost])
async def get_blog_posts():
    posts = list(db.blog_posts.find())
    for post in posts:
        if '_id' in post:
            del post['_id']
    return posts

@app.get("/api/blog-posts/{post_id}", response_model=BlogPost)
async def get_blog_post(post_id: str):
    post = db.blog_posts.find_one({"id": post_id})
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    if '_id' in post:
        del post['_id']
    return post

@app.get("/api/blog-posts/search/{query}")
async def search_blog_posts(query: str):
    posts = list(db.blog_posts.find({
        "$or": [
            {"title": {"$regex": query, "$options": "i"}},
            {"content": {"$regex": query, "$options": "i"}},
            {"tags": {"$in": [{"$regex": query, "$options": "i"}]}}
        ]
    }))
    for post in posts:
        if '_id' in post:
            del post['_id']
    return posts

@app.post("/api/blog-posts", response_model=BlogPost)
async def create_blog_post(post: BlogPostCreate):
    new_post = BlogPost(**post.dict())
    db.blog_posts.insert_one(new_post.dict())
    return new_post

@app.get("/api/products", response_model=List[Product])
async def get_products():
    products = list(db.products.find())
    for product in products:
        if '_id' in product:
            del product['_id']
    return products

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "message": "Healthy Eating Blog API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)