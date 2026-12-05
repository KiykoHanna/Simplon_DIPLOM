from pydantic import BaseModel, ConfigDict


class EvaluationMetricResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    evaluation_run_id: int
    metric_name: str
    metric_value: float