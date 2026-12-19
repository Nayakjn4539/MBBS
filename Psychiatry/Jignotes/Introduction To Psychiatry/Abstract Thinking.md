---
status: pending
tags: []
subject: Psychiatry
topic: Introduction To Psychiatry
up: 11
---

# Abstract Thinking

# Abstract Thinking in Psychiatry

## Definition and Core Concepts
Abstract thinking is a higher-order cognitive function assessed during the **Mental Status Examination (MSE)**. It represents the ability to think logically and conceptually beyond the literal meaning of words or immediate physical environments. 

Specifically, it is characterized by the ability to:
*   Assume a mental set voluntarily.
*   Shift flexibly back and forth between general concepts and specific examples.
*   Keep various aspects of a situation in mind simultaneously.
*   Grasp the essential elements of a *whole* concept or situation, and conversely, break a *whole* down into its component parts.

## Clinical Assessment Techniques
Abstract thinking assesses a patient's concept formation and is typically evaluated using two primary methods during the clinical interview:

1. **Proverb Interpretation**
The clinician asks the patient to explain the meaning of simple, well-known proverbs (usually three are given). 
*   *Normal/Abstract response:* Deals with universal themes, life lessons, or moral issues.
*   *Abnormal/Concrete response:* Gives specific, literal examples to illustrate the meaning.
*   *Example:* "People in glass houses should not throw stones." 
    *   *Abstract:* "Do not criticize others if you have similar flaws."
    *   *Concrete:* "The glass will break if you throw a stone at it".

2. **Similarities and Differences (Analogies)**
The patient is asked to identify how familiar objects or concepts are alike or different. 
*   *Examples to use:* Table and chair; banana and orange; dog and lion; eye and ear; a poem and a painting.

*Important Clinical Caveat:* When evaluating a patient's capacity for abstract reasoning, the clinician *must* always consider the patient's educational level and sociocultural background. These demographic factors can significantly influence or limit a patient's ability to abstract certain concepts or recognize specific cultural proverbs.

## Pathology: Concrete Thinking
When abstract thinking is impaired, the patient relies on **Concrete Thinking** (literal thinking). This reflects a loss of the ability to generalize, resulting in an overly literal interpretation of speech, ideas, and concepts.

*   **Schizophrenia:** Concretization of responses is highly characteristic of schizophrenia. It reflects an underlying formal thought disorder and an impaired ability to conceptualize. 
*   **Other Conditions:** Impairment in abstraction is also frequently seen in patients with organic brain damage and major neurocognitive disorders (dementia).

## Mnemonic for Abstract Thinking Assessment
Remember the mnemonic **P-A-C-S** to quickly recall how to test and document Abstract Thinking on the wards:
*   **P** - **P**roverbs (Test using common sayings like "A rolling stone gathers no moss").
*   **A** - **A**nalogies (Test similarities/differences between items like Apple/Orange).
*   **C** - **C**ulture & Education (Always account for these before diagnosing an impairment).
*   **S** - **S**chizophrenia (The classic psychotic disorder where abstract thought degrades into concrete thought).

## Comparison: Abstract vs. Concrete Thinking

| Feature | Abstract Thinking (Normal) | Concrete Thinking (Impaired) |
| :--- | :--- | :--- |
| **Definition** | <ul><li>Ability to generalize, synthesize, and grasp universal themes.</li></ul> | <ul><li>Literal, rigid thinking restricted to specific, immediate physical facts.</li></ul> |
| **Proverb Testing:** <br> *"A rolling stone gathers no moss"* | <ul><li>"Someone who keeps moving avoids being tied down or stagnant."</li></ul> | <ul><li>"Moss needs a still rock to grow on, so a moving one won't get mossy."</li></ul> |
| **Similarities Testing:** <br> *"Apple and Orange"* | <ul><li>"They are both fruits."</li></ul> | <ul><li>"They are both round." <br><br> *or* <br><br> "You eat them." (Focuses only on direct physical traits or direct actions)</li></ul> |
| **Clinical Significance** | <ul><li>Indicates intact higher cortical executive functioning and concept formation.</li></ul> | <ul><li>Points toward Schizophrenia, neurocognitive disorders, or severe organic brain damage.</li></ul> |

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
