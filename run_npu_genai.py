# run_npu_genai.py - Run a local LLM on the Intel NPU using OpenVINO GenAI.
#
# OVModelForCausalLM (run_npu.py) fails to compile for NPU because optimum-intel
# exports dynamic-shape IR, and the NPU plugin only supports static shapes.
# openvino_genai.LLMPipeline builds the static NPU pipeline (NPUW) internally,
# so it is the supported way to run causal LMs on NPU.
#
# Model must first be exported to INT4 OpenVINO IR, e.g.:
#   optimum-cli export openvino -m TinyLlama/TinyLlama-1.1B-Chat-v1.0 \
#       --weight-format int4 --sym --ratio 1.0 --group-size 128 tinyllama-npu-int4
import openvino_genai as ov_genai

model_path = "./tinyllama-npu-int4"

print("Loading model to NPU (first run compiles and caches, can take a few minutes)...")
pipe = ov_genai.LLMPipeline(
    model_path,
    "NPU",
    CACHE_DIR="./ov_cache",        # cache compiled blob, skip recompilation next run
    MAX_PROMPT_LEN=1024,           # NPU uses static shapes: max input tokens
    MIN_RESPONSE_LEN=512,          # reserved tokens for generated reply
    GENERATE_HINT="FAST_COMPILE",  # use "BEST_PERF" for faster inference, slower first compile
)

generation_config = ov_genai.GenerationConfig()
generation_config.max_new_tokens = 200
generation_config.temperature = 0.7
generation_config.do_sample = True

print("Model loaded! Starting chat...")
pipe.start_chat()

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    print("Assistant: ", end="", flush=True)
    pipe.generate(
        user_input,
        generation_config,
        streamer=lambda token: print(token, end="", flush=True) or False,
    )
    print()

pipe.finish_chat()
