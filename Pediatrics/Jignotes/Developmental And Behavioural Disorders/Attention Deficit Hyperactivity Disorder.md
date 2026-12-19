---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 24
---


# Attention Deficit Hyperactivity Disorder (ADHD)

Attention Deficit Hyperactivity Disorder (ADHD) is the most common neurodevelopmental disorder of childhood. It is characterized by a persistent and pervasive triad of inattention, hyperactivity, and impulsivity that significantly interferes with a child's educational, social, and occupational functioning. 

### Epidemiology and Etiology
*   **Prevalence:** Widely prevalent globally (e.g., estimated at 1.3 per 1000 in India). 
*   **Genetics:** Exhibits a strong genetic component demonstrated by family, twin, and adoption studies. Later children in large families are frequently at a higher risk.
*   **Neurobiology:** Primarily linked to defects in dopamine neurotransmission and monoamine neurotransmission. 
*   **Environmental Factors:** Intrauterine adversity (like fetal alcohol syndrome), low birth weight, and severe early emotional deprivation or childhood trauma. Some epidemiological research indicates a possible link between food additives/preservatives and hyperactivity levels.

---

### Clinical Features: The Classic Triad

The clinical presentation is dominated by three main symptom clusters. Children may have a combined presentation, or predominantly inattentive / predominantly hyperactive-impulsive presentations.

| Symptom Domain | Key Clinical Manifestations |
| :--- | :--- |
| **Inattention** | • Difficulty sustaining attention or concentrating <br> • Moves quickly from task to task <br> • Appears disorganized and forgetful in daily activities <br> • Frequently loses or misplaces things <br> • Does not follow through on instructions or details |
| **Hyperactivity** | • Restless and fidgety (always "on the go") <br> • Struggles to sit still; leaves seat frequently <br> • Always fiddling with objects <br> • Talks excessively |
| **Impulsivity** | • Interrupts or intrudes on others' conversations or games <br> • Blurts out answers before questions are completed <br> • Severe difficulty awaiting their turn |

---

### Diagnostic Criteria (DSM-5)

Diagnosis relies on thorough history-taking from parents and teachers, as there is no single biological marker or neuroimaging test for ADHD. The Diagnostic and Statistical Manual of Mental Disorders (DSM-5) outlines the following core criteria:
1.  **Age of Onset:** Symptoms must be present before **12 years of age** (Note: earlier criteria required onset before 7 years).
2.  **Duration:** The abnormal patterns of behavior must be chronic, lasting for **at least 6 months**.
3.  **Pervasiveness:** Symptoms must be present in **at least two different social settings** (e.g., at home, at school, or with relatives/friends).
4.  **Functional Impairment:** Clear evidence that the symptoms interfere with or reduce the quality of social, academic, or occupational functioning.
5.  **Exclusion:** Symptoms are not better explained by another psychiatric disorder or [[Somatotropes|intellectual disability]].

> **Mnemonic for ADHD Triad:**
> **The "FIRED" up child:**
> **F**idgety (Hyperactivity)
> **I**mpulsive (Impulsivity)
> **R**estless (Hyperactivity)
> **E**asily **D**istracted (Inattention)

---

### Differential Diagnosis (ADHD Mimics)

Before labeling a child with ADHD, it is crucial to rule out other biological or psychiatric explanations that can mimic inattention and hyperactivity.

| Category | Conditions to Exclude |
| :--- | :--- |
| **Sensory Deficits** | Hearing impairment, Visual impairment |
| **Neurological** | Absence epilepsy (child appears "trance-like" or day-dreaming), [[Cerebral palsy]] (mild forms with cognitive issues) |
| **Developmental** | Autism spectrum disorder, Global developmental delay, [[Specific learning disability]] (e.g., Dyslexia) |
| **Psychosocial** | Post-traumatic stress disorder, severe parenting problems causing insecurity, Child abuse |

---

### Common Comorbidities

Children with ADHD have a very high rate of co-existing psychiatric and developmental conditions, which can complicate management and worsen prognosis if left unaddressed.
*   **Behavioral & Psychiatric:** Conduct disorder, [[Oppositional defiant disorder]], Autism spectrum disorder, Anxiety disorders, Depression, Bipolar illness.
*   **Developmental & Neurological:** Specific learning disability, [[Tic disorder]] (including Tourette's syndrome), [[Epilepsy]].
*   **Physical & Sleep:** Sleep problems, [[Pediatrics/Jignotes/Developmental And Behavioural Disorders/Enuresis]], [[Encopresis]], Childhood obesity.

> [!warning] Diagram Alert
> algorithm for diagnostic evaluation and stepwise management of adhd in children

---

### Management and Interventions

Treatment requires a multidisciplinary approach involving pediatricians, psychologists, parents, and educators. Medicalizing the behavior should be balanced with structural support.

#### 1. Non-Pharmacological Interventions (First-Line for Mild/Moderate ADHD)
*   **Behavioural Therapy:** Aims to modify unhelpful behaviors. Requires immediate positive reinforcement and praising of good behavior.
*   **Psychotherapy & Parent Training:** Educational programs for parents to maintain consistent discipline and reasonable expectations.
*   **Educational Support:** Formulating an individualized education plan with the school's special educational needs coordinator.
*   **Dietary Manipulation:** In a small proportion of children, a carefully applied exclusion diet (eliminating specific additives) or supplementation with long chain fatty acids may yield behavioral improvements. Must be supervised by a registered dietician.

#### 2. Pharmacological Therapy (For Severe ADHD or Non-Responders)
When behavioral intervention is insufficient, medications altering dopamine neurotransmission and norepinephrine are indicated.
*   **Stimulant medication (First-line):** 
    *   *Drugs:* Methylphenidate, Dexamphetamine.
    *   *Side Effects:* Appetite impairment, growth retardation, anxiety, insomnia, and rarely psychosis.
*   **Non-stimulant drugs (Second-line):** 
    *   *Drugs:* Atomoxetine, Clonidine (an alpha-2 agonist).
    *   *Side Effects:* Atomoxetine carries a specific warning for potential suicidal ideation.

*Optimal management often involves a combined approach of both medication and behavioral therapy, as behavioral techniques are more easily utilized when the child's focus is enhanced by medication.*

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
