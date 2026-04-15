import anthropic
import os
import sys
import time
import argparse
from datetime import datetime

MODEL = "MiniMax-M2.7"
MAX_TOKENS = 4096

SYSTEM_PROMPT = "你是一个富有创意的作家，擅长写富有想象力的故事。"

USER_PROMPT = """写一个关于愿望与代价故事，要求有创意不落俗套。
主角穿越了变成了一只许愿池里的小王八，只能靠完成别人的愿望来获得身体的控制权，获得能力，获得人身或者是其他的，但完成愿望的主角和许愿的人都要付出相应代价。
现在主角得知了此事，开始要完成第一个愿望，她不能动不能说话，她怎么才能完成别人的愿望，双方又需要付出什么代价。
我不需要完整的故事，但是需要好的创意，最好提供3个不同的创意。
"""

ANTHROPIC_BASE_URL = "https://api.minimaxi.com/anthropic"
OUTPUT_DIR = "param_test_results"


PARAM_CONFIGS = [
    {"temperature": 1.4, "top_p": 0.9},
    {"temperature": 0.9, "top_p": 0.9},
]


def create_client(api_key):
    return anthropic.Anthropic(
        base_url=ANTHROPIC_BASE_URL,
        api_key=api_key,
    )


def call_with_params(client, params, output_file):
    temp = params.get("temperature", 1.0)
    presence_penalty = params.get("presence_penalty")
    top_p = params.get("top_p")

    param_str = f"temperature={temp}"
    if presence_penalty is not None:
        param_str += f", presence_penalty={presence_penalty}"
    if top_p is not None:
        param_str += f", top_p={top_p}"

    print(f"\n{'='*70}")
    print(f"Testing: {param_str}")
    print(f"{'='*70}")

    with open(output_file, "w", encoding="utf-8") as f:
        header = f"{'='*70}\nParameters: {param_str}\n{'='*70}\n"
        f.write(header)
        print(header)

        try:
            request_kwargs = {
                "model": MODEL,
                "max_tokens": MAX_TOKENS,
                "system": SYSTEM_PROMPT,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": USER_PROMPT
                            }
                        ]
                    }
                ],
                "temperature": temp,
            }

            if presence_penalty is not None:
                request_kwargs["presence_penalty"] = presence_penalty
            if top_p is not None:
                request_kwargs["top_p"] = top_p

            message = client.messages.create(**request_kwargs)

            thinking_content = ""
            text_content = ""

            for block in message.content:
                if block.type == "thinking":
                    thinking_content = block.thinking
                elif block.type == "text":
                    text_content = block.text

            thinking_section = f"\n[Thinking Process]:\n{thinking_content if thinking_content else '(No thinking content)'}\n"
            text_section = f"\n[Story Output]:\n{text_content if text_content else '(No text output)'}\n"

            f.write(thinking_section)
            f.write(text_section)

            print(thinking_section)
            print(text_section)

            return {
                "params": params,
                "param_str": param_str,
                "thinking": thinking_content,
                "text": text_content,
                "file": output_file,
            }

        except Exception as e:
            error_msg = f"\nError calling API: {e}\n"
            f.write(error_msg)
            print(error_msg)
            return {
                "params": params,
                "param_str": param_str,
                "thinking": "",
                "text": "",
                "error": str(e),
                "file": output_file,
            }


def main():
    api_key = os.environ.get("MINIMAX_start")
    if not api_key:
        print("Error: Environment variable MINIMAX_start is not set")
        print("Please set your API key: $env:MINIMAX_start='your-api-key'")
        sys.exit(1)

    parser = argparse.ArgumentParser(description="MiniMax API Parameter Comparison Test")
    parser.add_argument("--temps", "-t", nargs="+", type=float, default=None,
                        help="Temperature values to test (overrides default configs)")
    parser.add_argument("--model", "-m", default=MODEL, help=f"Model to use (default: {MODEL})")
    parser.add_argument("--prompt", "-p", default=USER_PROMPT, help="User prompt to test")
    parser.add_argument("--system", "-s", default=SYSTEM_PROMPT, help="System prompt")
    parser.add_argument("--max-tokens", default=MAX_TOKENS, type=int, help=f"Max tokens (default: {MAX_TOKENS})")
    parser.add_argument("--delay", "-d", default=2, type=float, help="Delay between requests in seconds (default: 2)")
    parser.add_argument("--presence-penalty", "--pp", nargs="+", type=float, default=None,
                        help="Presence penalty values to test")
    parser.add_argument("--top-p", "--tp", nargs="+", type=float, default=None,
                        help="Top-p values to test")

    args = parser.parse_args()

    param_configs = []

    if args.temps:
        for temp in args.temps:
            config = {"temperature": temp}
            if args.presence_penalty:
                for pp in args.presence_penalty:
                    config_with_pp = config.copy()
                    config_with_pp["presence_penalty"] = pp
                    param_configs.append(config_with_pp)
            elif args.top_p:
                for tp in args.top_p:
                    config_with_tp = config.copy()
                    config_with_tp["top_p"] = tp
                    param_configs.append(config_with_tp)
            else:
                param_configs.append(config)
    else:
        param_configs = PARAM_CONFIGS

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    summary_file = os.path.join(OUTPUT_DIR, "summary.txt")

    header = "=" * 70 + "\n"
    header += "MiniMax API Parameter Comparison Test\n"
    header += "=" * 70 + "\n"
    header += f"Model: {args.model}\n"
    header += f"System Prompt: {args.system}\n"
    header += f"User Prompt: {args.prompt}\n"
    header += f"Parameter configs to test: {param_configs}\n"
    header += f"Test time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    header += f"Results directory: {OUTPUT_DIR}\n"
    header += "=" * 70 + "\n"

    print(header)

    client = create_client(api_key)

    results = []

    for i, config in enumerate(param_configs):
        output_file = os.path.join(OUTPUT_DIR, f"config_{i+1}.txt")
        result = call_with_params(client, config, output_file)
        results.append(result)
        time.sleep(args.delay)

    with open(summary_file, "w", encoding="utf-8") as f:
        summary = "\n" + "=" * 70 + "\n"
        summary += "SUMMARY: Parameter Comparison\n"
        summary += "=" * 70 + "\n"

        print(summary)
        f.write(summary)

        for i, result in enumerate(results):
            separator = "=" * 20
            if i > 0:
                separator = "\n" + separator

            summary_item = f"{separator}\nConfig {i+1}: {result['param_str']}\n{separator}\n"
            summary_item += f"  File: {result['file']}\n"

            if "error" in result:
                summary_item += f"  Error: {result['error']}\n"
            else:
                text_preview = result['text'][:300] + "..." if len(result['text']) > 300 else result['text']
                summary_item += f"  Story preview: {text_preview}\n"
                summary_item += f"  Story length: {len(result['text'])} characters\n"
                summary_item += f"  Thinking length: {len(result['thinking'])} characters\n"

            print(summary_item)
            f.write(summary_item)

        footer = "\n" + "=" * 70 + "\n"
        footer += "Test completed!\n"
        footer += "=" * 70 + "\n"
        print(footer)
        f.write(footer)

    print(f"\nResults saved to directory: {OUTPUT_DIR}")
    print(f"Summary file: {summary_file}")
    print(f"Individual result files:")
    for i, result in enumerate(results):
        print(f"  Config {i+1} ({result['param_str']}): {result['file']}")


if __name__ == "__main__":
    main()
