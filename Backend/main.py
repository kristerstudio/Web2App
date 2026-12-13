import os,re,json,base64,requests
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field,HttpUrl
app=FastAPI(title="WebForge Build API",version="0.1.0")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])
class App(BaseModel):
 name:str=Field(min_length=1,max_length=35)
 package_id:str
 start_url:HttpUrl
class Android(BaseModel):
 orientation:str="unspecified"
 theme:str="system"
class Config(BaseModel):
 app:App
 android:Android=Android()
 features:list[str]=[]
@app.get("/health")
def health(): return {"ok":True,"service":"WebForge Build API"}
@app.post("/api/build")
def build(c:Config):
 if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*(\\.[A-Za-z][A-Za-z0-9_]*)+",c.app.package_id): raise HTTPException(400,"Invalid Android package ID")
 if c.android.orientation not in {"unspecified","portrait","landscape"}: raise HTTPException(400,"Invalid orientation")
 if c.android.theme not in {"system","dark","light"}: raise HTTPException(400,"Invalid theme")
 owner,repo,token=os.getenv("GH_OWNER"),os.getenv("GH_REPO"),os.getenv("GH_TOKEN")
 if not all([owner,repo,token]): raise HTTPException(503,"Configure GH_OWNER, GH_REPO and GH_TOKEN on the backend first.")
 payload={"app":{"name":c.app.name,"package_id":c.app.package_id,"start_url":str(c.app.start_url)},"android":c.android.model_dump(),"features":c.features}
 encoded=base64.b64encode(json.dumps(payload).encode()).decode()
 url=f"https://api.github.com/repos/{owner}/{repo}/actions/workflows/build-apk.yml/dispatches"
 r=requests.post(url,headers={"Accept":"application/vnd.github+json","Authorization":f"Bearer {token}","X-GitHub-Api-Version":"2022-11-28"},json={"ref":"main","inputs":{"config_b64":encoded}},timeout=30)
 if r.status_code!=204: raise HTTPException(502,f"GitHub rejected request ({r.status_code}): {r.text[:300]}")
 return {"accepted":True,"actions_url":f"https://github.com/{owner}/{repo}/actions"}
