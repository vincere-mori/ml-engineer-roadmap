# 6. Search and language models

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/06_modern_ai.md)

> **Exercise** / [Find out why the assistant gave a bad answer](#check-the-evidence)

A support assistant needs to know what the delivery company actually promises. In a retrieval-augmented generation (RAG) system, a search step finds relevant passages. A language model then uses them to answer the question. You can check the two steps separately.

## Check the evidence

A customer asks how many times they can use a locker code. Search returns the right article. It says, “The locker code expires in 48 hours.” The assistant replies, “Once.”

Which step worked? Would finding more synonyms for the word *code* fix the problem?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Find the shortest quote that would justify the word “once.” What unit does the number in the article use?

</details>

<details>
<summary><strong>Compare your diagnosis with the saved run</strong></summary>
<p></p>

Search found the article on the right topic. The article gives a time limit and says nothing about a usage limit. A better response would acknowledge that gap and refer the question to support.

Look for `q18` in the [Qwen3 report](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/lab/README.en.md#four-original-errors). Then compare `q06`. In that case search missed the article because the customer wrote *PIN*. That's where a synonym helps.

</details>

## Evaluate the two steps

| Step | What to save | What to check |
| --- | --- | --- |
| Search | Top five passages and their versions | Did the right passage appear? |
| Evidence | The question and a short quote | Does the quote contain the requested fact? |
| Reply | Answer, citation or handoff | Can you verify each claim against the quote? |

Try the [four-article search exercise](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/01_service.md#run-a-search). Add one question about a locker PIN and one about a bank PIN. A synonym that fixes the first can introduce an error on the second.

## Pick a direction

For search, compare word matching with embeddings on questions phrased differently from the handbook. Include product codes where exact matches matter. Hold out whole groups of paraphrases and record both retrieval quality and the number of unsupported replies.

For language models, start with the tokenizer in the [Hugging Face course](https://huggingface.co/learn/llm-course). Inspect the tokens for the same sentence in two languages. Then try [Stanford CS336](https://stanford-cs336.github.io/) or the [code for Build a Large Language Model](https://github.com/rasbt/LLMs-from-scratch) to work through attention and training.

The [AI Engineer Roadmap](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/README.en.md) continues with API design, tools, permissions and evaluation.

<details>
<summary><strong>Code review</strong> / Which part of RAG should you fix?</summary>
<p></p>

Label ten questions with the passage and fact you expect. Include two questions that the handbook can't answer.

Run the same prompt twice. Use retrieved passages first, then supply the reference passages. Look for cases that changed when you replaced the context. Inspect refusals and replies that cite the right source but get the meaning wrong. [See the locker code example](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/review.md).

</details>

---

**[Chapter 7. Shipping a model](07_mlops.md)**

[Choose another topic](04_classical_ml.md) / [All chapters](../../README.en.md#sections)
