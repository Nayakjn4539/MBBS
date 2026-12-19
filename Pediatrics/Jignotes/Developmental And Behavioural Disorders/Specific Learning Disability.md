---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 25
---

# Specific Learning Disability

### Definition and Overview

Specific learning disability (SLD) is a persistent disorder involving one or more of the basic psychological processes required for understanding or using language, whether spoken or written. It manifests as a significant discrepancy between an individual's innate intelligence quotient (IQ) and their actual academic achievement. 

Crucially, this impairment is **not** the result of [[Somatotropes|intellectual disability]], visual impairment, hearing impairment, motor handicaps, or psychosocial deprivation. The deficits must persist for at least 6 months despite the implementation of targeted interventions.

### Epidemiology and Etiology

*   **Prevalence**: Affects 5–15% of school-going children.
*   **Gender**: Significantly more common in boys.
*   **Pathogenesis**: The exact etiology remains elusive, but it is believed to result from functionally disrupted networks within the cerebral cortex despite intact gross neuroanatomy.
*   **Social Factors**: Epidemiological data suggest higher prevalence rates in children living in poverty and in certain demographic subsets.

### Types of Specific Learning Disabilities

The three primary domains of specific learning disability can occur in isolation or overlap with one another. Dyslexia is the most common, accounting for approximately 80% of all SLD cases.

| Type of SLD | Primary Deficit | Common Clinical Presentations |
| :--- | :--- | :--- |
| **Dyslexia** | Reading | Reading slowly and incorrectly, skipping lines while reading aloud, decoding difficulties. It often involves deficits in short-term memory, sequencing, and spatial ability (e.g., confusing left and right). |
| **Dysgraphia** | Writing | Illegible handwriting, poor sequencing of thoughts on paper, repeated spelling mistakes, and visuomotor/perceptual difficulties. |
| **Dyscalculia** | Mathematics | Difficulty comprehending numerical concepts, inability to perform simple mathematical calculations or memorize arithmetic facts. |

*Mnemonic for the types of SLDs: The 3 D's of Learning Disability*
*   **D**yslexia (Reading)
*   **D**ysgraphia (Writing)
*   **D**yscalculia (Arithmetic)

### Clinical Features and Diagnosis

Children with specific learning disability have preserved cognition, vision, and hearing, but exhibit a marked underachievement in school. The diagnosis is clinical and relies on specific criteria.

*   **Academic Symptoms**:
    *   Reading slowly and inaccurately.
    *   Skipping lines while reading aloud.
    *   Making repeated spelling mistakes.
    *   Untidy or illegible handwriting with poor spatial organization on paper.
    *   Inability to perform simple mathematics appropriate for age.
*   **Psychosocial Impact**:
    *   These children are frequently, and incorrectly, labeled as "lazy" or "not trying".
    *   Repeated academic failure often leads to secondary emotional and behavioral issues, including depression, poor self-esteem, school refusal, or conduct disorder.
    *   They may develop a defensive or angry attitude towards school systems and teachers.
*   **Diagnostic Criteria (DSM-5)**:
    *   Requires the fulfillment of predefined criteria in reading, writing, and/or arithmetic skills.
    *   Impairment must be persistent for at least **6 months** despite targeted educational interventions.
    *   Confirmation of a significant discrepancy between aptitude (measured by standardized intelligence tests like the Wechsler Intelligence Scale for Children) and achievement.

> [!warning] Diagram Alert
> Flowchart depicting the diagnostic approach to a child with poor scholastic performance, differentiating Specific Learning Disability from Intellectual Disability, ADHD, and sensory impairments

### Common Comorbidities

Children with SLD frequently present with overlapping neurodevelopmental or psychiatric conditions, which must be actively screened for and managed:
*   [[Attention deficit hyperactivity disorder]] (ADHD)
*   [[Epilepsy]]
*   [[Tic disorder]]
*   Obsessive compulsive disorder (OCD)

### Management

There is no pharmacological cure for SLD itself; management requires a coordinated, multidisciplinary approach focused on educational adaptation and psychological support. 

*   **Remedial education**: The cornerstone of management. It involves active participation from both the school and parents.
*   **Educational Concessions and Bypass Strategies**: Tailored to the child's primary deficit. Examples include allowing extra time for examinations, providing a scribe for children with severe dysgraphia, or using auditory learning tools for children with dyslexia.
*   **Psychological Support**: Essential to address poor self-esteem, depression, and prevent the development of conduct disorder.
*   **Management of Comorbidities**: If co-existing attention deficit hyperactivity disorder is present, it should be treated appropriately (e.g., behavioral therapy, methylphenidate) to optimize the child's ability to focus on remedial interventions.

---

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
