---
status: pending
tags: []
subject: Psychiatry
topic: Public Health And Other Topics
up: 267
---

# Rights of Persons with Disability Act

# Rights of Persons with Disabilities (RPwD) Act

## Historical Context and Evolution
The Rights of Persons with Disabilities (RPwD) Act is a landmark legislation that replaces older acts, namely the National Disability Act and the Persons with Disabilities (Equal Opportunities, Protection of Rights, and Full Participation) Act of 1995. The older 1995 Act was historically significant because it explicitly brought psychiatric disorders and mental retardation under the purview of disability law, ensuring non-discrimination and affirmative action. The current RPwD Act vastly modernizes these concepts, adopting inclusive terminology and significantly expanding the scope of recognized psychiatric and neurodevelopmental disabilities to align with global human rights standards.

## Key Terminology Shift
A major clinical and legal update in the RPwD Act involves the discontinuation of stigmatizing medical language.
*   *Outdated Term:* The term **Mental Retardation** is strictly **no longer used** in clinical and legal settings under the new guidelines.
*   *Modern Term:* It has been officially replaced by **Intellectual Developmental Disorder** or **Disorder of Intellectual Development**.

## Psychiatric Conditions Covered Under the RPwD Act
The Act encompasses a broad spectrum of neurodevelopmental and psychiatric conditions to ensure individuals receive necessary accommodations, social welfare, and legal protections.

**Mnemonic to remember Psychiatric Inclusions:** ***I AM S*pecial**
*   **I** – **I**ntellectual Developmental Disorder
*   **A** – **A**utism Spectrum Disorder
*   **M** – **M**ental Illness
*   **S** – **S**pecific Learning Disorder (Newly Added)

| Condition Category | Detailed Description & Clinical Note |
| :--- | :--- |
| **Intellectual Developmental Disorder** | Formerly known as mental retardation.<br>Refers to significant, lifelong limitations in both intellectual functioning (reasoning, problem-solving) and adaptive behavior manifesting during the developmental period. |
| **Mental Illness** | Encompasses substantial disorders of thinking, mood, perception, orientation, or memory that grossly impair judgment, behavior, or the capacity to recognize reality. |
| **Autism Spectrum Disorder (ASD)** | A neurodevelopmental disorder characterized by severe deficits in social communication, poor eye contact, and restricted, repetitive patterns of behavior. |
| **Specific Learning Disorder (SLD)** | *Newly added condition under the RPwD Act.*<br>Includes developmental and scholastic learning disorders like dyslexia (impairment in reading), dysgraphia (impairment in written expression), and dyscalculia (impairment in mathematics) despite normal overall intelligence. |

## Assessment of Disability and Benchmark Criteria
To avail the benefits, reservations, and legal protections provided by the government, the severity of the psychiatric disability must be systematically quantified.

1.  **Benchmark Disability Definition:** An individual must possess at least **40%** of a specified disability to be legally recognized as having a "Benchmark Disability". Meeting or exceeding this $\ge$ 40% threshold legally qualifies the person for government benefits, job reservations, and targeted social support.
2.  **Standardized Assessment Tool:** The **IDEAS** (**I**ndian **D**isability **E**valuation and **A**ssessment **S**cale) is the specific, standardized instrument used by medical boards to objectively assess and calculate the percentage of disability in patients with mental illness.

## Core Provisions and Rights Guaranteed
Building upon its foundational predecessors, the RPwD Act ensures comprehensive welfare through several socio-medical domains:
*   **Prevention and Early Detection:** Mandates government and healthcare initiatives to detect disabilities early in the developmental phase and implement interventions to prevent their progression.
*   **Affirmative Action and Employment:** Provides mandatory reservations in government jobs, vocational training programs, and educational institutions for those meeting the benchmark disability threshold.
*   **Non-Discrimination:** Strictly prohibits discrimination in social, occupational, and educational settings, ensuring individuals with psychiatric disabilities have equal opportunities for full societal participation.
*   **Rehabilitation:** Envisages mandatory financial and infrastructural support for physical, psychosocial, and vocational rehabilitation to maximize the individual's economic usefulness, independence, and overall quality of life.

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
