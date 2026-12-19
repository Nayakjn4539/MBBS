---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 516
---
# Epinephrine

### Overview of Epinephrine
Epinephrine (commonly known as adrenaline) is a biologically active biogenic amine and hormone belonging to the class of [[catecholamines]]. It is primarily synthesized and stored in the chromaffin cells of the [[adrenal medulla]]. 

### Biosynthesis of Epinephrine
The synthesis of epinephrine from the aromatic amino acid [[Tyrosine]] involves four sequential enzymatic steps. 

**Mnemonic to remember the synthesis pathway:**
* **T**homas **D**oes **D**rink **N**on-stop **E**spresso 
*(**T**yrosine → **D**OPA → **D**opamine → **N**orepinephrine → **E**pinephrine)*

1. **Ring Hydroxylation (The Rate-Limiting Step)**
   * **Reaction:** Tyrosine is hydroxylated to form DOPA (3,4-Dihydroxyphenylalanine).
   * **Enzyme:** Tyrosine hydroxylase.
   * **Cofactors:** Requires tetrahydrobiopterin and molecular oxygen ($O_2$).
2. **Decarboxylation**
   * **Reaction:** DOPA is decarboxylated to form [[Dopamine Precursor - Levodopa|Dopamine]].
   * **Enzyme:** DOPA decarboxylase (also called aromatic amino acid decarboxylase).
   * **Cofactors:** Requires pyridoxal phosphate (PLP / Vitamin B6).
3. **Side-Chain Hydroxylation**
   * **Reaction:** Dopamine is hydroxylated to form [[Norepinephrine]].
   * **Enzyme:** Dopamine beta-hydroxylase.
   * **Cofactors:** Requires [[Vitamin C]] (ascorbate), molecular oxygen, and copper.
4. **N-Methylation**
   * **Reaction:** Norepinephrine is methylated to form Epinephrine.
   * **Enzyme:** Phenylethanolamine N-methyltransferase (PNMT).
   * **Cofactors:** Requires [[S-adenosylmethionine]] (SAM) as the active methyl group donor.

> [!warning] Diagram Alert
> Flowchart illustrating the four sequential biochemical steps for the synthesis of Epinephrine from Tyrosine, displaying the intermediate molecules, enzymes, and necessary cofactors at each step

### Mechanism of Action and Metabolic Role
Outside of the central nervous system, epinephrine functions as a crucial hormone regulating carbohydrate and lipid metabolism, orchestrating the body's "fight-or-flight" response. It is released into the bloodstream in response to stress, exercise, cold, and hypoglycemia.

* **Receptor Interaction:** Epinephrine exerts its effects by binding to specific plasma membrane [[adrenergic receptors]] (G-protein-coupled receptors) on target tissues.
* **Second Messenger System:** Receptor activation stimulates adenylate cyclase, leading to an increase in intracellular [[cyclic AMP]] (cAMP). This initiates a phosphorylation cascade via cAMP-dependent protein kinase A.

**Metabolic Effects:**
* **Carbohydrate Metabolism:** Promotes [[glycogenolysis]] in the liver and skeletal muscle by activating [[glycogen phosphorylase]], which raises blood glucose and lactate levels. It also stimulates [[gluconeogenesis]].
* **Lipid Metabolism:** Promotes [[lipolysis]] in adipose tissue by activating [[hormone-sensitive lipase]] via phosphorylation. This rapidly releases free fatty acids and glycerol into the blood to be used as fuel.
* **Physiological Effects:** Increases cardiac output, raises blood pressure, and prepares the organism for acute physical exertion.

### Degradation and Excretion
The inactivation and catabolism of epinephrine and other catecholamines are carried out by two main enzymes:
1. **Monoamine oxidase (MAO):** Catalyzes oxidative deamination.
2. **Catechol-O-methyltransferase (COMT):** Catalyzes O-methylation, converting epinephrine to metanephrine.

* **End Product:** The terminal breakdown product of epinephrine metabolism is Vanillylmandelic acid (VMA), also known as 3-methoxy-4-hydroxymandelic acid.
* **Excretion:** VMA is excreted in the urine, serving as the major diagnostic marker for assessing overall catecholamine production.

### Clinical Significance
#### Pheochromocytoma
* **Definition:** A rare, catecholamine-secreting tumor arising from the chromaffin cells of the adrenal medulla.
* **Clinical Presentation:** Manifests with episodic or sustained hypertension, severe headaches, profuse sweating, and palpitations.
* **Laboratory Diagnosis:** Confirmed by testing for elevated levels of fractionated metanephrines (which offer the highest sensitivity), free catecholamines, and 24-hour urinary Vanillylmandelic acid (VMA). 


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
