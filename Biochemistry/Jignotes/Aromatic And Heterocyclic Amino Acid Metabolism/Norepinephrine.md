---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 515
---
# Norepinephrine

Norepinephrine (also known as [[Norepinephrine|Noradrenaline]]) is a critical catecholamine derived from the aromatic amino acid [[Tyrosine]]. It functions both as a potent [[Neurotransmitter Exocytosis\|neurotransmitter]] within the [[central nervous system]] and [[Autonomic Nervous System\|sympathetic nervous system]], and as an endocrine [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormone]] released by the [[adrenal medulla]] into the bloodstream.

#### Biosynthesis of Norepinephrine
The synthesis of norepinephrine and other catecholamines takes place primarily in the chromaffin cells of the adrenal medulla and in sympathetic nerve terminals. The pathway is a sequential modification of Tyrosine.

> [!warning] Diagram Alert
> Flowchart showing the biosynthesis of catecholamines from Tyrosine to Epinephrine, including all intermediate structures, enzymes, and cofactors

**Sequential Steps of Synthesis:**
1. **Hydroxylation of Tyrosine (Rate-Limiting Step)**
   * **Reactant:** Tyrosine
   * **Enzyme:** Tyrosine hydroxylase (a monooxygenase)
   * **Cofactor:** Tetrahydrobiopterin ($BH_4$) and $O_2$
   * **Product:** DOPA (3,4-Dihydroxyphenylalanine)
2. **Decarboxylation of DOPA**
   * **Reactant:** DOPA
   * **Enzyme:** DOPA decarboxylase (also known as Aromatic amino acid decarboxylase)
   * **Cofactor:** Pyridoxal phosphate (PLP / [[Vitamin B6]])
   * **Product:** [[Dopamine Precursor - Levodopa|Dopamine]]
3. **Hydroxylation of Dopamine**
   * **Reactant:** Dopamine
   * **Enzyme:** Dopamine beta-hydroxylase
   * **Cofactor:** Ascorbic acid ([[Vitamin C]]), $O_2$, and [[Copper]] ($Cu^{2+}$)
   * **Product:** Norepinephrine

*(Note: In the adrenal medulla, Norepinephrine undergoes one final stepâ€”N-methylation by the enzyme Phenylethanolamine N-methyltransferase (PNMT), utilizing [[S-adenosylmethionine]] (SAM) as a methyl donor, to become [[Epinephrine]]. However, in sympathetic postganglionic neurons, the pathway stops at Norepinephrine).*

| Step | Enzyme | Essential Cofactor / Coenzyme | Product |
| :--- | :--- | :--- | :--- |
| 1 | Tyrosine hydroxylase | Tetrahydrobiopterin ($BH_4$) | DOPA |
| 2 | DOPA decarboxylase | Pyridoxal phosphate (PLP) | Dopamine |
| 3 | Dopamine beta-hydroxylase | Ascorbic acid (Vit C), Copper | Norepinephrine |
| 4 | Phenylethanolamine N-methyltransferase | S-adenosylmethionine (SAM) | Epinephrine |

> **Mnemonic for Catecholamine Synthesis:**
> **"T**ired **D**rivers **D**on't **N**avigate **E**asily" 
> **T**yrosine $\rightarrow$ **D**OPA $\rightarrow$ **D**opamine $\rightarrow$ **N**orepinephrine $\rightarrow$ **E**pinephrine

#### Physiological and Metabolic Roles
As a key component of the "fight-or-flight" response, Norepinephrine regulates both cardiovascular tone and energy metabolism during states of stress, cold, exercise, and [[Hypoglycemia in neonate|hypoglycemia]].

* **Carbohydrate Metabolism:** Stimulates [[glycogenolysis]] (breakdown of glycogen) in the liver and muscle, leading to an increase in blood glucose levels.
* **Lipid Metabolism:** Activates [[hormone-sensitive lipase]] in adipose tissue, driving [[lipolysis]] and increasing circulating [[free fatty acids]].
* **Cardiovascular System:** Acts on [[adrenergic receptors]] to increase cardiac output, heart rate, and induce peripheral vasoconstriction, effectively raising [[blood pressure]].

#### Catabolism and Degradation
Norepinephrine has a very short half-life and is rapidly degraded following its release. The degradation is carried out by two main enzymes:
1. **Monoamine oxidase (MAO):** Causes oxidative deamination. Present mainly in mitochondria.
2. **Catechol-O-methyltransferase (COMT):** Causes O-methylation. Requires S-adenosylmethionine (SAM) as a methyl donor.

> [!warning] Diagram Alert
> Flowchart depicting the degradation of Norepinephrine and Epinephrine via MAO and COMT to form Vanillylmandelic Acid (VMA)

* **Intermediates:** Action of COMT on Norepinephrine produces Normetanephrine.
* **Final Excretory Product:** The ultimate breakdown product of both Norepinephrine and Epinephrine is **Vanillylmandelic acid (VMA)**, which is excreted in the urine. 

#### Clinical Significance

**1.[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]]**
* A rare, catecholamine-secreting tumor of the chromaffin cells in the adrenal medulla.
* **Symptoms:** Characterized by episodic release of Norepinephrine and Epinephrine, causing a classic triad: pounding headaches, profuse [[Sweating Mechanism\|sweating]], and palpitations with severe [[Systemic hypertension|hypertension]].
* **Diagnosis:** Confirmed by detecting markedly elevated levels of 24-hour urinary Vanillylmandelic acid (VMA), [[catecholamines]], and fractionated metanephrines (which offer the highest sensitivity).

**2. [[Neuroblastoma]]**
* A malignant tumor of neural crest origin, mostly seen in early childhood.
* Leads to overproduction of catecholamines. Like pheochromocytoma, it can be diagnosed by measuring elevated urinary Vanillylmandelic acid and Homovanillic acid (HVA).

**3. Pharmacology & Targeted Therapy**
* **MAO Inhibitors (MAOIs):** Drugs that inhibit Monoamine oxidase, thereby preventing the degradation of Norepinephrine and [[Serotonin]]. Used historically in the management of severe depression.
* **VMAT Inhibitors:** Reserpine blocks the vesicular monoamine transporter, preventing the storage of Norepinephrine in presynaptic vesicles, leading to its depletion.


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
