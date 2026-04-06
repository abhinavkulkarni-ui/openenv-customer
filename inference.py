import os, json, asyncio
from openai import AsyncOpenAI
from environment import SupportTriageEnv
from models import SupportAction

API_BASE_URL = os.environ.get("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.environ.get("MODEL_NAME", "gpt-4o-mini")
API_KEY = os.environ.get("HF_TOKEN", "dummy")

def log_start(t,e,m): print(f"[START] Task={t} Env={e} Model={m}", flush=True)
def log_step(s,a,r,d): print(f"[STEP] Step={s} Action={a} Reward={r:.2f} Done={d}", flush=True)
def log_end(sc,su): print(f"[END] Score={sc:.2f} Success={su}", flush=True)

async def get_action(client, obs):
    try:
        r = await client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role":"user","content":str(obs)}],
            response_format={"type":"json_object"}
        )
        data = json.loads(r.choices[0].message.content)
        return SupportAction(**data)
    except:
        return SupportAction(action_type="request_info")

async def main():
    client = AsyncOpenAI(base_url=API_BASE_URL, api_key=API_KEY)

    for d in ["easy","medium","hard"]:
        env = SupportTriageEnv(d)
        log_start(d,"CustomerSupportTriage",MODEL_NAME)

        res = await env.reset()
        step=1
        done=False

        while not done:
            action = await get_action(client, res.observation.model_dump())
            res = await env.step(action)
            done = res.done
            log_step(step, action.model_dump_json(), res.reward, done)
            step+=1

        log_end(res.reward, res.reward>0.8)

asyncio.run(main())