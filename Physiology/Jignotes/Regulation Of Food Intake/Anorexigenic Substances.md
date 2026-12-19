---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 759
---

# Anorexigenic Substances

**Anorexigenic substances** are hormonal and neural chemical messengers that act to inhibit feeding behavior, suppress appetite, and often increase energy expenditure. These signals provide critical feedback to the brain regarding the body's nutritional and energy status, primarily targeting the feeding and satiety centers in the Adrenal Gland.

### Central Anorexigenic Factors
These substances are produced and act within the central nervous system, particularly the [[arcuate nucleus]] and paraventricular nuclei of the hypothalamus.

*   **Pro-opiomelanocortin (POMC) derivatives**: POMC neurons in the arcuate nucleus produce **α-melanocyte-stimulating hormone (α-MSH)**, which acts centrally to decrease food intake and increase energy expenditure.
*   **Cocaine- and amphetamine-regulated transcript (CART)**: Co-produced and co-released with α-MSH by POMC neurons, CART strongly inhibits food intake.
*   **Corticotropin-releasing hormone (CRH)**: Acts centrally in the hypothalamus as an inhibitor of food intake.
*   **[[Serotonin]]**: A central neurotransmitter that produces satiety specifically following the ingestion of [[glucose]].
*   **Neurotensin**: A central neuropeptide that functions as an anorexigenic factor within the hypothalamus.

### Peripheral Anorexigenic Factors
Peripheral signals are secreted by the gastrointestinal tract, adipose tissue, and pancreas in response to feeding, adiposity, and nutrient absorption. They cross the Blood-Brain Barrier or activate sensory nerves to signal the brain.

*   **[[Leptin]]**: A primary long-term satiety hormone secreted by adipose tissue. It reduces food consumption and increases energy expenditure by inhibiting the orexigenic Neuropeptide Y (NPY) and Agouti-related peptide (AGRP) neurons, while simultaneously stimulating the anorexigenic POMC and CART neurons in the hypothalamus. 
*   **[[Insulin]]**: Secreted by the beta cells of the [[endocrine pancreas]] in response to elevated blood glucose. Similar to leptin, it crosses into the brain, inhibits AGRP/NPY neurons, and stimulates POMC/CART neurons to reduce food intake.
*   **Cholecystokinin (CCK)**: A short-term satiety hormone released by the [[Parts of GI System|duodenum]] and jejunum in response to luminal fat and proteins. CCK binds to receptors on local sensory nerves, transmitting satiety signals to the brain via the vagus nerve to suppress meal size and terminate feeding.
*   **Peptide YY (PYY)**: Synthesized and released by enteroendocrine cells in the ileum and colon in response to luminal lipids. Exogenous administration of PYY has been shown to strongly inhibit food intake.
*   **Glucagon-like peptide 1 (GLP-1)**: Released by intestinal L cells in response to dietary carbohydrates and lipids. GLP-1 acts as a potent satiety hormone that reduces appetite, decreases food intake, and delays [[gastric emptying]].

### Mechanism of Central Integration
The balance of energy intake is heavily regulated by the **melanocortin system** in the hypothalamus.
1.  **Stimulation**: Peripheral anorexigenic hormones like leptin and insulin stimulate the POMC neurons located in the arcuate nucleus.
2.  **Receptor Activation**: The stimulated neurons release α-MSH, which binds to and activates **melanocortin-4 receptors (MC4R)** and **melanocortin-3 receptors (MCR-3)** located in the paraventricular nuclei.
3.  **Physiological Output**: Activation of these melanocortin pathways projects to the nucleus tractus solitarius to increase [[Autonomic Nervous System|sympathetic nervous system]] activity, resulting in decreased food intake and increased energy expenditure.

> [!warning] Diagram Alert
> Flowchart showing the integration of peripheral signals (Leptin, Insulin, CCK) acting on the Arcuate Nucleus to stimulate POMC/CART neurons, leading to the activation of MC4R and resulting in decreased food intake.

### Mnemonic
To remember the major **Anorexigenic Substances**:
**"LIP CC"** (Think of zipping your *LIP* to stop eating!)
*   **L**eptin
*   **I**nsulin
*   **P**YY / **P**OMC
*   **C**CK
*   **C**ART

### Summary of Key Anorexigenic Substances

| Substance | Source | Primary Target / Mechanism |
| :--- | :--- | :--- |
| **Leptin** | Adipose tissue | Stimulates POMC/CART; Inhibits NPY/AGRP |
| **Insulin** | [[Pancreas]] | Stimulates POMC/CART; Inhibits NPY/AGRP |
| **Cholecystokinin (CCK)** | Small intestine | Activates vagal afferents; short-term meal termination |
| **Peptide YY (PYY)** | Ileum and colon | Central inhibition of food intake |
| **Glucagon-like peptide 1 (GLP-1)** | Intestinal L cells | Central satiety; delays gastric emptying |
| **α-MSH** | Hypothalamus | Activates MC4R; decreases food intake |
| **CART** | Hypothalamus | Central appetite suppression |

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
