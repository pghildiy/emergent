import React, { useState, useEffect } from 'react';
import { Search, Clock, ExternalLink, Heart, Leaf, Star } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from './components/ui/card';
import { Button } from './components/ui/button';
import { Input } from './components/ui/input';
import { Badge } from './components/ui/badge';
import './App.css';

function App() {
  const [blogPosts, setBlogPosts] = useState([]);
  const [selectedPost, setSelectedPost] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(true);

  const backendUrl = process.env.REACT_APP_BACKEND_URL || '';

  useEffect(() => {
    fetchBlogPosts();
  }, []);

  const fetchBlogPosts = async () => {
    try {
      const response = await fetch(`${backendUrl}/api/blog-posts`);
      const posts = await response.json();
      setBlogPosts(posts);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching blog posts:', error);
      setLoading(false);
    }
  };

  const handleSearch = async (query) => {
    setSearchQuery(query);
    if (query.trim() === '') {
      fetchBlogPosts();
      return;
    }

    try {
      const response = await fetch(`${backendUrl}/api/blog-posts/search/${encodeURIComponent(query)}`);
      const posts = await response.json();
      setBlogPosts(posts);
    } catch (error) {
      console.error('Error searching blog posts:', error);
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-green-600 mx-auto mb-4"></div>
          <p className="text-green-800 font-medium">Loading healthy recipes...</p>
        </div>
      </div>
    );
  }

  if (selectedPost) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-100">
        {/* Header */}
        <header className="bg-white/80 backdrop-blur-sm shadow-sm sticky top-0 z-50">
          <div className="max-w-6xl mx-auto px-6 py-4">
            <div className="flex items-center justify-between">
              <button
                onClick={() => setSelectedPost(null)}
                className="flex items-center gap-2 text-green-700 hover:text-green-900 transition-colors font-semibold"
              >
                <Leaf className="h-5 w-5" />
                Healthy Eating Blog
              </button>
              <Button 
                onClick={() => setSelectedPost(null)}
                variant="outline"
                className="border-green-200 text-green-700 hover:bg-green-50"
              >
                ← Back to Posts
              </Button>
            </div>
          </div>
        </header>

        {/* Article Content */}
        <article className="max-w-4xl mx-auto px-6 py-12">
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
            {/* Featured Image */}
            <div className="aspect-video w-full overflow-hidden">
              <img
                src={selectedPost.featured_image}
                alt={selectedPost.title}
                className="w-full h-full object-cover"
              />
            </div>

            <div className="p-8">
              {/* Article Header */}
              <div className="mb-8">
                <h1 className="text-4xl font-bold text-gray-900 mb-4 leading-tight">
                  {selectedPost.title}
                </h1>
                
                <div className="flex items-center gap-6 text-sm text-gray-600 mb-6">
                  <span>By {selectedPost.author}</span>
                  <span>•</span>
                  <span>{formatDate(selectedPost.created_at)}</span>
                  <span>•</span>
                  <div className="flex items-center gap-1">
                    <Clock className="h-4 w-4" />
                    <span>{selectedPost.read_time} min read</span>
                  </div>
                </div>

                <div className="flex flex-wrap gap-2">
                  {selectedPost.tags.map((tag, index) => (
                    <Badge key={index} variant="secondary" className="bg-green-100 text-green-800">
                      {tag}
                    </Badge>
                  ))}
                </div>
              </div>

              {/* Article Content */}
              <div 
                className="prose prose-lg max-w-none mb-12"
                dangerouslySetInnerHTML={{ __html: selectedPost.content }}
              />

              {/* Featured Products */}
              {selectedPost.products && selectedPost.products.length > 0 && (
                <div className="border-t pt-8">
                  <h3 className="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2">
                    <Star className="h-6 w-6 text-amber-500" />
                    Featured Products
                  </h3>
                  
                  <div className="grid md:grid-cols-2 gap-6">
                    {selectedPost.products.map((product, index) => (
                      <Card key={index} className="overflow-hidden hover:shadow-lg transition-all duration-300 border-green-100">
                        <div className="aspect-square w-full overflow-hidden">
                          <img
                            src={product.image_url}
                            alt={product.name}
                            className="w-full h-full object-cover hover:scale-105 transition-transform duration-500"
                          />
                        </div>
                        <CardContent className="p-6">
                          <h4 className="font-semibold text-lg text-gray-900 mb-2">
                            {product.name}
                          </h4>
                          <p className="text-gray-600 mb-4">{product.description}</p>
                          <div className="flex items-center justify-between">
                            <span className="text-2xl font-bold text-green-600">
                              {product.price}
                            </span>
                            <Button 
                              onClick={() => window.open(product.external_purchase_url, '_blank')}
                              className="bg-green-600 hover:bg-green-700 text-white flex items-center gap-2"
                            >
                              Buy Now <ExternalLink className="h-4 w-4" />
                            </Button>
                          </div>
                        </CardContent>
                      </Card>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        </article>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-100">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm shadow-sm sticky top-0 z-50">
        <div className="max-w-6xl mx-auto px-6 py-6">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div className="flex items-center gap-3">
              <div className="bg-green-600 p-2 rounded-xl">
                <Leaf className="h-6 w-6 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">Healthy Eating Blog</h1>
                <p className="text-gray-600">Discover nutritious ingredients for a healthier you</p>
              </div>
            </div>

            {/* Search */}
            <div className="relative w-full md:w-96">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-5 w-5" />
              <Input
                type="text"
                placeholder="Search healthy recipes and tips..."
                className="pl-10 pr-4 py-2 w-full border-green-200 focus:border-green-400 focus:ring-green-400"
                value={searchQuery}
                onChange={(e) => handleSearch(e.target.value)}
              />
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="relative py-20 px-6">
        <div className="max-w-6xl mx-auto text-center">
          <div className="bg-white/60 backdrop-blur-sm rounded-3xl p-12 shadow-xl">
            <h2 className="text-5xl font-bold text-gray-900 mb-6 leading-tight">
              Nourish Your Body with
              <span className="text-green-600 block">Nature's Best</span>
            </h2>
            <p className="text-xl text-gray-700 mb-8 max-w-3xl mx-auto leading-relaxed">
              Discover the health benefits of premium ingredients like extra virgin olive oil and quinoa. 
              Learn how to incorporate these superfoods into your daily meals for optimal nutrition.
            </p>
            <div className="flex items-center justify-center gap-8 text-sm text-gray-600">
              <div className="flex items-center gap-2">
                <Heart className="h-5 w-5 text-red-500" />
                <span>Heart Healthy</span>
              </div>
              <div className="flex items-center gap-2">
                <Leaf className="h-5 w-5 text-green-500" />
                <span>Natural Ingredients</span>
              </div>
              <div className="flex items-center gap-2">
                <Star className="h-5 w-5 text-amber-500" />
                <span>Expert Approved</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Blog Posts */}
      <section className="max-w-6xl mx-auto px-6 pb-20">
        <div className="mb-12 text-center">
          <h3 className="text-3xl font-bold text-gray-900 mb-4">Latest Articles</h3>
          <p className="text-gray-600 text-lg">Expert insights on healthy eating and premium ingredients</p>
        </div>

        {blogPosts.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-500 text-lg">No blog posts found matching your search.</p>
          </div>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
            {blogPosts.map((post) => (
              <Card 
                key={post.id} 
                className="overflow-hidden hover:shadow-2xl transition-all duration-500 cursor-pointer group border-green-100 bg-white/80 backdrop-blur-sm"
                onClick={() => setSelectedPost(post)}
              >
                <div className="aspect-video w-full overflow-hidden">
                  <img
                    src={post.featured_image}
                    alt={post.title}
                    className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"
                  />
                </div>
                
                <CardContent className="p-6">
                  <div className="flex items-center gap-2 text-sm text-gray-500 mb-3">
                    <Clock className="h-4 w-4" />
                    <span>{post.read_time} min read</span>
                    <span>•</span>
                    <span>{formatDate(post.created_at)}</span>
                  </div>
                  
                  <h3 className="font-bold text-xl text-gray-900 mb-3 group-hover:text-green-600 transition-colors line-clamp-2">
                    {post.title}
                  </h3>
                  
                  <p className="text-gray-600 mb-4 line-clamp-3">
                    {post.excerpt}
                  </p>
                  
                  <div className="flex items-center justify-between">
                    <div className="flex flex-wrap gap-1">
                      {post.tags.slice(0, 2).map((tag, index) => (
                        <Badge key={index} variant="secondary" className="text-xs bg-green-100 text-green-700">
                          {tag}
                        </Badge>
                      ))}
                    </div>
                    <span className="text-sm text-green-600 font-medium group-hover:translate-x-1 transition-transform">
                      Read More →
                    </span>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        )}
      </section>

      {/* Footer */}
      <footer className="bg-white/80 backdrop-blur-sm border-t border-green-100">
        <div className="max-w-6xl mx-auto px-6 py-12">
          <div className="text-center">
            <div className="flex items-center justify-center gap-2 mb-4">
              <Leaf className="h-6 w-6 text-green-600" />
              <span className="text-xl font-bold text-gray-900">Healthy Eating Blog</span>
            </div>
            <p className="text-gray-600 max-w-2xl mx-auto">
              Your trusted source for healthy eating tips, premium ingredient guides, and nutritious recipes. 
              Discover how simple changes in your diet can lead to a healthier, more vibrant life.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;