---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 262
---

# Wisconsin Card Sorting Test

# Wisconsin Card Sorting Test (WCST)

## Core Overview
The Wisconsin Card Sorting Test (WCST) is a widely utilized, standardized neuropsychological instrument primarily designed to assess **frontal lobe functioning** and **executive functions**. 

*   **Target Population:** Applicable for individuals from age 6.6 years through adulthood.
*   **Primary Utility:** It serves as a highly sensitive measure of problem-solving efficiency and the brain's ability to adapt to changing environmental contingencies and feedback.

## The Test Mechanism
To truly understand the clinical value of the WCST, you must understand how the test is administered and the stress it places on the brain's processing centers:

1.  The patient is presented with a deck of cards that differ in various attributes, specifically **color, shape, and number of figures** (e.g., number of sides).
2.  The patient is asked to sort the cards into piles, but they are *not* told the sorting rule.
3.  They must deduce the rule based solely on the examiner's feedback (e.g., simply saying "correct" or "incorrect") after each placement.
4.  Once the patient successfully figures out the rule and makes several correct sorts, the examiner *secretly changes the rule*.
5.  The patient must realize the old rule no longer works and employ **set-shifting** to figure out the new rule.

## Key Cognitive Domains Assessed
The WCST does not just test a single brain function; it evaluates a complex cascade of higher-order cognitive processes.

*   **Executive Functioning:** The overarching capability to plan, execute, and monitor goal-directed behavior.
*   **Set-Shifting (Cognitive Flexibility):** The ability to change rules and adapt to new situations or feedback. This is the core hallmark of the WCST.
*   **Abstract Thinking:** The ability to conceptualize the different categories (color, shape, number) without explicit, concrete instruction.
*   **Strategic Planning and Execution:** The continuous application of a chosen strategy based on trial-and-error feedback.

## Clinical Significance and Application
The WCST is highly sensitive to brain pathology, particularly pathology involving the prefrontal cortex and its associated networks.

*   **Schizophrenia:** Patients with schizophrenia frequently demonstrate marked impairments on the WCST. Because it places a high cognitive load on the frontal lobes, the test is often used as a cognitive activation task during neuroimaging (such as PET or SPECT scans) to study frontal blood flow. Schizophrenic patients classically exhibit *hypofrontality* (reduced blood flow and metabolic activity in the prefrontal cortex) when attempting to perform the WCST.
*   **Neurological Disorders:** The test is broadly impaired in various structural, metabolic, and degenerative neurological disorders affecting the frontal lobes.
*   **Assessing Perseveration:** A defining abnormal finding on the WCST is the presence of **perseverative errors**. This occurs when a patient continues to apply the *old* sorting rule despite receiving negative feedback that the rule has changed. It indicates a failure of cognitive flexibility and an inability to inhibit a previously learned response.

## Memory Aid: Mnemonic
To easily recall the key features and domains tested by the WCST for your exams, use the mnemonic: **FACES** of Wisconsin

*   **F** - **F**rontal lobe functioning
*   **A** - **A**bstract thinking
*   **C** - **C**ognitive flexibility (Set-shifting)
*   **E** - **E**xecutive function
*   **S** - **S**hifting rules (assessed via perseverative errors)

## Diagnostic Output and Scoring Parameters
The test generates multiple objective metrics that clinicians use to gauge the severity of the cognitive deficit. It generates age-adjusted standard scores, T-scores, percentiles, and developmental norms.

| Parameter Assessed | Clinical Explanation |
| :--- | :--- |
| **Categories Achieved** | The total number of sorting rules the patient successfully figures out and completes. |
| **Perseverative Errors** | The number of times the patient rigidly sticks to an old, incorrect rule despite negative feedback. <br><br> *Clinical Pearl:* High perseverative errors strongly suggest frontal lobe damage, schizophrenia, or severe executive dysfunction. |
| **Failure to Maintain Set** | The patient figures out the correct rule but loses focus, becomes distracted, or gets confused, abandoning the correct rule prematurely. |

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
