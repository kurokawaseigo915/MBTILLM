tokenizer = AutoTokenizer.from_pretrained(model_name)

output_ids = model.generate(
        
        pad_token_id = tokenizer.pad_token_id,
        eos_token_id = tokenizer.eos_token_id,
)





#input_ids = tokenized_input["input_ids"]
#attn_masks = tokenized_input["attention_mask"]
with torch.no_grad():
    output = model.generate(
        input_ids=tokenized_input,
        pad_token_id=tokenizer.eos_token_id,
        max_new_tokens=100,
        do_sample=True,
        top_p=0.95,
        temperature=0.7,
        repetition_penalty=1.05,
    )[0]
