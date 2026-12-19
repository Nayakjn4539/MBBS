---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 525
---

# Melatonin

### Overview of Melatonin
Melatonin (chemically known as N-acetyl-5-methoxytryptamine) is a crucial hormone and [[Neurotransmitter Exocytosis|neurotransmitter]] derived from the essential aromatic amino acid [[Tryptophan]]. It is primarily synthesized and secreted by the [[Pineal gland]] in the brain, with smaller amounts produced in the [[retina]] and peripheral nerves. 

### Biosynthesis of Melatonin
The synthesis of Melatonin represents a specialized pathway of Tryptophan metabolism involving sequential hydroxylation, decarboxylation, acetylation, and methylation. 

> [!warning] Diagram Alert
> flowchart depicting the biosynthetic pathway of melatonin from tryptophan including intermediate compounds enzymes and cofactors

#### Step-by-Step Biosynthesis
1. **Hydroxylation:** Tryptophan is hydroxylated at the 5th position to form 5-Hydroxytryptophan. This reaction is catalyzed by Tryptophan hydroxylase, which requires Tetrahydrobiopterin and molecular oxygen.
2. **Decarboxylation:** 5-Hydroxytryptophan undergoes decarboxylation to form [[Serotonin]] (5-hydroxytryptamine or 5-HT). The enzyme Aromatic amino acid decarboxylase catalyzes this step, utilizing Pyridoxal phosphate (PLP) as a coenzyme.
3. **N-Acetylation:** Serotonin is acetylated to form N-acetylserotonin. The acetyl group is donated by Acetyl-CoA. The enzyme Serotonin N-acetylase catalyzes this step, which is the **rate-limiting step** of the entire pathway. 
4. **O-Methylation:** Finally, the hydroxyl group of N-acetylserotonin is methylated to yield Melatonin. The methyl group is donated by the active methyl donor, S-adenosyl methionine (SAM). This reaction is catalyzed by Hydroxyindole-O-methyltransferase (HIOMT) or O-methyltransferase, an enzyme highly localized to the Pineal gland.

#### Summary Table: Melatonin Biosynthesis
| Precursor / Substrate | Enzyme | Cofactor / Donor | Product |
| :--- | :--- | :--- | :--- |
| Tryptophan | Tryptophan hydroxylase | Tetrahydrobiopterin, O2 | 5-Hydroxytryptophan |
| 5-Hydroxytryptophan | Aromatic amino acid decarboxylase | Pyridoxal phosphate (PLP) | Serotonin |
| Serotonin | Serotonin N-acetylase | Acetyl-CoA | N-acetylserotonin |
| N-acetylserotonin | Hydroxyindole-O-methyltransferase | S-adenosyl methionine (SAM) | Melatonin |

> **Mnemonic for the Melatonin Pathway:**
> **T**o **S**leep **N**ow **M**eaningfully
> **T**ryptophan → **S**erotonin → **N**-acetylserotonin → **M**elatonin

### Regulation of Synthesis
The synthesis and secretion of Melatonin are strictly regulated by the **light-dark cycle** (environmental illumination). 
*   **Darkness** strongly stimulates the activity of the rate-limiting enzyme, Serotonin N-acetylase, increasing Melatonin synthesis at night.
*   **Light** inhibits the pathway, keeping daytime Melatonin levels extremely low. 

### Functions of Melatonin
Melatonin plays diverse physiological and neuroendocrine roles in the human body:
*   **Biological Clock and Sleep:** It acts as a primary regulator of the [[Circadian rhythm]] and diurnal variations (24-hour cyclic processes). It functions as a potent sleep-inducing molecule governing the sleep-wake cycle.
*   **Pituitary Inhibition:** It exerts a blocking effect on the secretion of Melanocyte stimulating hormone (MSH) and [[Adrenocorticotropic hormone]] (ACTH) from the Anterior pituitary gland.
*   **Reproductive System:** It plays a significant inhibitory role in ovarian functions and mediates the physiological effects of light on seasonal reproductive cycles.
*   **Neurotransmitter Role:** It acts locally as a neurotransmitter within specific pathways of the [[Central nervous system]].

> **Mnemonic for Melatonin Functions:**
> **C-O-M-A**
> **C**ircadian rhythm regulation
> **O**varian function inhibition
> **M**SH and ACTH blockade
> **A**ssists in sleep induction

### Degradation and Excretion
Circulating Melatonin is rapidly taken up from the blood by peripheral tissues, particularly the liver, where it undergoes rapid catabolism.
1. **Hydroxylation:** It is first metabolized by hepatic enzymes into hydroxylated derivatives.
2. **Conjugation:** These derivatives are immediately conjugated with Sulfate or [[Glucuronic acid]] to increase their water solubility.
3. **Excretion:** The conjugated, inactive metabolites are subsequently filtered by the kidneys and excreted into the urine.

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
