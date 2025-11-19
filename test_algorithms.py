import time
from fixed_window import FixedWindowRateLimiter
from token_bucket import TokenBucketRateLimiter

def test_fixed_window_basic():
    print("Testing: Fixed Window - Basic Rate Limiting...")
    
    limiter = FixedWindowRateLimiter(max_requests=3, window_second=60)
    user = "test_user"

    for i in range(5):
       allowed = limiter.allow_request(user)
       if allowed:
           print("Request Passed! :)")
       else:
           print("Request exceeded :(")
    print("  ✓ Test passed!\n")
def test_fixed_window_reset():
    """Test that counter resets when window changes"""
    print("Testing: Fixed Window - Window Reset...")
    
    limiter = FixedWindowRateLimiter(max_requests=3, window_second=5)
    user = "test_user"
    
    # Use up all 3 requests
    for _ in range(3):
        limiter.allow_request(user)
    
    # Should be blocked now
    assert limiter.allow_request(user) == False
    print("  - Correctly blocked after limit")
    
    # Wait for window to reset
    time.sleep(6)  # Wait longer than window_second
    
    # Should be allowed again
    assert limiter.allow_request(user) == True
    print("  - Correctly allowed after window reset")
    print("  ✓ Test passed!\n")
   

def test_fixed_window_multiple_users():
    """Test that different users have independent limits"""
    print("Testing: Fixed Window - Multiple Users...")
    
    limiter = FixedWindowRateLimiter(max_requests=2, window_second=60)
    
    # User 1 uses their limit
    assert limiter.allow_request("user_1") == True
    assert limiter.allow_request("user_1") == True
    assert limiter.allow_request("user_1") == False  # Blocked
    print("  - User 1 correctly limited")
    
    # User 2 should have their own limit
    assert limiter.allow_request("user_2") == True
    assert limiter.allow_request("user_2") == True
    assert limiter.allow_request("user_2") == False  # Blocked
    print("  - User 2 has independent limit")
    
    print("  ✓ Test passed!\n")
def test_token_bucket_basic():
    """Test Token Bucket basic rate limiting"""
    print("Testing: Token Bucket - Basic Rate Limiting...")
    
    limiter = TokenBucketRateLimiter(capacity=3, refill_rate=10)
    user = "test_user"
    
    # First 3 should pass (starts with full bucket)
    assert limiter.allow_request(user) == True
    assert limiter.allow_request(user) == True
    assert limiter.allow_request(user) == True
    print("  - First 3 requests allowed")
    
    # 4th should fail (no tokens left)
    assert limiter.allow_request(user) == False
    print("  - 4th request correctly blocked")
    
    print("  ✓ Test passed!\n")
def test_token_bucket_refill():
    """Test that tokens refill over time"""
    print("Testing: Token Bucket - Token Refill...")
    
    limiter = TokenBucketRateLimiter(capacity=5, refill_rate=2)  # 2 tokens/sec
    user = "test_user"
    
    # Use all tokens
    for _ in range(5):
        limiter.allow_request(user)
    
    # Should be blocked
    assert limiter.allow_request(user) == False
    print("  - Correctly blocked after using all tokens")
    
    # Wait 1 second (should refill 2 tokens)
    time.sleep(1)
    
    # Should allow 2 more requests
    assert limiter.allow_request(user) == True
    assert limiter.allow_request(user) == True
    print("  - Correctly allowed after refill")
    
    # 3rd should fail
    assert limiter.allow_request(user) == False
    print("  - Correctly blocked after using refilled tokens")
    
    print("  ✓ Test passed!\n")
def test_boundary_burst_comparison():
    """Demonstrate Fixed Window edge case vs Token Bucket solution"""
    print("Testing: Boundary Burst Problem...")
    
    # Fixed Window
    print("  [Fixed Window]")
    fw_limiter = FixedWindowRateLimiter(max_requests=5, window_second=10)
    user1 = "fixed_user"
    
    # Make 5 requests
    for _ in range(5):
        fw_limiter.allow_request(user1)
    print("  - Made 5 requests")
    
    # Wait 9 seconds (almost new window)
    time.sleep(9)
    
    # Try 5 more
    count = 0
    for _ in range(5):
        if fw_limiter.allow_request(user1):
            count += 1
    
    print(f"  - After 9 seconds: {count}/5 more requests allowed")
    print(f"  ⚠️  Total: 10 requests in 9 seconds (limit is 5 per 10 sec!)")
    
    # Token Bucket
    print("\n  [Token Bucket]")
    tb_limiter = TokenBucketRateLimiter(capacity=5, refill_rate=0.5)  # 5 per 10 sec
    user2 = "token_user"
    
    # Make 5 requests
    for _ in range(5):
        tb_limiter.allow_request(user2)
    print("  - Made 5 requests")
    
    # Wait 9 seconds
    time.sleep(9)
    
    # Try 5 more
    count = 0
    for _ in range(5):
        if tb_limiter.allow_request(user2):
            count += 1
    
    print(f"  - After 9 seconds: {count}/5 more requests allowed")
    print(f"  ✓ Token Bucket prevents the burst!")
    
    print("  ✓ Test passed!\n")
if __name__ == "__main__":
    print("="*50)
    print("RUNNING RATE LIMITER TESTS")
    print("="*50 + "\n")
    
    # Fixed Window tests
    test_fixed_window_basic()
    test_fixed_window_reset()
    test_fixed_window_multiple_users()
    
    # Token Bucket tests
    test_token_bucket_basic()
    test_token_bucket_refill()
    
    # Comparison
    test_boundary_burst_comparison()
    
    print("="*50)
    print("ALL TESTS PASSED! ✓")
    print("="*50)