from transformers import Qwen2_5_VLForConditionalGeneration
from transformers import AutoProcessor

MODEL_NAME = "Qwen/Qwen2.5-VL-3B-Instruct"

model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
    MODEL_NAME,
    device_map="cpu"
)

processor = AutoProcessor.from_pretrained(
    MODEL_NAME
)