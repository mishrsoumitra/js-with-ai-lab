# JavaScript With AI Lab

Nine small JavaScript puzzles for first-semester students who know Python. Each puzzle comes from the slides of *Just Enough JavaScript*, and each one ends at a real line of React or Didact.

In every puzzle we follow the same six steps: predict, run, ask the AI, test what the AI said, explain it back, and find the idea in React's own code. A small Python script (standard library only) walks you through the steps one at a time and keeps everything you write.

So this lab teaches two things. The first is the JavaScript we need to read React. The second is a way of using AI that leaves you knowing more at the end, not less.

```
   you, AI closed           the computer           the AI, as a tutor
 ┌────────────────┐      ┌────────────────┐      ┌─────────────────────┐
 │ 1. Predict     │ ───▶ │ 2. Run         │ ───▶ │ 3. Ask the AI       │
 │  every line    │      │  mark what you │      │  about YOUR wrong   │
 │                │      │  got wrong     │      │  lines, for a rule  │
 └────────────────┘      └────────────────┘      └──────────┬──────────┘
                                                            ▼
 ┌────────────────┐      ┌────────────────┐      ┌─────────────────────┐
 │ 6. Find it in  │ ◀─── │ 5. Explain it  │ ◀─── │ 4. Test the AI      │
 │  React, with   │      │  back, AI      │      │  a run checks every │
 │  the line no.  │      │  closed        │      │  rule the AI gives  │
 └────────────────┘      └────────────────┘      └─────────────────────┘
```

## The Six Steps

| Step | What you do | Why it is there |
|---|---|---|
| 1. Predict (AI closed) | Read the code and write what every line prints. Say which line you are least sure about, and why. | When you guess first, you find out what you really believe. If the run proves you wrong, that wrong guess is the thing you will remember. |
| 2. Run | Run the code. The script puts your guess next to the real output and marks every wrong line. | The computer decides what the code does. Not you, and not the AI. |
| 3. Ask the AI | The script writes a prompt for you, with your own guess and the real output inside it. You paste it into any AI chat. The AI must give a rule and a test, not the answer. You write the rule down in your own words. | The AI explains your mistake, not the whole topic, and it can't just hand you the output. |
| 4. Test the AI | (a) Change the code to test the AI's rule. Predict first, then run. If the run disagrees, the script writes a prompt that tells the AI it was wrong. (b) Another student's AI made a claim about the code. You decide if it is true or false with a test of your own, not by asking an AI. | An AI can sound sure and still be wrong. Every rule it gives us gets one small experiment, and when the run disagrees with the AI, the run wins. |
| 5. Explain it back (AI closed) | Close the AI tab. Write the idea in your own words and write the Python twin. Then you may ask the AI to mark your writing, without rewriting it. | If you can't say it without the AI, you don't know it yet. |
| 6. Find it in React | Open the real file at the given line and answer one question about it. The script checks that your answer has the right line number or key word. | We came here to read React. This connects the small puzzle to the code we actually want to read. |

## Rules for Using AI in This Lab

1. The AI tab stays closed for Step 1 and Step 5.
2. We never paste code into the AI before we have written our own guess.
3. We ask the AI for the rule and a way to test it, never for the output.
4. Every claim the AI makes gets a run before we believe it.
5. When a run disagrees with the AI, the run wins, and we tell the AI so.

Any AI chat works: Claude, ChatGPT, Gemini, or a local model.

## Run It

```bash
git clone https://github.com/mishrsoumitra/js-with-ai-lab.git
cd js-with-ai-lab
python lab.py          # see the nine activities and how far you are
python lab.py 01       # start Activity 01, or continue it where you stopped
```

If you don't have git, use the green **Code** button on GitHub and choose **Download ZIP**, then open the folder in a terminal.

You need Python 3.9 or newer, and nothing else. On Windows, if `python` doesn't work, try `py lab.py`.

Node is optional. If `node` is installed, the script runs the code for you. If it is not, the script tells you how to run it in Chrome's Console (Ctrl+Shift+J, or Cmd+Option+J on a Mac) and you type what the Console printed. The script checks what you typed against the real output, so it can't be skipped.

Everything you write goes into `journal/`. Your experiments go into `try/`. Both stay on your laptop.

| command | what it does |
|---|---|
| `python lab.py` | list the activities and your progress |
| `python lab.py 03` | start or continue Activity 03 |
| `python lab.py 03 --restart` | start Activity 03 again from Step 1 |
| `python lab.py 03 --browser` | run the code in the browser even if Node is installed |
| `python lab.py report` | put all your work in `journal/REPORT.md`, the one file you submit |

## Files

| file | what it is for |
|---|---|
| `lab.py` | **the six steps**: shows the code, collects your guesses, runs the code, writes your AI prompts, checks your answers, saves the journal |
| `prompts.py` | **how we talk to the AI**: every prompt gives the AI your guess and asks for a rule, a test and a question back, never just the answer |
| `activities/NN-*.js` | **the puzzles**: every `console.log` line has a letter, A, B, C, so you can predict line by line |
| `activities/NN-*.md` | **the worksheet** for each puzzle: the claim to check, the explain-back question, the React line. It also works on paper if Python won't run on a laptop |
| `activities/expected.json` | the real outputs, stored as hashes, so the script can check your typed output without showing you the answers |

## Activities

| # | Activity | What it covers | Slides | Ends at | Time |
|---|---|---|---|---|---|
| 01 | Copy or Share? | when `=` copies and when it shares, `{ ...obj }` | 11–16, 27 | ReactFiberHooks.js line 3699 | 12 min |
| 02 | What Counts as True? | truthy and falsy, `[]` and `{}`, `\|\|` with 0 | 18 | Didact line 183 | 10 min |
| 03 | What && and \|\| Give Back | short-circuit values, Didact's `&&` chain | 19–21 | Didact lines 207–212 | 12 min |
| 04 | Two Kinds of Equals | `==`, `===`, `x != null` | 23–24 | ReactFiberHooks.js line 839 | 10 min |
| 05 | How React Compares Two Values | NaN, -0, React's own `is()` | 25–27 | ReactFiberHooks.js line 113 | 12 min |
| 06 | Functions That Remember | closures, a small Didact `useState` | 34–38 | Didact line 222 | 15 min |
| 07 | This and Bind | `this`, `bind`, a small `dispatchSetState` | 39–43 | ReactFiberHooks.js lines 1953–1957 | 12 min |
| 08 | React's Circular List of Updates | React's own enqueue code, the do-while reader | 55–59 | ReactFiberHooks.js line 1372 | 15 min |
| 09 | A Toy setCount, From Click to New State | everything above, put together | 27, 41–42, 55–59 | ReactFiberHooks.js line 3699 | 20 min |

All React links point at version 19.3.1, and all Didact links at one fixed commit, so the line numbers never move. Some of the claims in Step 4 are true and some are false, so guessing "false" every time doesn't work.

## Session Plan (about 1 hour 45 minutes)

1. **We do Activity 01 together (15 min).** The teacher runs `python lab.py 01` on the projector. The class writes its guesses on paper first, then we see hands for each line. We run it, paste the prompt into an AI on the projector, test the AI's rule live, and find line 3699 together. Students see every step once before they do it alone.
2. **Pairs, with two roles (5 min to set up).** The Driver types into `lab.py`. The Checker reads every AI answer and has to find one sentence in it to test. Swap roles after every activity.
3. **Core path: 03, 06, 07, 08 (about 55 min).** Pairs that finish early add 02, 04 and 05.
4. **Everyone does 09 (20 min).** It needs all the earlier ideas, so it shows who has really connected them.
5. **Report and share (10 min).** Each student runs `python lab.py report` and submits `journal/REPORT.md`. Two pairs show the class a moment where the run proved the AI wrong.

The answers, common wrong predictions and a marking scheme are in `TEACHER-NOTES.md`. That file is kept out of this repo, so students can't read it. Put it in this folder to use `python lab.py --teacher 03`, `--record` and `--check`.

## Why These Steps

- **Predict, run, then change the code.** Steps 1, 2 and 4 follow PRIMM (Predict, Run, Investigate, Modify, Make), a way of structuring programming lessons from Sue Sentance and colleagues (Sentance, Waite and Kallia, 2019; a short summary is in [Sentance, 2021](https://www.raspberrypi.org/app/uploads/2022/08/Teaching_Programming_with_PRIMM-1.pdf)). Students predict what code does before running it and only then start changing it.
- **The AI as a tutor, not an answer machine.** In a field experiment with nearly a thousand high school maths students, those who practised with plain GPT-4 did better during practice but 17% worse than students with no AI once the AI was taken away. A version with tutor-style prompts and safeguards removed most of that harm ([Bastani et al., PNAS 2025](https://ssrn.com/abstract=4895486)). Our prompts follow the tutor idea: the AI sees our guess and gives a rule, a test and a question, not the output.
- **Explaining in your own words.** Students who were asked to explain a text to themselves while reading learned it with more understanding than students who read it twice ([Chi et al., 1994](https://pcl.sitehost.iu.edu/rgoldsto/courses/cogscilearning/chiselfexplanation.pdf)). That is Step 5.

## Exercises for Students

1. **Write Activity 10.** Pick any slide of the deck. Write a puzzle with lettered `console.log` lines, a worksheet in the same format, and one claim that is true or false. Give it to another pair and watch them do it.
2. **Use a local model.** The Hermes agent demo from our earlier lab has `llm.py`, a small client for any OpenAI-compatible server (Ollama, vLLM, LM Studio). Copy it here and add an `--ai` flag to `lab.py` that sends the Step 3 prompt to a local Hermes model and prints its answer.
3. **Catch an AI being wrong.** In Activity 08, ask an AI a question about the circular list that you think it will get wrong. Catch it with a run, and save the chat for the class.

## Going Further

- **[javascript.info](https://javascript.info/)**: the explanations behind every slide, mainly the chapters on object references, logical operators, comparisons, closures and `bind`.
- **[Build Your Own React](https://pomb.us/build-your-own-react/)**: the walkthrough that builds Didact. Once you can read these puzzles, you can read all of `didact.js`.
- **[React 19.3.1 source](https://github.com/facebook/react/tree/v19.3.1/packages/react-reconciler/src)**: `ReactFiberHooks.js` and `ReactFiberConcurrentUpdates.js` are where Activities 07 to 09 come from.
- **[React docs: useState](https://react.dev/reference/react/useState)**: the rule from Activity 01, that React skips an update when `Object.is` says the new state is the same.
