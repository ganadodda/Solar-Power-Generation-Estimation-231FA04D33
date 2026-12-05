try:
    from prefect import flow, task
except ImportError:
    # Allows the same functions to run in a restricted lab environment without installing packages.
    def task(name=None):
        return lambda fn: fn
    def flow(name=None):
        return lambda fn: fn

from src.data_pipeline import prepare
from src.train import run_training

@task(name="prepare-versioned-data")
def prepare_task():
    return prepare()

@task(name="train-evaluate-register")
def train_task():
    return run_training()

@flow(name="solar-generation-mlops")
def solar_mlops_flow():
    data_summary = prepare_task()
    model_summary = train_task()
    print("DATA:", data_summary)
    print("MODEL:", model_summary)
    return {"data": data_summary, "models": model_summary}

if __name__ == "__main__":
    solar_mlops_flow()
