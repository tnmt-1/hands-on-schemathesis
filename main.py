import fastapi
from pydantic import BaseModel, Field, StrictInt, field_validator

app = fastapi.FastAPI()


class Values(BaseModel):
    a: StrictInt
    b: StrictInt = Field(
        ...,
        description="0以外の整数",
        json_schema_extra={
            "not": {"const": 0}  # OpenAPI拡張：b != 0 の意味
        },
    )

    @field_validator("b")
    def b_not_zero(cls, v):
        if v == 0:
            raise ValueError("bは0以外である必要があります")
        return v


@app.post("/div")
async def div(values: Values):
    """2つの整数を受け取り、その商を返すAPIエンドポイント"""
    return {"result": values.a / values.b}
