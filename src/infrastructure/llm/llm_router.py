class LLMRouter:

    def __init__(self, providers: dict):
        self.providers = providers

    def get_model(self, task_type: str):

        routing = {
            "analysis": "qwen3.5:35b",
            "pattern": "deepseek-r1:14b",
            "fast": "gemma3:12b",
            "fallback": "gpt-oss:20b"
        }

        model_name = routing.get(task_type, "gemma3:12b")

        return self.providers[model_name]