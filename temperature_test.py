import anthropic
import os
import sys
import time
import argparse
from datetime import datetime

MODEL = "MiniMax-M2.7"
MAX_TOKENS = 4096
TEMPERATURE_VALUES = [0.7, 0.9, 1.1, 1.3, 1.5]

SYSTEM_PROMPT = "你是一个富有创意的作家，擅长写富有想象力的故事。"

USER_PROMPT = """写一个关于愿望与代价故事，要求有创意不落俗套。
主角穿越了变成了一只许愿池里的小王八，只能靠完成别人的愿望来获得身体的控制权，获得能力，获得人身或者是其他的，但完成愿望的主角和许愿的人都要付出相应代价。
现在主角得知了此事，开始要完成第一个愿望，她不能动不能说话，她怎么才能完成别人的愿望，双方又需要付出什么代价。
我不需要完整的故事，但是需要好的创意，最好提供3个不同的创意。
"""

ANTHROPIC_BASE_URL = "https://api.minimaxi.com/anthropic"
OUTPUT_DIR = "temperature_results"


def create_client(api_key):
    return anthropic.Anthropic(
        base_url=ANTHROPIC_BASE_URL,
        api_key=api_key,
    )


def call_with_temperature(client, temperature, output_file):
    print(f"\n{'='*70}")
    print(f"Testing Temperature = {temperature}")
    print(f"{'='*70}")

    with open(output_file, "w", encoding="utf-8") as f:
        header = f"{'='*70}\nTemperature = {temperature}\n{'='*70}\n"
        f.write(header)
        print(header)

        try:
            message = client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=SYSTEM_PROMPT,
                messages=[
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
                temperature=temperature,
            )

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
                "temperature": temperature,
                "thinking": thinking_content,
                "text": text_content,
                "file": output_file,
            }

        except Exception as e:
            error_msg = f"\nError calling API: {e}\n"
            f.write(error_msg)
            print(error_msg)
            return {
                "temperature": temperature,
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

    parser = argparse.ArgumentParser(description="MiniMax API Temperature Comparison Test")
    parser.add_argument("--temps", "-t", nargs="+", type=float, default=TEMPERATURE_VALUES,
                        help=f"Temperature values to test (default: {TEMPERATURE_VALUES})")
    parser.add_argument("--model", "-m", default=MODEL, help=f"Model to use (default: {MODEL})")
    parser.add_argument("--prompt", "-p", default=USER_PROMPT, help="User prompt to test")
    parser.add_argument("--system", "-s", default=SYSTEM_PROMPT, help="System prompt")
    parser.add_argument("--max-tokens", default=MAX_TOKENS, type=int, help=f"Max tokens (default: {MAX_TOKENS})")
    parser.add_argument("--delay", "-d", default=2, type=float, help="Delay between requests in seconds (default: 2)")

    args = parser.parse_args()

    temperature_values = args.temps

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    summary_file = os.path.join(OUTPUT_DIR, "summary.txt")

    header = "=" * 70 + "\n"
    header += "MiniMax API Temperature Comparison Test\n"
    header += "=" * 70 + "\n"
    header += f"Model: {args.model}\n"
    header += f"System Prompt: {args.system}\n"
    header += f"User Prompt: {args.prompt}\n"
    header += f"Temperature values to test: {temperature_values}\n"
    header += f"Test time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    header += f"Results directory: {OUTPUT_DIR}\n"
    header += "=" * 70 + "\n"

    print(header)

    client = create_client(api_key)

    results = []

    for temp in temperature_values:
        output_file = os.path.join(OUTPUT_DIR, f"temp_{temp}.txt")
        result = call_with_temperature(client, temp, output_file)
        results.append(result)
        time.sleep(args.delay)

    with open(summary_file, "w", encoding="utf-8") as f:
        summary = "\n" + "=" * 70 + "\n"
        summary += "SUMMARY: Temperature Comparison\n"
        summary += "=" * 70 + "\n"

        print(summary)
        f.write(summary)

        for i, result in enumerate(results):
            separator = "=" * 20
            if i > 0:
                separator = "\n" + separator

            summary_item = f"{separator}\nTemperature {result['temperature']}:\n{separator}\n"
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
    for result in results:
        print(f"  Temperature {result['temperature']}: {result['file']}")


if __name__ == "__main__":
    main()
