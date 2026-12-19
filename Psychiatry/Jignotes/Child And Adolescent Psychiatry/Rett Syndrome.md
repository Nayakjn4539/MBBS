---
status: pending
tags: []
subject: Psychiatry
topic: Child And Adolescent Psychiatry
up: 203
---

# Rett Syndrome

Rett Syndrome is a progressive, neurodevelopmental disorder that leads to severe cognitive and physical impairment. It is currently categorized under the Autism Spectrum Disorder umbrella in the DSM-5. After an initial period of apparently normal development, patients experience a profound and characteristic regression in motor, cognitive, and communicative milestones. 

### Epidemiology and Genetics
*   **Target Population:** Occurs almost exclusively in females, with a prevalence of approximately 1 in 8,500. The condition is generally considered lethal in males.
*   **Genetic Basis:** Caused by mutations or deletions in the *MECP2* gene on the X chromosome. 
*   **Inheritance:** X-linked dominant, though the vast majority of cases arise from *de novo* (spontaneous) mutations rather than being inherited.

### Clinical Presentation and Progression
The clinical course of Rett syndrome is distinct and progresses through specific stages of deterioration. 

1.  **Early Normalcy and Growth Deceleration:** Children typically show normal prenatal and perinatal development, including a normal head circumference at birth. Between the ages of 5 to 30 months (most typically 6 to 18 months), there is a noticeable plateau in developmental milestones. This is accompanied by a marked deceleration in head growth, leading to acquired microcephaly.
2.  **Profound Regression:** The child experiences a partial or complete loss of previously acquired speech and language. There is a simultaneous loss of purposive, fine motor hand skills.
3.  **Characteristic Stereotypies:** As purposeful hand movements are lost, they are replaced by highly characteristic, midline stereotypic hand movements. The most classic presentations are hand-wringing or hand-washing motions.
4.  **Autonomic and Respiratory Dysregulation:** Patients exhibit disorganized breathing patterns, which classically include intermittent hyperventilation, breath-holding spells, and apnea. *Crucially, these respiratory abnormalities typically occur only when the child is awake and normalize during sleep*.
5.  **Neurological and Motor Decline:** As the disease progresses, children develop trunk ataxia, apraxia, and a broad-based, unsteady gait. Muscle tone shifts from initial hypotonia to severe spasticity and rigidity by middle childhood. 
6.  **Associated Medical Complications:** 
    *   **Seizures:** Epilepsy is extremely common, occurring in up to 75% of patients, with early onset before 8 years of age.
    *   **Cardiac:** Patients are at high risk for prolonged QT syndrome.
    *   **Orthopedic/Gastrointestinal:** Severe kyphoscoliosis or scoliosis, and gastrointestinal dysmotility (reflux, constipation) frequently develop.

### Easy-to-Remember Mnemonic: *MECP2*
To remember the core clinical features and genetics of Rett Syndrome, use the name of the mutated gene itself:

*   **M** – **M**icrocephaly (acquired deceleration of head growth) and **M**otor regression.
*   **E** – **E**pilepsy (highly prevalent) and **E**EG abnormalities.
*   **C** – **C**ommunication and Cognitive loss (severe mental handicap).
*   **P** – **P**urposive hand movements lost (replaced by wringing/washing) and **P**rolonged QT syndrome.
*   **2** – Starts between **1 to 2** years of age (typically 7–24 months).

### Diagnostic Features and Differential Diagnosis
Differentiating Rett Syndrome from other neurodevelopmental disorders, specifically classic Autism, is highly testable. 

| Disorder | Key Differentiating Features |
| :--- | :--- |
| **Rett Syndrome** | <br><ul><li>Affects almost exclusively females.</li><li>Clear deceleration of head growth (acquired microcephaly).</li><li>Loss of purposeful hand movements replaced by specific "hand-washing" stereotypies.</li><li>Social interest is often maintained ("social smile" remains), even though interactive skills are impaired.</li><li>Deliberate self-injury and complex routines are rare.</li></ul> |
| **Autism Spectrum Disorder** | <br><ul><li>Higher prevalence in males.</li><li>Head growth is usually normal or may show macrocephaly.</li><li>Hand stereotypies (e.g., flapping) exist, but purposive hand skills are generally retained.</li><li>Social reciprocity is severely impaired, and children may treat people as inanimate objects.</li><li>Complex repetitive routines and preoccupations are highly characteristic.</li></ul> |

### Course, Prognosis, and Management
*   **Course:** The disorder is neurodegenerative. By adolescence or early adulthood (after 10 years of disease progression), many patients become completely wheelchair-bound with severe muscle wasting, rigid spasticity, and an absence of language abilities. Receptive and expressive language abilities rarely progress beyond that of a 1-year-old.
*   **Brain Pathology:** Cerebral atrophy is common, accompanied by decreased pigmentation in the substantia nigra, pointing towards dopaminergic nigrostriatal system abnormalities. 
*   **Management:** Treatment is primarily supportive, symptomatic, and multidisciplinary. 
    *   **Pharmacotherapy:** **Trofinetide** is an FDA-approved drug for Rett syndrome that acts to increase IGF-1 signaling, improving some neurodevelopmental symptoms. Anticonvulsants are utilized to manage comorbid epileptic seizures.
    *   **Supportive Care:** Involves physical therapy to delay scoliosis and spasticity, nutritional support for gastrointestinal dysmotility, and careful cardiac monitoring due to the risk of prolonged QT intervals.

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
