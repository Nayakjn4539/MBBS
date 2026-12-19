---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 757
---

# Agouti-Related Protein Neurons

### Agouti-Related Protein (AGRP) Neurons

**Agouti-related protein (AGRP)** neurons are specialized nerve cells that play a central role in the regulation of food intake and [[Nonexercise Activity Thermogenesis|energy expenditure]]. They are part of the complex neural circuitry that drives the sensation of hunger and promotes energy conservation.

#### Location and Co-expression
*   **Location:** Found primarily in the arcuate nuclei of the Adrenal Gland. The [[arcuate nucleus]] serves as a major site of convergence for peripheral and nervous signals that regulate energy stores.
*   **Co-expression:** These neurons co-express and release two highly potent [[orexigenic substances]] (appetite-stimulating signals): 
    1.  Agouti-related protein (AGRP)
    2.  Neuropeptide Y (NPY)

#### Primary Functions
When activated, AGRP/NPY neurons exert two major physiological effects:
1.  **Increase food intake** (stimulate appetite/hunger).
2.  **Decrease energy expenditure** (promote energy conservation and fat storage).

#### Mechanism of Action
The exact mechanism by which AGRP stimulates appetite relies on its action as a receptor antagonist:
*   **Target Receptors:** AGRP projects to and acts on [[melanocortin receptors]] (specifically MCR-3 and MCR-4) located in the paraventricular nuclei (PVN) of the hypothalamus.
*   **Antagonistic Action:** Normally, alpha-melanocyte-stimulating hormone (α-MSH) released by adjacent POMC neurons binds to MCR-4 to *decrease* appetite and *increase* energy expenditure. AGRP acts as a natural antagonist to MCR-4, blocking the binding of α-MSH. 
*   **Net Effect:** By inhibiting the normal satiety signals mediated by the melanocortin pathway, AGRP effectively promotes feeding behavior and reduces sympathetic nervous system output.

> [!warning] Diagram Alert
> schematic of the arcuate nucleus showing AGRP/NPY neurons and POMC/CART neurons, their respective hormonal inputs like ghrelin, insulin, and leptin, and their projections to the paraventricular nuclei acting on MCR-4 receptors

#### Hormonal Regulation of AGRP Neurons
AGRP/NPY neurons undergo considerable cross-talk with adjacent POMC/CART neurons and are directly regulated by circulating peripheral hormones reflecting the body's energy state.

| Peripheral Hormone | Source | Effect on AGRP/NPY Neurons | Net Result on Appetite |
| :--- | :--- | :--- | :--- |
| **[[Ghrelin]]** | Stomach | **Stimulates** | Increases hunger (Orexigenic) |
| **[[Leptin]]** | Adipose tissue | **Inhibits** | Decreases hunger (Anorexigenic) |
| **[[Insulin]]** | [[Pancreas]] (Beta cells) | **Inhibits** | Decreases hunger (Anorexigenic) |
| **[[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK)** | [[Parts of GI System\|Small intestine]] | **Inhibits** | Decreases hunger (Anorexigenic) |

*Note: The hormones that inhibit AGRP/NPY neurons simultaneously stimulate the appetite-suppressing POMC/CART neurons.*

#### Mnemonic for Hypothalamic Appetite Regulation
To easily remember the function of AGRP/NPY vs. POMC/CART:
*   **AGRP** = **A**lways **G**etting **R**eady for **P**izza (Stimulates Appetite / Orexigenic).
*   **POMC** = **P**uts **O**ff **M**y **C**hewing (Inhibits Appetite / Anorexigenic).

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
