---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 469
---

# Ziprasidone

### Overview
Ziprasidone is a second-generation (atypical) antipsychotic agent used primarily in the treatment of [[schizophrenia]] and other psychoses. It is distinguished from other agents in its class by its unique receptor binding profile, specific administration requirements, and a highly favorable metabolic side-effect profile, albeit with important cardiovascular considerations.

### Mechanism of Action
*   **Receptor Antagonism:** Like other [[atypical antipsychotics]], it acts as an antagonist at both dopamine D2 receptors and serotonin 5-HT2 receptors. This dual blockade helps reduce the positive symptoms of schizophrenia while maintaining a lower tendency for extrapyramidal side effects (EPS).
*   **Reuptake Inhibition:** Uniquely, Ziprasidone exhibits moderately potent inhibition of both [[serotonin]] (5-HT) and [[norepinephrine]] (NA) reuptake. This provides the drug with additional anxiolytic properties and antidepressant properties.

> [!warning] Diagram Alert
> Flowchart illustrating the dual action of Ziprasidone: post-synaptic receptor blockade (D2 and 5-HT2 receptors) and pre-synaptic reuptake inhibition (Serotonin and Norepinephrine transporters)

### Clinical Uses
*   **Schizophrenia and [[Bipolar Disorder]]:** Effective in managing psychotic symptoms.
*   **Organic brain syndromes:** It is a preferred agent (alongside haloperidol, [[risperidone]], and [[aripiprazole]]) for treating delirium and [[Vascular Dementia|dementia]] accompanied by psychotic features on a short-term basis. This is largely because it lacks antimuscarinic properties, which could otherwise worsen confusion and cognitive impairment in the elderly.

### Pharmacokinetics and Administration
*   **Food Requirement:** The oral absorption of Ziprasidone is highly dependent on food intake. The oral dose must be administered with a meal containing at least 350 to 500 kcal to properly facilitate absorption. 

### Adverse Effects and Safety Profile
While Ziprasidone is generally well-tolerated, it carries specific risks that require careful clinical monitoring:
*   **QT Prolongation (Most Critical Risk):** It causes a dose-related prolongation of the Q-T interval on the electrocardiogram (ECG). This imparts a potential to induce serious [[cardiac arrhythmias]], making it crucial to avoid in patients with predisposing factors or those concurrently taking other QT-prolonging drugs.
*   **Gastrointestinal:** Nausea and vomiting are common side effects.
*   **Cardiovascular:** It can cause modest [[Postural Hypotension|hypotension]].
*   **Central Nervous System:** It is mildly sedating.

### Key Advantages (What Ziprasidone Lacks)
Ziprasidone is often chosen for what it *does not* cause:
*   **Metabolic Profile:** It is considered highly favorable metabolically. It has a minimum risk of causing weight gain, [[hyperlipidemia]], [[Metabolic Syndrome|insulin resistance]], or blood sugar elevation. 
*   **Extrapyramidal side effects (EPS):** It has a low propensity to cause EPS.
*   **Endocrine:** It has a low propensity to cause [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]].
*   **Anticholinergic:** It lacks antimuscarinic effects (e.g., no dry mouth, blurred vision, or [[urinary retention]]).
*   **Neurological:** It has little to no effect on lowering the seizure threshold, making it safer for patients with seizure risks compared to drugs like [[clozapine]].

### Mnemonics for Recall
**1. The "ABCZ" of Weight-Neutral Antipsychotics**
Antipsychotics with near **Zero** weight gain (weight neutral):
*   **A** - Aripiprazole
*   **B** - Brexpiprazole
*   **C** - Cariprazine
*   **Z** - **Ziprasidone**

**2. The "Zipper" Hook**
Think of a **Zipper** on a pair of pants. **Ziprasidone** helps you "zip" your pants easily (because it is **weight-neutral**), but the zipper "stretches" from your pants up to your chest (causes **QT prolongation**).

### Summary Table: Ziprasidone Profile

| Feature | Description |
| :--- | :--- |
| **Class** | Second-generation (atypical antipsychotic) |
| **Mechanism** | D2 receptor antagonist, 5-HT2 receptor antagonist, Serotonin reuptake inhibitor, Norepinephrine reuptake inhibitor |
| **Major Risk** | QT interval prolongation / Cardiac arrhythmias |
| **Metabolic Risk** | Minimal/Neutral (weight gain, [[Blood glucose homeostasis\|blood glucose]] elevation) |
| **Administration** | Must be taken with a high-calorie meal (>350-500 kcal) |
| **Noted Benefits** | Low EPS, low hyperprolactinemia, lacks antimuscarinic effects |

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
