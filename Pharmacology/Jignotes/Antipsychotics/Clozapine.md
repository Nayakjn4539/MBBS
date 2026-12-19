---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 464
---

# Clozapine

Clozapine is the prototype agent of the atypical antipsychotic or second-generation antipsychotic (SGA) class. It is highly efficacious but requires rigorous clinical monitoring due to a unique and potentially severe side effect profile.

#### Mechanism of Action
Clozapine exerts its therapeutic effects through a broad spectrum of receptor blockade. 
*   **Receptor Targets:** It acts as an antagonist at multiple monoaminergic receptors, including 5-HT2 receptors, alpha-1 adrenergic receptors, and alpha-2 adrenergic receptors. It also possesses significant antagonistic activity at [[muscarinic receptors]] and H1 histamine receptors.
*   **Dopamine Activity:** Unlike typical antipsychotics, it has relatively weaker affinity and blockade at the dopamine D2 receptor. This weak D2 blockade explains why clozapine produces significantly fewer extrapyramidal symptoms (EPS) and causes little to no rise in prolactin levels.

> [!warning] Diagram Alert
> Flowchart illustrating the multi-receptor blockade of clozapine and the clinical correlation of each receptor antagonism (e.g., H1 = sedation, M1 = anticholinergic effects, 5-HT2/D2 = antipsychotic efficacy)

#### Clinical Indications
*   **Treatment-Resistant Schizophrenia:** It is the gold-standard and drug of choice for patients who do not respond to adequate trials of other antipsychotics. It provides a consistent 40% to 60% response rate in this refractory population. 
*   **Symptom Efficacy:** It is highly effective in improving both the positive and negative symptoms of [[schizophrenia]].
*   **[[Bipolar Disorder]] and Mania:** It exhibits a broad spectrum of efficacy and is approved/utilized for severe mood disorders, including acute mania and schizoaffective disorder.

**Dosing and Response:**
*   The therapeutic threshold for clinical response is a plasma concentration of 350 ng/mL, though some patients may require levels as high as 1000 ng/mL. 
*   Clinical response typically occurs after an average of 17 days once adequate therapeutic plasma concentrations are achieved.

#### Pharmacokinetics
*   **Absorption and Distribution:** Oral bioavailability is approximately 55%. The drug is highly lipophilic and is extensively bound to [[plasma proteins]] (>95%). 
*   **Metabolism:** It is heavily metabolized in the liver, primarily via the CYP1A2 isoenzyme. Minor metabolic pathways include CYP3A4, CYP2C19, CYP2D6, and glucuronyl transferase.
*   **Elimination:** The elimination half-life is highly variable, ranging from 12 hours up to 24 to 30 hours. 
*   **Lifestyle Interactions:** Smoking induces CYP1A2 enzymes, which can significantly accelerate the clearance of clozapine and lower its plasma concentration.

#### Adverse Effects and Toxicity
Clozapine is associated with a high burden of systemic side effects, necessitating strict monitoring protocols. 

| System | Clinical Manifestations and Notes |
| :--- | :--- |
| **Hematological** | Causes life-threatening [[agranulocytosis]] and severe [[neutropenia]]. Mandatory hematological monitoring is required; the drug must be discontinued immediately if the white blood cell count falls below 3,000/mmÂ³. |
| **Metabolic** | High metabolic burden resulting in significant weight gain, impaired glucose tolerance, worsening of [[diabetes mellitus]], and elevated serum triglycerides. |
| **Cardiovascular** | Can induce dose-dependent [[tachycardia]] (independent of orthostasis) and orthostatic hypotension. Carries a 1% risk of fatal [[myocarditis]] (usually in the first 6 weeks) and [[dilated cardiomyopathy]]. Monitor with [[troponin]] and [[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]] if suspected. |
| **Neurological** | Causes a dose-dependent lowering of the seizure threshold (seizure prevalence is 3% to 5%). Highly sedating due to H1 blockade. Rarely associated with neuroleptic malignant syndrome. |
| **Gastrointestinal** | Anticholinergic effects lead to severe [[constipation]] and potentially fatal ileus. Paradoxically causes significant sialorrhea (hypersalivation). |

#### Important Drug Interactions
*   **[[Carbamazepine]]:** Concomitant use is strictly contraindicated due to the overlapping risk of severe bone marrow suppression and potent CYP enzyme induction.
*   **Seizure Management:** If [[seizures]] occur during therapy, valproate (divalproex) is the preferred antiepileptic; however, it must be used cautiously as valproate carries its own risk for neutropenia which can complicate clozapine monitoring.

#### Mnemonic for Clozapine Adverse Effects
Remember the word **CLOZAPINE** to recall its diverse toxicity profile:
*   **C** - Constipation / Cardiomyopathy
*   **L** - Lipid elevation (serum triglycerides)
*   **O** - Orthostatic hypotension
*   **Z** - ZZZs ([[Sedation]])
*   **A** - Agranulocytosis
*   **P** - Prolactin remains normal / Pounding heart (Tachycardia)
*   **I** - Ileus / Impaired glucose tolerance
*   **N** - Neutropenia / Neuroleptic malignant syndrome (rare)
*   **E** - [[Epilepsy]] (lowers seizure threshold)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
