from fastapi import FastAPI

app = FastAPI()

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/posts/')
def list_posts():
    # TODO: return posts from DB
    return []
