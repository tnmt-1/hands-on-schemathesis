import schemathesis
from hypothesis import strategies as st
from hypothesis import settings
from main import app

# OpenAPI仕様書のURLを指定してスキーマを生成
# pytestをするには fastapi dev main でローカルサーバーを立てておく必要がある
# schema = schemathesis.openapi.from_url("http://127.0.0.1:8000/openapi.json")

# from_asgi関数にOpenAPI仕様書のパスとアプリケーションを渡してスキーマを生成
# ローカルサーバーが不要
schema = schemathesis.openapi.from_asgi("/openapi.json", app)


@schema.parametrize()
def test_api(case):
    """スキーマと戦略の定義に基づいてテストケースを生成"""
    case.call_and_validate()


@settings(max_examples=500)
@schema.parametrize()
def test_api2(case):
    """スキーマと戦略の定義に基づいてテストケースを生成

    - 生成するテストデータ数を500に設定（デフォルトは100）
    """
    case.call_and_validate()


@schema.given(a=st.integers(min_value=100000))
@schema.parametrize()
def test_api3(case, a):
    """スキーマと戦略の定義に基づいてテストケースを生成

    - aに100000以上の整数を渡すように指定
    """
    # (3)aに渡す値を上書き
    if "a" in case.path_parameters:
        case.path_parameters["a"] = a
    case.call_and_validate()
