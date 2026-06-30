# notes.py

# 1. Request-Response Cycle for GET /api/courses/
# Browser -> Django URL Router (urls.py matches the path)
#         -> View (function/class runs business logic)
#         -> Model (ORM queries the DB, gets Course rows)
#         -> View builds a Response (serialized JSON)
#         -> Response travels back through middleware -> Browser

# 2. Middleware sits between the router and the view (on the way in)
#    and between the view and the browser (on the way out).
#    - SecurityMiddleware: forces HTTPS, sets security headers
#    - AuthenticationMiddleware: attaches request.user based on session/token

# 3. WSGI vs ASGI
#    WSGI = synchronous, one request per worker thread at a time (Django's default)
#    ASGI = supports async/await, WebSockets, long-lived connections
#    Switch to ASGI when you need async views, websockets, or high concurrency I/O

# 4. MVC -> MVT
#    Model      -> Model      (same: DB layer)
#    Controller -> View       (Django's "View" holds the logic)
#    View       -> Template   (Django's "Template" renders HTML)
