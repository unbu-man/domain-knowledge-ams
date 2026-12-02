# Supervised fine-tuning and checkpoints

[ADV index](README.md) · Fine-tuning lecture, pp. 4–33 · [NLP background](../nlp/lessons/06-transformers.md)

Supervised fine-tuning (SFT) adapts a pretrained model using examples of the desired responses. The lecture's implementation uses a vision-language dataset. The same conversation structure can describe a text-only Khmer assistant.

## Start with data and the model's template

1. Choose a model that fits the task, language, modality, and available memory. A causal text model uses a language-model head. A vision-language model also needs image processing.
2. Convert raw records into conversations with roles such as `user` and `assistant`. Keep separate training and validation examples.
3. Apply the chosen model's chat template and check a rendered example. Batch and pad the sequences with a data collator. If training only on assistant replies, inspect the label mask and confirm the template and trainer support that setup.

```python
row = {"question": "What is an epoch?", "answer": "One pass through the training dataset."}
messages = [
    {"role": "user", "content": row["question"]},
    {"role": "assistant", "content": row["answer"]},
]
assert [message["role"] for message in messages] == ["user", "assistant"]
```

This practice snippet builds one text-only record. For Khmer, replace the example with a verified question and answer from your dataset.

## Quantization and LoRA

Quantization lowers the precision used to store selected model weights. LoRA freezes the base weights and learns a low-rank update. For a dense weight $W$ of size $d_{\rm out}\times d_{\rm in}$, LoRA uses factors with a total of $r(d_{\rm in}+d_{\rm out})$ parameters per adapted matrix. Using the lecture's orientation, $W'=W+AB$ before an optional scaling factor.

The example on p. 23 uses a $512\times512$ matrix and rank $8$. The original matrix has $262{,}144$ parameters. The two LoRA factors have $8(512+512)=8{,}192$ trainable parameters, about **3.125%** of the original matrix. Count each targeted layer separately when reporting a whole-model total.

**Config correction for p. 13.** In Transformers `BitsAndBytesConfig`, NF4 and these nested quantization and compute-dtype options use the 4-bit fields `bnb_4bit_quant_type`, `bnb_4bit_use_double_quant`, and `bnb_4bit_compute_dtype`. The separate `load_in_8bit` flag selects the 8-bit path. Verify your framework and hardware support before loading a model. [Transformers bitsandbytes documentation](https://huggingface.co/docs/transformers/v4.53.1/quantization/bitsandbytes)

## Diagnose a run and pick a checkpoint

| Pattern | What to check |
| --- | --- |
| Training and validation loss decrease | Verify improvement with a few held-out prompts and a task metric |
| Training loss keeps falling while validation loss rises | Compare earlier checkpoints and look for overfitting or a split mismatch |
| Both losses stay high or flat | Check the data, label formatting, learning rate, and training budget |

Choose a candidate using validation results, then report its performance on a reserved test set. A trainer checkpoint may carry state needed for resuming optimization. If you only have a LoRA adapter, load it with the same base model and compatible tokenizer or processor. The slides give a process and examples. Metrics for your own model come from your run.

For implementation details, see [Hugging Face TRL's SFT Trainer guide](https://huggingface.co/docs/trl/en/sft_trainer).
