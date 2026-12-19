---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 251
---

# IQ

# Intelligence Quotient (IQ) and Cognitive Assessment

**Intelligence Quotient (IQ)** is a standardized psychometric measure designed to evaluate a patient's general intellectual capacity, problem-solving skills, and cognitive competence relative to age-matched peers. In clinical psychiatry and psychology, IQ testing provides foundational data for diagnosing neurodevelopmental disorders, tailoring psychotherapeutic interventions, and establishing a patient's baseline cognitive reserve.

### The IQ Formula
Historically, IQ was calculated using a simple ratio between the patient's assessed mental age and their actual chronological age. 

*   **Formula:** **IQ = (Mental Age / Chronological Age) × 100**

*Modern IQ testing relies on deviation IQs*, which compare a patient's performance to a normative sample of the same age, establishing a mean score of 100 and a standard deviation (SD) of 15. 

### Major Theories of Intelligence
Understanding the constructs underlying IQ tests helps in interpreting the results. Modern neuropsychological assessments are built upon several foundational theories:
1.  **Spearman's "g" Factor (1904):** Proposes that intelligence is a single, underlying, generalized cognitive capacity ("g") that dictates performance across all mental tasks.
2.  **Thurstone's Modular Capabilities (1938):** Argues that intelligence is not a single entity but a range of separate, distinct, and modular capabilities (e.g., verbal comprehension, numerical ability).
3.  **Cattell-Horn-Carroll (CHC) Theory:** The dominant contemporary model, which divides intelligence into two primary domains:
    *   *Fluid Intelligence:* The ability to reason, problem-solve in novel situations, and identify patterns independent of acquired knowledge. 
    *   *Crystallized Intelligence:* The application of acquired knowledge, learned experience, and vocabulary.

### Classification of Intelligence and Intellectual Disability
IQ scores follow a normal distribution bell curve. The clinical classification of these scores dictates diagnostic boundaries, particularly for distinguishing normal variations from intellectual developmental disorders. 

**Mnemonic for Intellectual Disability (ID) Severity:** 
**M**y **M**other **S**peaks **P**rofoundly (*Mild, Moderate, Severe, Profound*)

| IQ Score Range | Clinical Classification | Adaptive Functioning & Clinical Notes |
| :--- | :--- | :--- |
| **> 120** | Superior / Very Superior | Functions highly above average in conceptual, social, and practical domains. |
| **110–119** | High Average | Solidly above average cognitive abilities. |
| **90–109** | Average (Normal) | Statistically normal intelligence. |
| **80–89** | Low Average / Borderline | Generally functions independently but may require more effort for complex academic tasks. |
| **70–79** | Borderline Intellectual Functioning (BIF) | *Not a formal disorder but a condition of clinical attention.*<br>Patients struggle with complex executive functioning and abstract reasoning but do not meet full criteria for Intellectual Disability. |
| **50–69** | **Mild** Intellectual Disability | Educable up to approximately a 6th-grade level.<br>Often not distinguished from normal until later childhood when academic demands increase. |
| **35–49** | **Moderate** Intellectual Disability | Trainable for semi-skilled or unskilled work under supervision.<br>Language develops slowly; rarely progresses beyond a 2nd-grade academic level. |
| **20–34** | **Severe** Intellectual Disability | Minimal speech and poor motor development.<br>Can contribute partially to self-maintenance under complete supervision. |
| **< 20** | **Profound** Intellectual Disability | Gross disability requiring continuous nursing care and life support.<br>Minimal capacity for sensorimotor functioning. |

*Note: For a diagnosis of Intellectual Disability, the patient must have an IQ approximately 2 SDs below the mean (IQ < 70, accounting for a ±5 point measurement error) AND concurrently demonstrate significant deficits in adaptive functioning (conceptual, social, practical domains) with an onset before age 18.*

### Commonly Used IQ Assessment Tools
Different testing instruments are utilized based on the patient's age, literacy level, and cultural background. 

| Assessment Tool | Target Population | Key Features & Clinical Utility |
| :--- | :--- | :--- |
| **Wechsler Adult Intelligence Scale (WAIS)** | 16 to 89 years | The gold standard for adults.<br>Yields a Full-Scale IQ (FSIQ), Verbal IQ (VIQ), and Performance IQ (PIQ). |
| **Wechsler Intelligence Scale for Children (WISC)** | 6 to 16 years | Useful for detecting Specific Learning Disorders by analyzing scatter across verbal and performance subtests. |
| **Wechsler Preschool and Primary Scale of Intelligence (WPPSI)** | 3 to 7 years | Adapted for early childhood developmental screening. |
| **Stanford-Binet Intelligence Scale** | 2 to 24 years | The original intelligence test format.<br>Relies heavily on pictures, drawings, and objects for young children; generates both a mental age score and an IQ. |
| **Kaufman Assessment Battery for Children (K-ABC)** | 2.5 to 12.5 years | Grounded in neuropsychology.<br>Differentiates simultaneous vs. sequential processing and compares intellectual capacity with acquired knowledge. |
| **Raven's Progressive Matrices** | Children & Adults (Group or Individual) | Tests non-verbal, fluid intelligence and abstract reasoning through pattern recognition.<br>Highly useful for illiterate or non-verbal populations. |
| **Bhatia's Battery of Performance Tests** | Adults & Children (India) | Performance-based testing.<br>Extensively used in India for patients lacking formal education or literacy. |
| **Seguin Form Board Test** | Children < 10 years (Primarily 3-6 years) | Assesses visuospatial coordination, speed, and accuracy in arranging shapes into a board. |

### Clinical Interpretation and Diagnostic Caveats

**1. Verbal IQ (VIQ) vs. Performance IQ (PIQ) Discrepancies**
Historically, VIQ was associated with left-hemisphere functioning (language, semantic memory) and PIQ with right-hemisphere functioning (spatial skills, visual-motor integration). While modern neuroscience recognizes more overlap (e.g., speed and sustained concentration affect both), significant discrepancies between these scores are highly indicative of specific learning disorders, localized brain damage, or neurodevelopmental disparities. 

**2. State-Dependent Variables Influencing Test Scores**
An IQ score is not perfectly static. Several transient factors can artificially depress a patient's true cognitive potential on the day of testing:
*   *Psychiatric Illness:* Severe anxiety, major depressive disorder, or active psychosis can impair concentration, working memory, and psychomotor speed, leading to artificially low scores. 
*   *Motivation and Effort:* Apathy, fatigue, or malingering (often assessed via Symptom Validity Tests) must be ruled out if the effort appears poor.

**3. The Flynn Effect**
When evaluating older scores or interpreting data longitudinally, clinicians must account for the *Flynn Effect*. This phenomenon describes overly high IQ scores that result from using out-of-date test norms, as average population intelligence test scores have historically drifted upward over generations. 

**4. Specific Learning Disorder (SLD) vs. Intellectual Disability (ID)**
A crucial differential diagnosis involves distinguishing SLD from ID. 
*   In **Specific Learning Disorder**, the patient has a normal overall intelligence (IQ > 70) but exhibits a significant discrepancy in one specific academic skill (e.g., dyslexia for reading, dyscalculia for math) that is substantially below what is expected for their chronological age and overall IQ.
*   In **Intellectual Disability**, the cognitive deficit is global, affecting working memory, processing speed, verbal, and performance domains comprehensively, alongside adaptive functioning deficits.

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
