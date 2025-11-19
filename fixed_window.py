import time

class FixedWindowRateLimiter:
    def __init__(self, max_requests, window_second): #Initialize the class
        self.max_requests = max_requests
        self.window_second = window_second
        self.user_data = {}
        
    def _get_current_window(self): 
        current_time = int(time.time())
        window_start = (current_time//self.window_second) * self.window_second #Formula to get current window with integer division
        return window_start

    def allow_request(self,user_id):
        cur_window = self._get_current_window()
        if user_id in self.user_data: #check if user is in the dict
            window, counter = self.user_data[user_id] #Unpack values in dict
            if cur_window == window: #if in same window 
                if counter < self.max_requests: #check if there are requests left
                    counter += 1
                    self.user_data[user_id] = (window, counter) #update count
                    return True
                else:
                    return False
            else:
                self.user_data[user_id] = (cur_window, 1) #Reset counter for new window
                return True
            
        else:
            self.user_data[user_id] = (cur_window, 1) #Make new user
            return True
        
if __name__ == "__main__":
    print("=== Testing Fixed Window Rate Limiter ===\n")
    limiter = FixedWindowRateLimiter(max_requests = 3, window_second = 5)
    user = "user_123"
    print("testing 5 rapid requests")
    for i in range(5):
        allowed = limiter.allow_request(user)
        print(f"Request {i+1}: {'✓ ALLOWED' if allowed else '✗ BLOCKED'}")
        time.sleep(0.5)
    print(f"sleeping to test reset")
    time.sleep(6)
    
    print("Making 2 more requests after window reset:")
    for i in range(2):
        allowed = limiter.allow_request(user)
        print(f"Request {i+1}: {'✓ ALLOWED' if allowed else '✗ BLOCKED'}")

    print(limiter.user_data)