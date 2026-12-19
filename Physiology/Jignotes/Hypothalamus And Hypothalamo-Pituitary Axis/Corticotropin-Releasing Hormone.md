---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 837
---

# Corticotropin-Releasing Hormone

### Source, Structure, and Synthesis
*   **Structure:** Corticotropin-releasing hormone (CRH), also known as corticotropin-releasing factor (CRF), is a polypeptide hormone composed of 41 [[amino acids]].
*   **Synthesis:** It is predominantly synthesized by neurons located in the paraventricular nucleus of the Adrenal Gland. 

### Transport and Secretion
*   **Pathway:** After synthesis, CRH is transported to the nerve endings and secreted into the primary capillary plexus of the median eminence. 
*   **Delivery to Target:** From the median eminence, it is carried directly to the anterior pituitary gland via the hypothalamo-hypophyseal portal vessels. This portal system allows high concentrations of CRH to reach the pituitary without entering systemic circulation.

### Mechanism of Action
*   **Receptors:** CRH binds to specific G-protein-coupled receptors on the cell membrane of [[corticotropes]] in the anterior pituitary. There are two known human receptors: **hCRH-RI** and **hCRH-RII**. 
*   **Second Messenger System:** The binding of CRH activates the adenylyl cyclase-cAMP pathway, leading to an increase in intracellular [[cyclic AMP]] (cAMP). 
*   **Deactivation:** In the peripheral circulation, CRH is bound and inactivated by a specific CRH-binding protein.

### Physiological Functions
*   **ACTH Secretion:** The primary role of CRH is to stimulate the corticotropes of the anterior pituitary to synthesize and secrete [[adrenocorticotropic hormone]] (ACTH). 
*   ACTH, in turn, enters the systemic circulation and acts on the [[adrenal cortex]] (specifically the [[zona fasciculata]] and [[zona reticularis]]) to stimulate the release of [[cortisol]] and other [[glucocorticoids]].
*   CRH also functions as a [[Neurotransmitter Exocytosis|neurotransmitter]] in other parts of the brain, retina, and autonomic nervous system. 

### Regulation of CRH Secretion
The regulation of CRH is highly sensitive to the body's environment and internal clock, operating via a classic negative feedback loop combined with neural overrides.

**1. Stimulatory Factors:**
*   **Stress:** Stress (both physical and psychological) is the most potent stimulator of CRH release. Neural inputs from the [[amygdala]] (mediating fear, anxiety, and emotion) and nociceptive pathways (mediating pain and trauma) strongly increase CRH secretion.
*   **Diurnal Rhythm:** The [[suprachiasmatic nucleus]] provides input to the paraventricular nuclei to establish a [[circadian rhythm]] for CRH release, which typically peaks in the early morning hours. 

**2. Inhibitory Factors:**
*   **Negative Feedback:** Elevated levels of circulating cortisol exert a direct inhibitory effect on the hypothalamus to decrease CRH synthesis and release. Cortisol simultaneously acts on the anterior pituitary to decrease its sensitivity to CRH.

> [!warning] Diagram Alert
> A flowchart demonstrating the Hypothalamic-Pituitary-Adrenal (HPA) axis: Hypothalamus releasing CRH -> Anterior Pituitary releasing ACTH -> Adrenal Cortex releasing Cortisol. Include negative feedback arrows from Cortisol returning to both the Hypothalamus and the Anterior Pituitary.

### Mnemonic for CRH Action and Feedback
> **C**ortisol **R**epresses **H**im
> *This simple phrase reminds you that **C**ortisol exerts negative feedback to **R**epress the **H**ypothalamic secretion of **CRH**.*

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
