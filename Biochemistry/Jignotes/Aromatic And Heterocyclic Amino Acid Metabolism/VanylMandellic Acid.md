---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 517
---

# VanylMandellic Acid

### Vanillylmandelic Acid (VMA)

Vanillylmandelic acid (VMA), also known as 3-methoxy-4-hydroxymandelic acid, is the major terminal metabolic excretion product of the [[catecholamines]] [[epinephrine]] (adrenaline) and [[norepinephrine]] (noradrenaline). It is a critical concept within the scope of aromatic amino acid metabolism, specifically tracing back to the amino acid [[tyrosine]].

#### Overview & Metabolic Origin
*   **Precursor Amino Acid:** Tyrosine (an aromatic amino acid).
*   **Intermediate Pathway:** Tyrosine is hydroxylated and decarboxylated to form [[Dopamine Precursor - Levodopa|dopamine]], which is further converted into the catecholamines norepinephrine and epinephrine.
*   **Enzymatic Degradation:** The degradation of these active neurotransmitters by the enzymes Monoamine oxidase (MAO) and Catechol-O-methyltransferase (COMT) ultimately yields Vanillylmandelic acid (VMA).

> [!warning] Diagram Alert
> Flowchart showing the catabolic pathway of Tyrosine to Catecholamines and their terminal degradation products including VMA

#### Catecholamine Degradation Products
Different catecholamines yield specific terminal degradation products that are excreted in the urine. 

| Original Catecholamine | Major Terminal Metabolite |
| :--- | :--- |
| Epinephrine | Vanillylmandelic acid (VMA) |
| Norepinephrine | Vanillylmandelic acid (VMA) |
| Dopamine | Homovanillic acid (HVA) |

*Note: While VMA is the specific end-product of epinephrine and norepinephrine, HVA is the specific end-product of dopamine metabolism.*

#### Clinical Significance & Diagnostic Utility
The measurement of VMA is a cornerstone in clinical biochemistry for diagnosing specific neuroendocrine tumors.

*   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]:** A tumor of the [[adrenal medulla]] characterized by episodic or sustained overproduction of catecholamines. Patients typically present with palpitations, profuse sweating, and headache. 
    *   **Diagnostic Test:** A 24-hour urinary test for VMA is highly utilized due to its **highest specificity** for pheochromocytoma. (Note: while free metanephrines offer the highest sensitivity, VMA offers the highest specificity).
*   **[[Neuroblastoma]]:** A common childhood cancer of the [[Autonomic Nervous System|sympathetic nervous system]]. Elevated urinary excretion of VMA (along with HVA) acts as an important tumor marker for diagnosis and monitoring of this condition.

#### Mnemonic
To remember the clinical associations of VMA, remember **"VMA"**:
*   **V**ery
*   **M**alignant
*   **A**drenals (Reminds you of Pheochromocytoma and Neuroblastoma originating from adrenal/sympathetic tissues). 

To remember the parent compounds: 
*   **N.E.V.er** forget: **N**orepinephrine and **E**pinephrine make **V**MA.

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
