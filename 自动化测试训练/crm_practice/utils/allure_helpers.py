import json
import allure


def attach_summary(data, name="响应摘要"):
    if isinstance(data, dict):
        summary = {"字段名列表": sorted(data.keys()), "数量": len(data)}
    elif isinstance(data, list):
        summary = {
            "类型": "list",
            "数量": len(data),
            "首条字段名": sorted(data[0].keys()) if data else [],
        }
    else:
        return
    text = json.dumps(summary, ensure_ascii=False, indent=2)
    allure.attach(
        text,
        name=name,
        attachment_type=allure.attachment_type.JSON,
    )
