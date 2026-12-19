---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 263
---

# Bender Gestalt Test

# Bender Visual-Motor Gestalt Test

### Overview of the Bender Gestalt Test
The **Bender Gestalt Test (BGT)**, also formally referred to as the **Bender Visual-Motor Gestalt Test**, is a highly recognized and commonly used neuropsychological and psychological screening instrument. It is primarily designed to assess a patient's **visuomotor and visuoperceptual functioning**. In the context of psychiatry and clinical psychology, this test serves as a window into the patient's cognitive processing, specifically evaluating how well their brain can integrate visual input with motor output. 

### Core Procedure and Mechanism
The administration of the Bender Gestalt Test is straightforward but yields significant clinical data:
*   **The Task**: The clinician presents the patient with a standardized set of cards, each displaying specific, spatially related geometric figures and pictures.
*   **The Execution**: The patient is instructed to observe the cards and carefully copy (draw) the geometric figures as accurately as possible onto a blank sheet of paper. 
*   **Scoring Methodology**: The evaluator observes both the process of drawing and the final product. The final score is ultimately determined by the **number of errors** the patient makes while attempting to replicate the spatially related figures. 

### Target Populations and Clinical Indications
The test is versatile and can be applied across different age groups to assess varying neurocognitive domains:

**1. Children and Adolescents (Ages 4 to 12 Years)**
*   **Developmental Screening**: In pediatric psychiatry, the test is extensively utilized to identify developmentally age-inappropriate perceptual performances. 
*   **Intellectual Disability**: The BGT is frequently employed in tandem with other tools, such as the Benton Visual Retention Test, to assist in detecting and evaluating intellectual disability.

**2. Adults and the Elderly**
*   **Aging and Cognitive Decline**: Visuospatial functions are notably sensitive to the normal aging process. The BGT is one of a large number of instruments specifically used to test visuospatial capabilities and track potential age-related decline.
*   **Neuropsychological Screening**: It assists in identifying visual-motor deficits and evaluating visual-figural retention in adults (ages 5 to adult). 

### Clinical Utility and Limitations
While the Bender Gestalt Test provides invaluable insights into a patient's cognitive and perceptual-motor abilities, it is crucial to recognize its scope:
*   **Not Exclusively Diagnostic**: Although highly useful for identifying perceptual and visuomotor discrepancies, it is *not* a definitive diagnostic test on its own.
*   **Comprehensive Evaluation Required**: Findings from the BGT must be integrated with a full mental status examination, developmental history, and a broader neuropsychological test battery to confirm diagnoses of brain damage, learning disorders, or intellectual disabilities.

---

### Easy-to-Remember Mnemonic: BENDER

To quickly recall the core features and uses of the test for exams, remember the word **BENDER**:

*   **B** - **B**rain function assessment (tests visuospatial and visuomotor integration).
*   **E** - **E**rrors determine the final score.
*   **N** - **N**europsychological screening tool.
*   **D** - **D**raw geometric pictures (patient copies spatially related figures).
*   **E** - **E**valuates developmentally age-inappropriate perceptual performance.
*   **R** - **R**etention (Visual-figural retention) is assessed.

---

### Summary Table: Bender Gestalt Test Profile

| Assessment Feature | Clinical Details |
| --- | --- |
| **Test Classification** | <br> • Neuropsychological Test <br> • Visuomotor & Visuoperception Test |
| **Target Age Range** | <br> • Standardly given to children between ages 4 and 12 years <br> • Also utilized in individuals aged 5 to adult |
| **Primary Utility** | <br> • Assessing visual-motor deficits <br> • Evaluating visual-figural retention <br> • Testing visuospatial functions (sensitive to normal aging) <br> • Detecting intellectual disability |
| **Administration** | <br> • Patient views cards with spatially related geometric figures <br> • Patient attempts to copy/draw the figures |
| **Scoring Basis** | <br> • Score is determined by the number of errors made during reproduction |
| **Diagnostic Status** | <br> • *Not* a standalone diagnostic test <br> • Highly useful for identifying age-inappropriate perceptual performances |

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
