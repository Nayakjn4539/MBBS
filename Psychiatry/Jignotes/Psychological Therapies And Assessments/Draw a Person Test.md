---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 258
---

# Draw a Person Test

# Draw-A-Person Test (DAPT)

The **Draw-A-Person Test (DAPT)**, prominently known as the **Machover Draw-A-Person Test (DAP)**, is a widely utilized projective psychological assessment. In this evaluation, individuals are given a blank sheet of paper and asked to draw a human figure (and occasionally other figures, such as a house). Because the stimulus is ambiguous and unstructured, the premise is that the patient will project their unconscious needs, conflicts, self-perceptions, and worldviews onto their drawing.

### Core Clinical Applications

*   **Personality and Emotional Assessment:** The primary goal of the DAPT is to conduct a qualitative analysis to generate hypotheses regarding the patient's internal psychological state. It provides deep insights into the subject’s feelings about themselves (self-image) and their relationships with significant others. 
*   **Developmental and Neurological Screening:** A specific variant, the **Goodenough Draw-A-Person Test**, is frequently used in pediatric populations as a rapid screening tool to evaluate visual-motor coordination and cognitive development in young children and toddlers. 
*   **Target Demographic:** The test is highly versatile and can be administered to a broad age range, starting from children as young as 3 years old through to adulthood.

### Psychiatric Observations: Mania vs. Depression

The amount of detail, shading, and size of the drawn figures can serve as a proxy for the patient's current mood and psychomotor state. 

*   **Mania:** Patients experiencing a manic episode typically produce drawings that are highly elaborate, expansive, and filled with excessive details. This directly mirrors their flight of ideas, grandiosity, and increased psychomotor activity.
*   **Depression:** Conversely, patients suffering from depression tend to create sparse, small, and unelaborated drawings, reflecting their poverty of thought (alogia), low energy, and psychomotor retardation.

### Strengths and Weaknesses

While the DAPT is a staple in many psychological test batteries, it comes with distinct advantages and notable scientific limitations.

| Feature Category | Characteristics |
| :--- | :--- |
| **Strengths** | - **Quick Administration:** The test requires very little time to complete, making it highly efficient in a busy clinical setting.<br>- **Non-Verbal Utility:** Excellent for patients who are guarded, mute, or have expressive language deficits, as it bypasses the need for complex verbal communication.<br>- **Hypothesis Generation:** Provides a rich, idiographic foundation for the therapist to explore underlying themes in subsequent psychotherapy sessions. |
| **Weaknesses** | - **Lack of Research Support:** The interpretive strategies and scoring systems rely heavily on clinical intuition and have historically lacked robust, empirical research validation.<br>- **Subjectivity:** Because it lacks standardized, objective scoring systems like the MMPI, interpretations can vary wildly between different examiners, leading to poor inter-rater reliability.<br>- **Over-pathologizing:** Poor drawing skills or lack of artistic ability might be falsely interpreted as psychopathology. |

### Easy to Remember Mnemonic: *ARTIST*

To quickly recall the key high-yield exam points of the Draw-A-Person Test, remember the word **ARTIST**:

*   **A** - **A**nalyzes unconscious feelings about the *self* and *significant others*.
*   **R** - **R**eflects developmental *visual-motor coordination* (Goodenough version).
*   **T** - **T**hree (3) years to adulthood is the target age range.
*   **I** - **I**nterpretive strategies lack strong empirical research support.
*   **S** - **S**wift and quick administration.
*   **T** - **T**oo elaborate in *Mania*, but sparse and restricted in *Depression*.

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
