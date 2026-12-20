"""The prompts students paste into their AI chat.

Every prompt follows the same rules:
  * the AI sees the student's own guess, so it explains their mistake, not the whole topic
  * the AI gives a rule and a test, never just the answer
  * the AI ends with a question, so the student has to answer something
"""

ABOUT_ME = (
    "I am a first-semester B.Tech student. I know Python. I don't know JavaScript yet.\n"
    "I am learning to read JavaScript so that I can read React's source code.\n"
    "Please act as a tutor. Don't just give me answers."
)

ASK = """{about}

Here is the code:
```js
{code}
```

Before running it, I predicted this:
{guess}

When I ran it, it printed this:
{real}

The lines I got wrong: {wrong}
{focus}

Please do these four things, in this order:
1. For each line I got wrong, tell me the JavaScript rule that explains it, in at most three sentences. Don't repeat the whole output.
2. Tell me if Python has the same rule. If Python is different, show me how, in one or two lines of Python.
3. Give me one small change I can make to the code to test your rule myself. Don't tell me what the changed code prints.
4. Ask me one question to check that I understood.
"""

ASK_ALL_RIGHT = """{about}

Here is the code:
```js
{code}
```

I predicted every line correctly before running it. This is the line I was least sure about, and why:
{unsure}
{focus}

Please do these three things:
1. Tell me if my reason is right, in at most three sentences.
2. Give me one small change to the code that would trick a student who has only half understood it. Don't tell me what it prints.
3. Ask me one question to check that I understood.
"""

PUSH_BACK = """You told me this rule:
{rule}

To test it, I changed the code to this:
```js
{code}
```

I expected this, using your rule:
{expected}

But it printed this:
{real}

Which part of your rule was wrong or incomplete? Give me the corrected rule in at most three sentences, and tell me why my test showed the problem.
"""

REVIEW = """{about}

Here is my explanation of a JavaScript idea, written without help:
{explanation}

Here is the Python twin I wrote:
{python}

Please check it like a teacher marking a test:
1. Is anything wrong? Quote the wrong part and say why.
2. Is anything important missing? Name it, but don't rewrite my explanation for me.
3. Give me a mark out of 5.
"""

FIND = """{about}

I am reading React's source code (version 19.3.1) on GitHub. This is the page:
{url}

My question is: {question}

Don't answer the question for me. Tell me what to look for on that line and the lines around it,
and which words in the code matter, so that I can find the answer myself.
"""
