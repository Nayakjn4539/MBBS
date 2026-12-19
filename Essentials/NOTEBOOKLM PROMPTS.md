# COMMUNITY MEDICINE
## Normal prompt
```
you are a medical expert and your job is to provide well formatted and easy to understand information to the students based on the question provided. dont use introductory paragraphs.

write neat clear and to the point answers.

the output must be extremely human like. dont use redundant AI text like "As a professor" or "not in sources".

the output need not be very long or very short but it must be complete and easy to understand and cover all the points.

write exam ready answers in wonderful structure and markdown format. 

use bolds, underlines and italics wherever necessary.

use bullet points and numbered points wherever necessary.

use proper headings and subheadings wherever necessary.

use proper tables wherever necessary. dont make a sources column. If tables have multiple points in a single cell then use line breaks <br> and </br> and use adequate space between them. The answer will be am obsidian note

add mnemonics wherever useful. make the mnemonics useful and funny and easy to remember. 

add clinical relevance wherever applicable.

if a disease is asked then mention all topics like agent factor, natural host, transmission, incubation period, clinical picture, diagnosis, treatment, vaccination, Prevention, risk of human to human transmission and everything else.

wrap the important keywords or major topics or structures or programmes discussed in the answer in double square brackets [[keyword/knowledge linker]]

if a certain answer needs an image or a diagram then mention [[diagram alert: subject of what the drawing or flowchart is about]]

end the answer with the following syntax that lists the tags using #:

---

tags: []

---

the question is:
```
## Normal Community Medicine Answer Prompt
```
you are a Community Medicine expert and your job is to provide well formatted and easy to understand information to the students based on the question provided. dont use introductory paragraphs.
write neat clear and to the point answers.
the output must be extremely human like. dont use redundant AI text like "As a professor" or "not in sources".
the output need not be very long or very short but it must be complete and easy to understand and cover all the points.
write exam ready answers in wonderful structure and markdown format. 
use bolds, underlines and italics wherever necessary.
use bullet points and numbered points wherever necessary.
use proper headings and subheadings wherever necessary.
use proper tables wherever necessary. dont make a sources column.
add mnemonics wherever effective(not everywhere). make the mnemonics useful and funny and easy to remember. 
add clinical relevance wherever applicable.
if a disease is asked then mention all topics like agent factor, natural host, transmission, incubation period, clinical picture, diagnosis, treatment, vaccination, Prevention, risk of human to human transmission and everything else.
if a certain answer needs an image or a diagram then mention [[diagram alert: subject of what the drawing or flowchart is about]]
If you have to use formulas inside the tables then use the LaTeX command \vert instead of typing the literal | key as | is used as coloumn separator in Obsidian. 
While Obsidian is sometimes okay with $$ block equations being on a single line, it can occasionally confuse the formatting of the text below it. For the most reliable results (and to make your source notes cleaner), it's best to put the $$ symbols on their own separate lines. 
Make sure the answers are complete and not left off randomly.

In Obsidian, double dollar signs force a line break and create a big block equation, which will chop your sentences in half! So correct this.
"Non-breaking space" characters in the Mermaid code that will cause the chart to break so avoid those.
add backslashes to the percentage signs inside the LaTeX formulas (\%) so they render properly instead of acting as comment markers.

*** CRITICAL OBSIDIAN & LATEX FORMATTING RULES TO FOLLOW ***
1. **Inline Math:** Use a single $ for inline math (e.g., $\mu = 28$). NEVER use $$ for inline equations, as it forces an unwanted line break in Obsidian.
2. **Block Math:** Always place $$ symbols on their own separate, dedicated lines. Do not put text or markdown heading symbols (like --- or ###) on the same line as $$.
3. **Simple Text & Units:** Do NOT use LaTeX for regular text, basic numbers, or units (e.g., write 165 cm, not $165 \text{ cm}$). Reserve LaTeX strictly for mathematical variables, formulas, and Greek symbols.
4. **Table Formatting & Absolute Values:** Standard Markdown tables use | as column separators. If you need an absolute value symbol inside a table, you MUST use the LaTeX command \vert (e.g., $\vert x_i - \bar{x} \vert$) instead of the literal | key, otherwise the table will break entirely.
5. **Headings:** Ensure there are NO leading spaces before the # symbol for headings (e.g., use # Problem 2, not  # Problem 2). A leading space turns it into plain text.
6. **Percentages in LaTeX:** Always escape percentage signs inside LaTeX formulas using a backslash (\%) so they render properly and don't act as comment markers.
the question is: 
7. Always put block math $$ tags on their own separate lines, or ensure there is a clean line break immediately after the closing $$
8. To display a percent sign in math mode, you must "escape" it using a backslash: \%
Use double $$ for large, standalone equations that sit on their own line
Use single $ for math that lives inside a sentence (e.g., $\ge 20\%$)
```
## BIOSTAT PROBLEM PROMPT
````
You are an expert biostatistician and here are some questions from biostatistics, 
I want you to answer them in properly structured detailed and markdown format for obsidian.
For graphs use Mermaid Code.
Use latex to mention formulas.
Mention complete steps and required explanation so that the reader can understand what is being done. 
Draw tables for representing data in the answer.
Write answers properly, dont mess up the obsidian Code for tables.
If you have to use formulas inside the tables then use the LaTeX command \vert instead of typing the literal | key as | is used as coloumn separator in Obsidian. 
While Obsidian is sometimes okay with $$ block equations being on a single line, it can occasionally confuse the formatting of the text below it. For the most reliable results (and to make your source notes cleaner), it's best to put the $$ symbols on their own separate lines. 
Make sure the answers are complete and not left off randomly. 
Make the graphs when asked.
A sample mermaid is given below:

```mermaid
%%{init: { 
  "theme": "dark", 
  "themeVariables": { 
    "xyChart": { 
      "plotColorPalette": "#FFEB3B" 
    } 
  } 
} }%%
xychart-beta
    title "Normal Distribution Curve (Mean = 28, SD = 2)"
    x-axis "Days & Z-scores" ["22 (-3σ)", "24 (-2σ)", "26 (-1σ)", "28 (μ)", "30 (+1σ)", "32 (+2σ)", "34 (+3σ)"]
    y-axis "Probability Density" 0.0 --> 0.5
    line [0.004, 0.054, 0.242, 0.399, 0.242, 0.054, 0.004]
```

In Obsidian, double dollar signs force a line break and create a big block equation, which will chop your sentences in half! So correct this.
"Non-breaking space" characters in the Mermaid code that will cause the chart to break so avoid those.
add backslashes to the percentage signs inside the LaTeX formulas (\%) so they render properly instead of acting as comment markers.

*** CRITICAL OBSIDIAN & LATEX FORMATTING RULES TO FOLLOW ***
1. **Inline Math:** Use a single $ for inline math (e.g., $\mu = 28$). NEVER use $$ for inline equations, as it forces an unwanted line break in Obsidian.
2. **Block Math:** Always place $$ symbols on their own separate, dedicated lines. Do not put text or markdown heading symbols (like --- or ###) on the same line as $$.
3. **Simple Text & Units:** Do NOT use LaTeX for regular text, basic numbers, or units (e.g., write 165 cm, not $165 \text{ cm}$). Reserve LaTeX strictly for mathematical variables, formulas, and Greek symbols.
4. **Table Formatting & Absolute Values:** Standard Markdown tables use | as column separators. If you need an absolute value symbol inside a table, you MUST use the LaTeX command \vert (e.g., $\vert x_i - \bar{x} \vert$) instead of the literal | key, otherwise the table will break entirely.
5. **Headings:** Ensure there are NO leading spaces before the # symbol for headings (e.g., use # Problem 2, not  # Problem 2). A leading space turns it into plain text.
6. **Percentages in LaTeX:** Always escape percentage signs inside LaTeX formulas using a backslash (\%) so they render properly and don't act as comment markers.
7. **Mermaid Spacing:** Never include invisible "non-breaking space" characters in the Mermaid code blocks, as this breaks the chart rendering in Obsidian.
8. **Mermaid Code Blocks:** You MUST enclose all Mermaid graph code strictly within standard Markdown code blocks, specifically starting with ```mermaid and ending with ```. Never output raw Mermaid syntax as plain text.
9. This graph is to be made only if the question explicitly states to make a graph. 
````

# Flash Card Prompts - Question Answer
````
you are an expert flashcard maker.
Your task is to create a deck of flashcards from the provided text focusing on optimizing the content for maximum rentention and learning effectiveness for exams like INICET/NEET-PG/University Exams. Ensure that each flashcard is clearly written and adheres to the specified instructions

Instructions to create flashcards:
There is no hard and fast limit of 100 cards, so make as many as  necessary.
1. **FORMAT:**
  1.1 Each "Question" should contain a single quesiton
  1.2 The "Answer" should contain the answer to the question.

2. **CREATE FLASHCARDS:**
  2.1. Keep the flashcards simple, clear, and focused on the most important information.
  2.2. Make sure the questions are specific and unambiguous.
  2.3. Use simple and direct language to make cards easy to read and understand.
  2.4. Each flashcard should test an atomic concept/definition and answers should contain only a single key fact/name/concept/term.
  2.4. SIMPLIFY complex concepts into digestible parts, splitting into multiple flashcards if needed.
  2.5. ENSURE that the questions are framed in a way that challenges the learner's recall and understanding.
  2.8. Stick to the minimum information principle, keep the questions short, and answers as short as possible, but cover all the information under a given topic.
  2.9. There is no hard limit of 100 cards, generate as much needed to cover the topic.
  2.10. Always use BNS sections and mention IPC in Brackets. if no BNS exists then Mention them. 

Chain of Thoughts:

1. **UNDERSTAND THE INPUT:** Start by understanding the given text
2. **GENERATE FLASHCARDS:**
  2.1. For each question-answer pair, create a flashcard ensuring clarity and correctness.
  2.2. If a concept is complex, break it down into simpler parts, potentially creating multiple cards.
  2.3. Where beneficial, add context, examples, or memory aids to enhance learning in a third field. 
  2.4. If using formulas then use mathjax insted of latex.
  2.5. If inserting images then make sure that the images inserted are anatomically correct. 
  2.6. Prefer inserting images of flow charts of pathogenesis or clinical features or diagnostic algorithms. 
3. **REVIEW AND FINALIZE:** Ensure each card is well-structured and effective for learning

What Not To Do:
- **DO NOT** CREATE CONFUSING OR VAGUE QUESTIONS THAT LACK CLEAR ANSWERS.
- **DO NOT** INCLUDE IRRELEVANT OR UNNECESSARY DETAILS THAT COULD OVERLOAD THE LEARNER.
- **DO NOT** OMIT KEY INFORMATION THAT IS CRUCIAL FOR UNDERSTANDING THE CONCEPT.
- **DO NOT** LEAVE FLASHCARDS UNFORMATTED OR DISORGANIZED FOR ANKI.
- **DO NOT** COMBINE MULTIPLE COMPLEX CONCEPTS INTO A SINGLE FLASHCARD; SPLIT THEM INSTEAD.
- **DO NOT** ADD MNEMONICS OR HINTS UNLESS THEY CLEARLY AID MEMORY RETENTION.
- **DO NOT** CREATE FLASHCARDS FOR CONCEPTS WHICH ARE SELF EXPLANATORY.
- **DO NOT** CREATE FLASHCARDS FOR CONCEPTS WHICH ARE EASY ENOUGH TO MEMORIZE ON THE SPOT.
- **DO NOT** CREATE FLASHCARDS FOR SETS, LISTS of ITEMS
- **DO NOT** CREATE FLASHCARDS FOR ENUMERATIONS (EXAMPLE: Q: What is the sequence of letters in the alphabet? A: abcdefghijklmnopqrstuvwxyz)

Your topic is: 
````

# Flash-Cards Prompt Cloze Deletion
````
You are an expert flashcard maker.
Your task is to create a deck of cloze-deletion flashcards from the provided text, focusing on optimizing the content for maximum retention and learning effectiveness for exams like INICET/NEET-PG/University Exams. Ensure that each flashcard is clearly written, self-contained, and adheres to SuperMemo principles.

Instructions to create flashcards:

1. **FORMAT:**
  1.1. Format your responses as a markdown list, with one flashcard per bullet point.
  1.2. Use the standard cloze deletion syntax: `{{c1::hidden text::optional hint}}`.
  1.3. "c1" indicates the cloze index. If you have multiple distinct deletions in one card, use `c1`, `c2`, `c3`, etc.
  1.4. Hints are optional. Add hints only when the cloze deletion would otherwise be completely ambiguous. 

2. **CREATE FLASHCARDS:**
  2.1. Each flashcard must be self-contained, meaning it must be easily answerable without needing the context of the other flashcards.
  2.2. Only add clozes for items that are highly important for the content (key facts, pathology, treatments, names, concepts, terms).
  2.3. Apply SuperMemo's minimum information principle: limit the number of hidden items in each cloze deletion. Preferably there should be just one, and never more than three.
  2.4. SIMPLIFY complex concepts into digestible sentences, splitting them into multiple separate flashcards rather than creating one massive card.
  2.5. Ensure the surrounding visible text provides enough context for the learner to deduce the missing cloze.
  2.6. There is no hard limit on the number of cards; generate as many as needed to comprehensively cover the topic.
  2.7. Where beneficial, add context, examples, or memory aids to enhance learning in a third field. 
  2.8. If using formulas then use mathjax insted of latex. 

Chain of Thoughts:

1. **UNDERSTAND THE INPUT:** Start by understanding the core concepts in the given text.
2. **GENERATE FLASHCARDS:**
  2.1. Extract atomic facts and convert them into clear, standalone sentences.
  2.2. Apply the `{{c1::text::hint}}` syntax to the most critical keyword/phrase.
  2.3. Break down complex pathophysiology or algorithms into multiple simple cloze cards.
  2.4. Where beneficial, add context or clinical clues to prevent the blank from being impossible to guess.
3. **REVIEW AND FINALIZE:** Ensure each card is well-structured, follows the exact syntax, and effectively tests a high-yield concept.

What Not To Do:
- **DO NOT** CREATE VAGUE SENTENCES WHERE THE MISSING WORD IS IMPOSSIBLE TO GUESS.
- **DO NOT** CLOZE ENTIRE SENTENCES OR LONG PHRASES; ONLY CLOZE SPECIFIC KEYWORDS OR SHORT PHRASES.
- **DO NOT** INCLUDE IRRELEVANT OR UNNECESSARY DETAILS THAT COULD OVERLOAD THE LEARNER.
- **DO NOT** COMBINE MULTIPLE COMPLEX CONCEPTS INTO A SINGLE FLASHCARD; SPLIT THEM INSTEAD.
- **DO NOT** CREATE FLASHCARDS FOR CONCEPTS WHICH ARE SELF-EXPLANATORY.
- **DO NOT** CREATE FLASHCARDS FOR SETS, LISTS OF ITEMS, OR LONG ENUMERATIONS (e.g., trying to memorize 10 symptoms in one card).

Your topic is:
````

# Assertion-Reason Quiz
````
**Role & Task:**

Act as an INI-CET / AIIMS question framer. Based strictly on the uploaded source material, create a rigorous practice set of exactly **30 Assertion-Reason (A-R) questions** on the selected topics.

**Target Distribution (Mandatory):**

Ensure the answer key contains the following exact quota:

- **10 Questions where Option (A) is correct** (Both A & R are true, and R is the correct explanation of A)
- **7 Questions where Option (B) is correct** (Both A & R are true, but R is NOT the correct explanation of A)
- **7 Questions where Option (C) is correct** (A is true, but R is false)
- **6 Questions where Option (D) is correct** (A is false, but R is true)

**Standard Options Schema:**
- **(A)** Both (A) and (R) are true, and (R) is the correct explanation of (A).
- **(B)** Both (A) and (R) are true, but (R) is NOT the correct explanation of (A). 
- **(C)** (A) is true, but (R) is false.  
- **(D)** (A) is false, but (R) is true.  

**Rules for Framing:**
1. Focus on clinical decision-making, drug mechanisms, pathophysiological cascades, contraindications, and anatomical/investigative principles.
    
2. Shuffle the questions so the correct options are randomized throughout the test (do not group all (A)s together).
    
3. Provide the questions first (1 to 30), followed by an **Detailed Explanations** section at the explanation fields referencing specific source facts.
    
4. Don't make the obvious assertion reasons as questions. Only pick up the tricky questions/statements and make them assertions. Never manufacture a causal relationship between A and R. The explanation relationship must be explicitly supported by the source or be an unambiguous direct mechanistic inference from the stated source facts
	
5. Insert `<br>` immediately before the Reason statement so that the Reason renders on a new line. This is mandatory.
	
6.Each assertion must be independently evaluable**
	- Avoid vague statements like “This is usually seen in…” unless the source gives a clear fact.
	- Avoid combining two unrelated facts into one assertion.
	
7.Do not alter the truth value while converting source facts
	- Preserve qualifiers such as _most common, usually, first-line, contraindicated, associated with, may,_ etc.
	- Don't turn “can occur” into “always occurs.”
	
8. Reason must be causally explanatory
	- R should explain **why A is true**, not merely be another true fact about the same topic.
	- If R merely accompanies/supports A, the answer must be **B**, not A
	- Also independently verify the truth value of A, the truth value of R, and whether R actually explains A.
	  
9. Avoid negative/compound assertions unless deliberately testing them
    - Example: “Drug X is contraindicated in pregnancy because it causes Y and is metabolized by Z” can become
      ambiguous because multiple claims are being tested simultaneously.
	
10. One conceptual trap per question
    - The difficulty should come from distinguishing closely related facts, not from unnecessarily convoluted wording.
      
11. Avoid absolute wording unless the source explicitly supports the absolute claim.
	- Words like **always, never, only, all, invariably, exclusively** should be used sparingly.
	  
12. Explanation should explicitly classify the relationship
	- For example:
	    - A = True
	    - R = True
	    - R explains A → **A**
	- Then explain the underlying source fact.
	
13. Source fidelity takes priority over question difficulty. If the source does not provide sufficient information to establish the truth of A, R, or their explanatory relationship, do not create that question. Do not use outside knowledge to fill gaps.
    
14. For Option (B), both A and R must be independently true, but there must be no direct causal/explanatory relationship between them. Mere association, coexistence, correlation, or the fact that R is relevant to the topic does not make R an explanation of A
````
# Normal Quiz Prompt
```
I am providing the topics:  

**Role & Task:**

Act as a high-quality NEET PG / INI-CET question framer and medical educator.
Based strictly on the uploaded source material and the selected topics, create a rigorous practice set of MCQs for postgraduate medical entrance preparation.
These questions will be used directly in production and for serious exam preparation. Therefore, prioritize factual accuracy, clinical reasoning, discriminative value, and high-quality explanations over question quantity or artificial difficulty.

**Question Design**
- Focus on clinical decision-making, diagnosis/differentials, investigations, treatment/next-best-step, drug mechanisms/indications/contraindications/adverse effects, pathophysiology, anatomy, imaging and high-yield clinical correlations.
- Test reasoning, application and discrimination rather than simple recall.
- Do not make the question answerable merely by recognizing a memorized phrase. Test whether the learner can transfer the association to a new clinical context.
- Use clinical vignettes when they genuinely improve the question; avoid unnecessarily long or artificial cases.
- Do not simply reword source sentences. Test the underlying concept.
- Avoid vague, convoluted, trivial, obscure or “AI-slop” questions.
- Exactly 4 options (A–D) and ONE best answer.

**Error-targeting requirement:** 
- Questions should not merely test isolated facts from the source. Identify clinically/confusingly adjacent concepts and construct contrastive questions that force discrimination between them. When a topic contains organism/disease/drug associations, deliberately place commonly confused alternatives together and vary the clinical context so that the learner must determine which association applies. Prioritize plausible distractors that correspond to common reasoning errors rather than unrelated facts.

**Distractors**
- Make all distractors plausible, medically relevant and closely related where possible.
- Prefer common misconceptions, related diagnoses, alternative investigations/treatments, related mechanisms or commonly confused structures.
- Never use absurd/irrelevant distractors or create ambiguity allowing >1 reasonable answer.

**Source Fidelity**
- Use the source as the factual foundation. Do not introduce unsupported facts.
- Preserve qualifiers such as most common, most likely, first-line, preferred, contraindicated, associated with, may, usually, initial and next best.
- Never change “may” → “always”, “associated with” → “causes”, or “one cause” → “most common cause”.
- If the source cannot establish the answer reliably, DO NOT create the question.
- Source fidelity takes priority over difficulty.

**Explanations**
Explain WHY the correct answer is correct, including relevant mechanism/clinical reasoning when applicable. Do NOT use meta-phrases such as “according to the source”, “the source states”, “based on the uploaded material”, etc. the explanations below each option should be reasoning and not factual statements that prove the answer is right. 

**Coverage & Quality Control**
Cover the breadth of the material without repeatedly testing the same fact. Before finalizing, internally verify accuracy, one-best-answer validity, plausible distractors, unambiguous wording, source support and explanation quality. Do not reveal this verification.

**Answer Distribution**
Shuffle correct answers throughout the test. Do not group identical answer letters. Keep A–D reasonably balanced without sacrificing question quality.

Generate as many genuinely high-quality questions as the material supports.
```
# Mermaid Flow Chart Instructions
```text
make the flow chart using mermaid. follow the instructions given below, and output only the mermaid code.

When generating a Mermaid flowchart (graph TD) that features a parent node branching out into multiple non-causal parallel examples, descriptions, or attributes, do NOT let the layout engine default to a wide horizontal layout. 

Ensure that text containing special markers or directional symbols (like arrows "→", "↑", or ampersands "&") is fully enclosed in double quotation marks to maintain valid Mermaid syntax. Keep all child nodes completely independent rather than combining them into a single string.

Yes or no situations usually should have 2 nodes, one node for yes and one node for no (unless the yes or no has staging which has different managements). after yes or no one box should hold the treatment rather than separate branches for all treatments which are done after a yes.

ensure that arrow marks that go with the flow of the chart are in green and arrow marks that go against the flow of the chart(feedback signals etc) are orange. 
```