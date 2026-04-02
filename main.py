from hf import generate_response
import time
def temperature_prompt_activity():
    print("="*70)
    print("ADVANCED PROMPT ENGINEERING: TEMPERATURE+INSTRUCTIONS")
    print("="*70)
    print("\nPART1: TEMPERATURE EXPLORATION")
    base=input("ENTER a creative prompt:").strip()
    for t, label in [(0.1, "low(0.1)-deterministic"), (0.5, "medium (0.5)"), (0.9, "high(0.9)-creative")]
        print(f"\n--- {label}---")
        print(generate_response(base, temperature=t, max_tokens=512))
        time.sleep(1)
    print("\nPART INSTRUCTION BASED PROMPTIES")
    topic=input("choose a topic(e.g., climate stuff, space stuff, etc):").strip()
    prompts=[
        f"summarize key"
    ]