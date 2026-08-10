
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch



MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"


def load_llm():
    """
    Load the pretrained Qwen/Qwen2.5-0.5B-Instruct model

    """

    

    print("Loading LLM...")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        torch_dtype=torch.float32,
        device_map="cpu"
    )

    llm = pipeline(
        task="text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=200,
        temperature=0.2,
        do_sample=False,
        return_full_text=False,
        pad_token_id=tokenizer.eos_token_id
    )

    print("llm loaded")

    return llm


if __name__ == "__main__":

    llm = load_llm()

    question = " artificial intelligence is"

    response = llm(question)

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(response[0]["generated_text"])