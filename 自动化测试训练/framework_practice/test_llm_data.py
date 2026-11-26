from data.llm_data import LLM_RESP


def test_llm_content():
    assert LLM_RESP["choices"][0]["message"]["content"] == "你好，我是助手"
