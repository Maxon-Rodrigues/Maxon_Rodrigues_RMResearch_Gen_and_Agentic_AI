# Academic To-Do Controlled LLM Module  

> ## 1. Prompt separation:
>> Prompts are stored in the `prompts` folder in `.txt` format. These are loaded in the beginning by `prompt_loader.py` and the user text is wrapped in `<academic_notes>` tags.  
> ## 2. Output validity:
>> `validator.py` parses strict JSON, checks exact keys if they match a given format,  validates `due` as string or `null` and restricts `priority` to only `low`, `medium`, or `high`.  
> ## 3. Failure handling:
>> `main.py` retries the prompts three times, logs every prompt along with the errors if any and raises `RuntimeError` on when an error is caused in the main module.  
> ## 4. Limitations: 
>> `due` string may be a simple string and not a fixed date with time. As shown by the Non-determinism test, each time we try the prompt we get different result and that might cause issues in some cases. 