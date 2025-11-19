import time

class TokenBucketRateLimiter:
    def __init__(self, capacity, refill_rate): #Initialize class
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.buckets = {} 
    
    def _refill_bucket(self, user_id):
        current_time = time.time()
        if user_id in self.buckets:
            refill_time, tokens = self.buckets[user_id] #unpack
            elapsed_time = current_time - refill_time 
            tokens_given = elapsed_time * self.refill_rate #Calculate the tokens we need to give
            tokens = min(tokens + tokens_given, self.capacity) #Use min so we don't go over max tokens
            self.buckets[user_id]=(current_time, tokens)   
            return tokens
        else:
            self.buckets[user_id] = (current_time, self.capacity) #Give new user "Full bucket"
            return self.capacity

    def allow_request(self, user_id):
        tokens = self._refill_bucket(user_id) 
        if tokens >= 1:
            self.buckets[user_id] = (time.time(), tokens-1) #Check if there are enough tokens after refill
            return True
        else:
            return False

if __name__ == "__main__":
    print("=== Token Bucket Rate Limiter Test ===\n")
    
    # Create limiter: capacity=5 tokens, refill 2 tokens/second
    limiter = TokenBucketRateLimiter(capacity=5, refill_rate=2)
    user = "user_123"
    
    print("Test 1: Burst Usage")
    print("Making 7 rapid requests (capacity=5):\n")
    
    for i in range(7):
        allowed = limiter.allow_request(user)  # Fix method name
        print(f"Request {i+1}: {'✓ ALLOWED' if allowed else '✗ BLOCKED'}")
        time.sleep(0.2)
    
    print("\n" + "="*50)
    print("Test 2: Token Refill")
    print("Waiting 2 seconds (should refill 4 tokens)...\n")
    time.sleep(2)
    
    print("Making 5 more requests:")
    for i in range(5):
        allowed = limiter.allow_request(user)
        print(f"Request {i+1}: {'✓ ALLOWED' if allowed else '✗ BLOCKED'}")
        time.sleep(0.3)
    
    print("\n" + "="*50)
    print("Test 3: Demonstrating Burst Protection")
    print("This algorithm prevents the boundary burst problem!\n")
    
    user2 = "user_456"
    
    # Use up all tokens
    print("Using all 5 tokens...")
    for _ in range(5):
        limiter.allow_request(user2)
    
    print("Trying 5 more immediately:")
    success = 0
    for i in range(5):
        if limiter.allow_request(user2):
            success += 1
    
    print(f"✓ Only {success} allowed (not all 5!)")
    print("Unlike Fixed Window, Token Bucket prevents rapid bursts!")
if __name__ == "__main__":
    print("=== Token Bucket Rate Limiter Test ===\n")
    
    # Create limiter: capacity=5 tokens, refill 2 tokens/second
    limiter = TokenBucketRateLimiter(capacity=5, refill_rate=2)
    user = "user_123"
    
    print("Test 1: Burst Usage")
    print("Making 7 rapid requests (capacity=5):\n")
    
    for i in range(7):
        allowed = limiter.allow_request(user)  # Fix method name
        print(f"Request {i+1}: {'✓ ALLOWED' if allowed else '✗ BLOCKED'}")
        time.sleep(0.2)
    
    print("\n" + "="*50)
    print("Test 2: Token Refill")
    print("Waiting 2 seconds (should refill 4 tokens)...\n")
    time.sleep(2)
    
    print("Making 5 more requests:")
    for i in range(5):
        allowed = limiter.allow_request(user)
        print(f"Request {i+1}: {'✓ ALLOWED' if allowed else '✗ BLOCKED'}")
        time.sleep(0.3)
    
    print("\n" + "="*50)
    print("Test 3: Demonstrating Burst Protection")
    print("This algorithm prevents the boundary burst problem!\n")
    
    user2 = "user_456"
    
    # Use up all tokens
    print("Using all 5 tokens...")
    for _ in range(5):
        limiter.allow_request(user2)
    
    print("Trying 5 more immediately:")
    success = 0
    for i in range(5):
        if limiter.allow_request(user2):
            success += 1
    
    print(f"✓ Only {success} allowed (not all 5!)")
    print("Unlike Fixed Window, Token Bucket prevents rapid bursts!")
