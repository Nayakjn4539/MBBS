---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 756
---

# Pro-Opiomelanocortin Neurons

### Pro-Opiomelanocortin (POMC) Neurons in Appetite Regulation

POMC neurons are a highly specialized group of nerve cells that play a critical role in the central regulation of food intake and [[energy balance]]. 

#### Anatomical Location
*   Situated primarily within the arcuate nuclei of the Adrenal Gland. 
*   They function as a major central convergence point for peripheral satiety signals and adiposity signals tracking the body's energy stores.

#### Secretory Products
When activated, POMC neurons synthesize and release two primary anorexigenic neuropeptides:
1.  **alpha-melanocyte-stimulating hormone (α-MSH)**
2.  **cocaine- and amphetamine-regulated transcript (CART)**

#### Mechanism of Action and Neural Pathways
The primary function of POMC neurons is to **decrease food intake** and **increase [[Nonexercise Activity Thermogenesis|energy expenditure]]**.
*   **Receptor Activation:** α-MSH released by POMC neurons binds to and activates [[melanocortin receptors]]—specifically MCR-3 and MCR-4—located on second-order neurons in the paraventricular nuclei (PVN) of the hypothalamus.
*   **Downstream Signaling:** Activation of MCR-4 triggers excitatory neuronal pathways that project from the PVN to the nucleus tractus solitarius (NTS) in the brainstem.
*   **Physiological Outcome:** This brainstem projection powerfully stimulates sympathetic nervous system activity, which drives an increase in metabolic rate and energy expenditure while actively suppressing appetite.

> [!warning] Diagram Alert
> flowchart showing hormonal inputs to the arcuate nucleus and output from POMC neurons to the paraventricular nucleus influencing energy balance

#### Hormonal Regulation of POMC Neurons
The firing rate of POMC neurons is tightly regulated by several circulating metabolic hormones:

*   **Stimulators (Anorexigenic Signals):**
    *   **[[Leptin]]:** Secreted by adipose tissue, it heavily stimulates POMC-CART neurons while simultaneously inhibiting opposing hunger circuits. 
    *   **[[Insulin]]:** Secreted by the [[pancreas]], it acts similarly to leptin in the [[arcuate nucleus]] to signal energy abundance.
    *   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** A short-term satiety peptide released from the [[Parts of GI System|duodenum]] during meals that excites POMC neurons to promote meal cessation.
*   **Inhibitors (Orexigenic Signals):**
    *   **[[Ghrelin]]:** A hormone released by the empty stomach that indirectly diminishes POMC neuron activity while activating competing hunger pathways.

#### Antagonism by AGRP
POMC neurons share the arcuate nucleus with an opposing group of cells: the NPY-AGRP neurons. 
*   NPY-AGRP neurons release agouti-related protein (AGRP), which acts as a direct, competitive antagonist at the MCR-4 receptor.
*   By blocking α-MSH from binding to MCR-4, AGRP effectively reverses the satiety signal, thereby increasing food intake.

### Comparison of Key Hypothalamic Appetite Centers

| Feature | POMC neurons | NPY-AGRP neurons |
| :--- | :--- | :--- |
| **Primary Effect** | Decreases food intake, increases energy expenditure | Increases food intake, decreases energy expenditure |
| **Neurotransmitters** | α-MSH, CART | Neuropeptide Y (NPY), AGRP |
| **Target Receptors** | Stimulates MCR-3 and MCR-4 | Antagonizes MCR-4 (via AGRP) |
| **Activated by** | Leptin, Insulin, CCK | Ghrelin |
| **Inhibited by** | Decreased firing during fasting | Leptin, Insulin, CCK |

#### Clinical and Pathophysiological Significance
*   **Monogenic Obesity:** Defective signaling in the hypothalamic-brainstem melanocortin system causes extreme, early-onset obesity. Mutations in the POMC gene or MCR-4 gene are the most common known single-gene causes of severe human obesity, accounting for up to 5% to 6% of cases in children.
*   **Disease-Induced Anorexia:** Excessive activation of the melanocortin system reduces appetite drastically. This overactivation is implicated in the severe loss of appetite (anorexia) seen in patients with severe infections, cancer tumors, and [[uremia]].

> **Mnemonic for POMC function:**
> **POMC** puts **P**ounds **O**ff **M**y **C**ore! 
> *(Reminds you that POMC reduces food intake, burns energy, and prevents obesity)*
> 
> **Mnemonic for POMC Stimulators:**
> **L-I-C**k the plate clean: **L**eptin, **I**nsulin, and **C**CK tell POMC you are full!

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
