from dotenv import load_dotenv
load_dotenv()   # MUST BE FIRST

from fastapi import FastAPI

from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

app = FastAPI()

@app.post("/run")
def run_task(task: str):
    plan = planner_agent(task)
    execution = executor_agent(plan)
    final_output = verifier_agent(execution)

    return {
        "plan": plan,
        "result": final_output
    }
