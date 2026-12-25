# 1. Generatve AI:
> a. What is generative ai?			
>> Generative AI is a type of AI that generates suitable responses that can be used for various different scenarios. Is it a Machine Learning program that learns from various pattens in text, images, videos and similarly generate responses from the examples that it has learned.



> b. How is it different from traditional ml models?
>> Traditional ML models are built for a specific task. A ML model that is designed to predicts the delay in an aircraft cannot be used in any other scenario than predicting delays. A generative AI model can be used in multiple different scenarios. The same Generative AI model can generate text, images, videos, or even solve puzzles and generate code.



> c. What problems could be faced when text is predicted the same way as numbers and how are those overcome? 
>> While predicting numbers a small error is only a tiny miss, which does not create an issue while guessing mathematical results. However, words do not work like that and numbering them randomly could result in a large difference in meaning. To fix this, models convert words text into vectors or lists on numbers called embeddings where words that are similar in meaning sit near each other. Since, normal language have complex structures, we break huge larger words into smaller base forms such that the model does not guess from millions of whole words. This is called tokenization.



> d. Where would you prefer to use generative ai?
>> Generative AI is preferred when creating a draft or summary or simply brainstorming ideas. It is much better in cases where the result can be easily verified. It is not preferred when the result cannot be verified by us, it is also not recommended in places where a traditional machine learning algorithm may work efficiently and accurately.



# 2. LLMs:
> a. How is text processed in a LLM?
>> In an LLM, The program repeatedly returns words that have a higher probability to be the next word, having the prompt and the previous returned words as the context. Since words can have multiple meanings, LLMS use transformers that encode the complete data at one time. This helps the algorithm to guess the right word in context called Self Attention. The transformer then refines the value after each step called Feed-Forward. 



> b. How do same inputs produce different results when prompted several times?
>> This is because the algorithm sometimes chooses words that have a slightly lower probability to sound natural. Also as the program learns from its previous outputs, it learns to give better result hence also changing the outputs. 



> c. Does the LLM know the answer or is it just all show?
>> It is not a perfect source of answers like a textbook or encyclopedia but it is also not like the old chatbots that had a preprogrammed output. Most modern LLMs have access to internet and can give satisfactory results. But they do not have a fact checker and can easily hallucinate a false result. 



# 3. Tokens and Context:
> a. What is a token?
>> A token is the basic building block of a LLM that helps to understand basic words. Depending on the model it can be a word or a smaller part of it, a punctuation mark or a piece of an emoji. Since computers work with numbers, it is necessary to create tokens to act as the bridge between natural language and the numbers inside the model.



> b. And what is context?
>> Context is what the model sees at once while predicting its next word. it may include the LLM rules, chat log of the same chat, attached files, the prompt, and the words it has already typed. This is used by the transformer to predict a much more suitable word.



> c. Is a word a token? How are they different? 
>> In some cases where the word cant be split it can be just one token. However, they are not the same thing. Some Long words with suffixes, prefixes or root forms are often split into several tokens. Words are smallest part of the sentence that we understand whereas token is the smallest part that the LLM recognizes.



> d. Why do limits exist and what decides those limits?
>> Limits exist because saving a long conversation in memory gets really expensive quickly. So as the chat grows, the server has to store every earlier token in memory and the attention step of the transformer compares every tokens against each other. The real limit is decided by the graphics memory and how it was trained to handle text without losing the context.



> e. Does the LLM just stop working after the limit? If not what happens? 
>> In some LLMs, the oldest messages are dropped or summarized keeping the chat running. This can erase small details that were used.



# 4. Training and Usage:
> a. What is the difference between training and usage?
>> Training is where the model goes through a large amount of existing data to learn the patterns. It tries to generate and compare with the existing data and tweak its parameters such that it gives a more accurate result. During usage the model generates a response based on a prompt. Since, the model doesn't relearn during these prompts, it is far faster than training.



> b. Does prompting a model more improve its knowledge?
>> The prompts only help the model when in context. however it doesn't change the knowledge of the model itself.



# 5. API: 
> a. What is api?
>> An API or Application Program Interface is basically an interface between two software programs that allow them to share data between them. This is usually done between an app on device to connect to another over the internet.



> b. How does the cycle of request and response look like?
>> The program sends a web request with an API key, a model name, prompt and settings. A program on the servers side checks the key and limits and then hands the job to some server that runs the LLM and sends back the result along with a quick receipt of how many tokens were used.



> c. Whats the point of apis?
>> APIs are used to keep a program flexible such that it can switch models later without rebuilding the entire program from scratch.



> d. Why not just download a LLM instead of using a api?
>> Downloading an LLM locally makes sense only makes sense if the data is available offline or if the device has enough memory to handle a LLM. For most people these big models are better suited to run separately in a server over the internet with a simple program in the device to handle output.



