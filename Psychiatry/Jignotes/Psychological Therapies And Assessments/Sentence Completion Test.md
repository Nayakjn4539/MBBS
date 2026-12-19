---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 257
---

# Sentence Completion Test

# Sentence Completion Test (SCT)

The **Sentence Completion Test (SCT)** is a widely utilized **projective personality test** in psychiatric and psychological assessments. Unlike objective personality tests that rely on rigid true/false formats, the SCT employs an indirect and unstructured approach. It provides ambiguous stimuli, allowing patients to project their internal world and psychological state into their answers.

## Concept and Mechanism

*   **The Projective Hypothesis:** The core assumption of projective tests, including the SCT, is that when a patient is presented with an ambiguous or incomplete stimulus, they will project their own unconscious needs, conflicts, wishes, stresses, and views of the future into their responses.
*   **Methodology:** The patient is presented with a series of incomplete sentences (referred to as *stems*) and is instructed to complete each sentence with the *first response that comes to mind*.
*   **Format:** It is typically a written test. The number of incomplete sentences varies significantly across different specific tests, ranging from fewer than 10 to more than 75 items.

## Clinical Purpose

*   **Eliciting Hidden Information:** The primary goal is to indirectly uncover qualitative information about the patient's personality, coping styles, and emotional conflicts that might not easily surface through standard clinical interviewing or highly structured objective measures.
*   **Pattern Assessment:** The clinician analyzes the pattern and thematic content of the patient's responses, examining how the patient relates to figures of authority, peers, themselves, and their environment.

## Examples of Sentence Stems

The stems are designed to tap into different emotional territories and interpersonal domains. Patients might be asked to complete prompts such as:
*   *My father seldom...*
*   *Most people don't know that I'm afraid of...*
*   *When I was a child, I...*
*   *When encountering frustration, I usually...*

## Prominent Example: The Rotter Incomplete Sentences Blank

One of the most standardized and universally recognized versions of the SCT is the **Rotter Incomplete Sentences Blank**.
*   **Target Populations:** It has specific forms tailored for children, adolescents, and adults.
*   **Analysis:** While it is primarily analyzed *qualitatively* (generating hypotheses based on thematic content), some objective scoring systems have been developed to quantify the degree of maladjustment and psychological distress.

## Advantages and Disadvantages

| Feature | Details |
| --- | --- |
| **Strengths** | <br> • **Time-Efficient:** Features a brief administration time.<br> • **Saves Clinician Time:** Because the patient responds in writing, it does not require constant direct examiner interaction during the test administration itself.<br> • **Excellent Adjunct:** Highly useful as an adjunctive tool to the clinical interview, especially if supplied to the patient beforehand to guide subsequent clinical probing. |
| **Weaknesses** | <br> • **Transparency:** The stimuli and the intent of the questions are often very obvious to the patient.<br> • **Falsification Risk:** Because the intent is clear, the test is highly subject to conscious censorship, manipulation, and easy falsification (faking good or bad). |

## Mnemonic to Remember the SCT: B-L-A-N-K

To easily recall the core features of the Sentence Completion Test, remember the word **BLANK**:
*   **B** - **Brief** administration time, making it an efficient screening choice.
*   **L** - **Latent** or unconscious information is projected onto the sentence stems.
*   **A** - **Adjunct** tool that is highly useful prior to clinical interviews.
*   **N** - **Not** foolproof; its obvious intent makes it subject to easy falsification.
*   **K** - **Known** classic example is the Rotter Incomplete Sentences Blank.

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
