---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 760
---

# Melanocortin Receptors

### Overview of Melanocortin Receptors

Melanocortin Receptors (MCRs) are a family of at least five G-protein coupled receptor subtypes that mediate the effects of melanocortins. In the context of the Hypothalamus and the regulation of Food Intake and [[Energy Balance]], the most critical subtypes are **MCR-3** and **MCR-4**.

These receptors function as a central convergence point in the Hypothalamic-Brainstem Melanocortin System, integrating peripheral signals regarding the body's energy stores and translating them into feeding behaviors and metabolic adjustments.

### Key Ligands in the Melanocortin System

The activation or inhibition of MCR-3 and MCR-4 is dictated by two distinct populations of neurons located in the [[Arcuate Nucleus]] of the Hypothalamus:

| Ligand Type | Secreted By | Specific Ligand | Effect on MCR-3 & MCR-4 | Effect on Appetite |
| :--- | :--- | :--- | :--- | :--- |
| **Agonist** | POMC Neurons (Pro-opiomelanocortin neurons) | alpha-Melanocyte-Stimulating Hormone (α-MSH) | **Activation** | **Anorexigenic** (Decreases food intake, increases energy expenditure) |
| **Antagonist** | AGRP/NPY Neurons | Agouti-Related Protein (AGRP) | **Inhibition** | **Orexigenic** (Increases food intake, decreases energy expenditure) |

*Note: POMC Neurons often co-release Cocaine- and Amphetamine-Regulated Transcript (CART), while AGRP is co-released with Neuropeptide Y (NPY).*

### Mechanism of Action & Neural Pathways

1. **Receptor Localization:** MCR-3 and MCR-4 are highly expressed on the neurons of the Paraventricular Nuclei (PVN) within the Hypothalamus.
2. **Activation Pathway:** 
   * When POMC Neurons are stimulated, they release α-MSH. 
   * α-MSH binds to and activates MCR-3 and MCR-4 on the Paraventricular Nuclei.
   * This activation triggers descending neuronal pathways that project from the PVN to the Nucleus Tractus Solitarius (NTS) in the brainstem.
3. **Physiological Output:**
   * **Decreased Food Intake:** Satiety signals are amplified.
   * **Increased [[Work of Breathing#Energy Expenditure|Energy Expenditure]]:** The projection to the NTS stimulates Sympathetic Nervous System activity, increasing the basal metabolic rate and energy burn.

> [!warning] Diagram Alert
> Schematic of the hypothalamic arcuate nucleus showing POMC/CART neurons releasing α-MSH to activate MCR-4/MCR-3 on the paraventricular nucleus, and AGRP/NPY neurons releasing AGRP to block these same receptors. Arrows should show subsequent projections to the nucleus tractus solitarius leading to increased sympathetic activity.

### Upstream Regulation of the Melanocortin System

The neurons controlling the Melanocortin Receptors are tightly regulated by circulating peripheral hormones reflecting the body's metabolic state:

*   **Stimulators of POMC Neurons (Promote Satiety):**
    *   **[[Leptin]]:** Secreted by Adipose Tissue, signals sufficient fat stores.
    *   **[[Insulin]]:** Secreted by the [[Pancreas]], signals high blood glucose.
    *   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Secreted by the gut in response to a meal.
*   **Stimulators of AGRP/NPY Neurons (Promote Hunger):**
    *   **[[Ghrelin]]:** Secreted by the Stomach during fasting; activates AGRP release, effectively antagonizing MCR-4.

### Pathophysiology & Clinical Significance

#### 1. Genetic Obesity (Monogenic Obesity)
Defective signaling within the melanocortin pathway is strongly associated with extreme [[Obesity]]. 
*   **MCR-4 Mutations:** Mutations in the MCR-4 gene or the POMC gene represent the most common known Monogenic Causes of Human Obesity.
*   **Clinical Presentation:** Severe, early-onset childhood obesity. These mutations may account for up to 5% to 6% of early-onset severe obesity cases.

#### 2. Disease-Induced Anorexia (Cachexia)
*   **Excessive Activation:** Over-activation of the melanocortin system severely reduces appetite. 
*   **Clinical Presentation:** This hyper-activation is implicated in the severe Anorexia and weight loss associated with chronic inflammatory states, severe infections, cancer tumors, or [[Uremia]].

### Mnemonic
To remember the core function of the MCR-4 receptor in weight management:
**MCR-4** = **M**akes **C**alories **R**educe (**4** real) 
*(Activation of MCR-4 reduces food intake and increases sympathetic energy expenditure, burning calories).*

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
