import requests
import sys
from datetime import datetime
import json

class HealthyEatingBlogAPITester:
    def __init__(self, base_url="https://7bd52c76-3131-472c-9ae1-16111d0c1015.preview.emergentagent.com"):
        self.base_url = base_url
        self.tests_run = 0
        self.tests_passed = 0
        self.blog_post_ids = []

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers)

            print(f"   Status Code: {response.status_code}")
            
            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Expected {expected_status}, got {response.status_code}")
                
                # Try to parse JSON response
                try:
                    response_data = response.json()
                    if isinstance(response_data, list):
                        print(f"   Response: List with {len(response_data)} items")
                    elif isinstance(response_data, dict):
                        print(f"   Response keys: {list(response_data.keys())}")
                    return True, response_data
                except:
                    return True, response.text
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error: {error_data}")
                except:
                    print(f"   Error: {response.text}")
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Network Error: {str(e)}")
            return False, {}

    def test_health_endpoint(self):
        """Test health check endpoint"""
        success, response = self.run_test(
            "Health Check",
            "GET",
            "api/health",
            200
        )
        if success and isinstance(response, dict):
            if response.get('status') == 'healthy':
                print("   ✅ Health status is healthy")
                return True
            else:
                print(f"   ❌ Unexpected health status: {response.get('status')}")
        return success

    def test_get_all_blog_posts(self):
        """Test getting all blog posts"""
        success, response = self.run_test(
            "Get All Blog Posts",
            "GET",
            "api/blog-posts",
            200
        )
        if success and isinstance(response, list):
            print(f"   ✅ Found {len(response)} blog posts")
            # Store blog post IDs for later tests
            self.blog_post_ids = [post.get('id') for post in response if post.get('id')]
            print(f"   Blog post IDs: {self.blog_post_ids}")
            
            # Validate blog post structure
            if len(response) > 0:
                first_post = response[0]
                required_fields = ['id', 'title', 'content', 'excerpt', 'author', 'featured_image', 'tags', 'created_at']
                missing_fields = [field for field in required_fields if field not in first_post]
                if missing_fields:
                    print(f"   ❌ Missing fields in blog post: {missing_fields}")
                    return False
                else:
                    print("   ✅ Blog post structure is valid")
            return True
        return success

    def test_get_single_blog_post(self):
        """Test getting a single blog post by ID"""
        if not self.blog_post_ids:
            print("   ⚠️  No blog post IDs available, skipping single post test")
            return True
            
        post_id = self.blog_post_ids[0]
        success, response = self.run_test(
            f"Get Single Blog Post (ID: {post_id})",
            "GET",
            f"api/blog-posts/{post_id}",
            200
        )
        if success and isinstance(response, dict):
            if response.get('id') == post_id:
                print("   ✅ Retrieved correct blog post")
                # Check if products are included
                if 'products' in response and len(response['products']) > 0:
                    print(f"   ✅ Blog post has {len(response['products'])} products")
                return True
            else:
                print(f"   ❌ Retrieved wrong blog post ID: {response.get('id')}")
        return success

    def test_get_nonexistent_blog_post(self):
        """Test getting a non-existent blog post"""
        fake_id = "non-existent-id-12345"
        success, response = self.run_test(
            f"Get Non-existent Blog Post",
            "GET",
            f"api/blog-posts/{fake_id}",
            404
        )
        if success:
            print("   ✅ Correctly returned 404 for non-existent post")
        return success

    def test_search_blog_posts(self):
        """Test searching blog posts"""
        # Test search for "olive oil"
        success1, response1 = self.run_test(
            "Search Blog Posts - 'olive oil'",
            "GET",
            "api/blog-posts/search/olive oil",
            200
        )
        
        # Test search for "quinoa"
        success2, response2 = self.run_test(
            "Search Blog Posts - 'quinoa'",
            "GET",
            "api/blog-posts/search/quinoa",
            200
        )
        
        # Test search for non-existent term
        success3, response3 = self.run_test(
            "Search Blog Posts - 'nonexistent'",
            "GET",
            "api/blog-posts/search/nonexistent",
            200
        )
        
        if success1 and isinstance(response1, list):
            print(f"   ✅ Olive oil search returned {len(response1)} results")
        if success2 and isinstance(response2, list):
            print(f"   ✅ Quinoa search returned {len(response2)} results")
        if success3 and isinstance(response3, list):
            print(f"   ✅ Non-existent search returned {len(response3)} results")
            
        return success1 and success2 and success3

    def test_get_products(self):
        """Test getting all products"""
        success, response = self.run_test(
            "Get All Products",
            "GET",
            "api/products",
            200
        )
        if success and isinstance(response, list):
            print(f"   ✅ Found {len(response)} products")
            
            # Validate product structure
            if len(response) > 0:
                first_product = response[0]
                required_fields = ['id', 'name', 'description', 'image_url', 'external_purchase_url', 'category']
                missing_fields = [field for field in required_fields if field not in first_product]
                if missing_fields:
                    print(f"   ❌ Missing fields in product: {missing_fields}")
                    return False
                else:
                    print("   ✅ Product structure is valid")
                    
                # Check if external URLs are valid format
                for product in response:
                    if not product.get('external_purchase_url', '').startswith('http'):
                        print(f"   ❌ Invalid external URL for product {product.get('name')}")
                        return False
                print("   ✅ All product external URLs are valid")
            return True
        return success

    def test_create_blog_post(self):
        """Test creating a new blog post"""
        new_post_data = {
            "title": "Test Blog Post",
            "content": "<p>This is a test blog post content.</p>",
            "excerpt": "This is a test excerpt for the blog post.",
            "author": "Test Author",
            "featured_image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4",
            "products": [],
            "tags": ["test", "api"],
            "read_time": 3
        }
        
        success, response = self.run_test(
            "Create New Blog Post",
            "POST",
            "api/blog-posts",
            200,  # FastAPI typically returns 200 for successful POST, not 201
            data=new_post_data
        )
        
        if success and isinstance(response, dict):
            if response.get('title') == new_post_data['title']:
                print("   ✅ Blog post created successfully")
                return True
            else:
                print(f"   ❌ Created post title mismatch: {response.get('title')}")
        return success

def main():
    print("🚀 Starting Healthy Eating Blog API Tests")
    print("=" * 60)
    
    # Initialize tester
    tester = HealthyEatingBlogAPITester()
    
    # Run all tests
    tests = [
        tester.test_health_endpoint,
        tester.test_get_all_blog_posts,
        tester.test_get_single_blog_post,
        tester.test_get_nonexistent_blog_post,
        tester.test_search_blog_posts,
        tester.test_get_products,
        tester.test_create_blog_post
    ]
    
    for test in tests:
        try:
            test()
        except Exception as e:
            print(f"❌ Test failed with exception: {str(e)}")
            tester.tests_run += 1
    
    # Print final results
    print("\n" + "=" * 60)
    print(f"📊 FINAL RESULTS")
    print(f"Tests Run: {tester.tests_run}")
    print(f"Tests Passed: {tester.tests_passed}")
    print(f"Tests Failed: {tester.tests_run - tester.tests_passed}")
    print(f"Success Rate: {(tester.tests_passed/tester.tests_run)*100:.1f}%")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed!")
        return 0
    else:
        print("⚠️  Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())