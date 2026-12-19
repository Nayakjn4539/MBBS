---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 755
---

# Arcuate Nucleus in the Regulation of Food Intake

The arcuate nucleus of the Hypothalamus serves as the primary master control center for energy balance and appetite. It acts as the site of convergence for numerous peripheral hormones and central nervous system signals that regulate energy stores, feeding behavior, and total body metabolism.

### Primary Neuronal Populations
The arcuate nucleus contains two distinct, functionally opposing populations of neurons that regulate appetite and energy expenditure. 

| Neuron Type | Secreted Neuropeptides | Primary Action | Effect on Food Intake | Effect on Energy Expenditure |
| :--- | :--- | :--- | :--- | :--- |
| **Anorexigenic Neurons** | [[Pro-opiomelanocortin]] (POMC) <br> Cocaine- and amphetamine-regulated transcript (CART) | Promotes satiety and metabolic activity | Decreases | Increases |
| **Orexigenic Neurons** | Neuropeptide Y (NPY) <br> Agouti-related protein (AGRP) | Promotes hunger and energy conservation | Increases | Decreases |

*Note: There is considerable cross-talk between these two systems. Activation of the orexigenic pathway often simultaneously inhibits the anorexigenic pathway to maximize the feeding response.*

---

### The Melanocortin Pathway 
This pathway is highly tested in board exams and is the primary mechanism by which the arcuate nucleus alters systemic energy balance.

* **Activation:** POMC neurons release α-melanocyte-stimulating hormone (α-MSH).
* **Target:** α-MSH stimulates [[melanocortin receptors]] (specifically **MCR-3** and **MCR-4**) located in the paraventricular nuclei (PVN) of the hypothalamus.
* **Downstream Effect:** Activation of the PVN triggers neural pathways that project to the nucleus tractus solitarius in the brainstem. This leads to increased sympathetic nervous system activity and elevated energy expenditure.
* **Antagonism:** Agouti-related protein (AGRP) released by the opposing neurons acts as a direct, competitive antagonist of **MCR-4**. By blocking α-MSH, AGRP increases feeding and decreases energy expenditure. 

---

### Peripheral Hormonal Regulation
The neurons in the arcuate nucleus lack a restrictive blood-brain barrier, allowing them to constantly sample the blood for peripheral hormones related to [[Adipocyte Differentiation|energy homeostasis]].

#### 1. Hormones Promoting Satiety (Anorexigenic Signals)
These hormones **stimulate** the POMC/CART neurons and **inhibit** the AGRP/NPY neurons:
* **[[Leptin]]:** Secreted by adipose tissue (reflects long-term energy storage).
* **[[Insulin]]:** Secreted by pancreatic [[beta cells]] in response to blood glucose.
* **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Secreted by I cells of the small intestine in response to dietary fats and proteins.
* **[[Peptide YY]] (PYY):** Secreted by the ileum and colon to signal luminal nutrient filling.

#### 2. Hormones Promoting Hunger (Orexigenic Signals)
These hormones **stimulate** the AGRP/NPY neurons (and consequently inhibit the POMC/CART pathway):
* **[[Ghrelin]]:** Secreted by the [[parietal cells]] of the empty stomach. Levels peak just before a meal and drop rapidly upon feeding.

> [!warning] Diagram Alert
> Flowchart showing the convergence of Insulin, Leptin, CCK, and Ghrelin on the POMC/CART and AGRP/NPY neurons of the arcuate nucleus, projecting down to the paraventricular nucleus and MCR-4 receptors

---

### High-Yield Mnemonics

**To remember the Anorexigenic Neurons:**
> **POMC / CART** 
> **P**uts **O**ff **M**eal **C**onsumption
> **C**uts **A**ppetite **R**ight **T**here

**To remember the Orexigenic Neurons:**
> **AGRP / NPY**
> **A**lways **G**rabbing **R**eady **P**lates
> **N**eeds **P**ie **Y**ummy!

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
