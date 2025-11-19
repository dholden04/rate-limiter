# Rate Limiter Implementation

## What I Built

I built a rate limiter with 2 different algorithms. A rate limiter is a simple but necessary component in all large scale software products with a lot of requests. The main purpose of the rate limiter is to limit the number of requests a user can send. There are many different algorithms that are used to calculate when and how a users requests should be refilled. Many companies implement rate limiters for minimizing an influx of malicious and non malicicious requests. Without it, one single user could bring down the whole application by overrunning servers with requests.

## Algorithms

### 1. Fixed Window Counter

**How it works:** The fixed window counter breaks time into windows, and users get a refill when they enter a new window. There is also a counter during the window that keeps track of the number of requests made in that window. When entering a new window, it resets.
**Pros:**

- **Simplest implementation** - Just increment a counter, no complex math
- **O(1) memory per user** - Only stores window start time and count (2 integers)
- **Fast lookups** - Single dictionary access, no calculations needed
- **Easy to understand** - Can explain to non-technical people
- **Low CPU usage** - No multiplication or time calculations on every request
- **Perfect for low-stakes scenarios** - Internal rate limiting, dev/staging environments
  **Cons:**
- **Boundary burst problem** - Users can get 2x the limit by timing requests at window edges
  - Example: 100 requests at 11:59:59 + 100 at 12:00:01 = 200 in 2 seconds!
- **Not accurate for critical systems** - The edge case can be exploited maliciously
- **Unfair to users at boundaries** - Some users get rate limited unfairly while others can burst
- **Not used in production APIs** - Major companies (AWS, Stripe, GitHub) don't use pure Fixed Window

### 2. Token Bucket

**How it works:** The Token Bucket is uses continual updating by using a rate instead of a constant to refill the request tokens like in fixed window. The backbone of this implementation is the refill rate that can be used to calculate the number of tokens to put in by multiplying the elapsed time since the last refill with the refill rate.
**Pros:**

- Handles burst traffic gracefully (allows up to capacity immediately)
- Prevents sustained abuse through continuous refill rate
- No boundary burst problem - works smoothly across time periods
- Used by AWS, Stripe, and Shopify in production systems
  **Cons:**
- More complex than Fixed Window (requires time-based calculations)
- Uses floating point numbers (slightly more memory)
- Tokens cap at capacity (users can't "save up" unlimited tokens)

## How to Run

```bash
python fixed_window.py
python token_bucket.py
```

## What I Learned

One of the primary things I learned is that as the engineer, we have little control over how people try to use our products with good intentions or bad. Rate limiting is used to preserve our software from hackers or confused consumers alike. I was forced to put myself in the shoes of both people to build a program to ensure site reliability and maintainability. Controlling the flow of requests is a pivotal part of any software system, and is immensely valuable, and not as intimidating to learn as it seems.

Speaking of the technical takeaways, I found the boundary burst problem fascinating. Something that popped in my mind when reading about the algorithm is an actual issue that has been exploited since the internet started. A little extra calculation in the token bucket yields a much more bullet proof solution to keep your application safe, and more reliable.
