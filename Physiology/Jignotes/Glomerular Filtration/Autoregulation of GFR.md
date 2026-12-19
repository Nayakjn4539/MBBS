---
status: pending
tags: []
subject: Physiology
topic: Glomerular Filtration
up: 319
---
# Autoregulation of GFR

### Overview and Significance of GFR Autoregulation

Autoregulation of the glomerular filtration rate (GFR) is a vital intrinsic capability of the kidneys that maintains a relatively constant GFR and renal blood flow (RBF) despite significant fluctuations in systemic [[blood pressure]]. 
*   **Operating Range:** Autoregulation effectively stabilizes GFR across a mean arterial pressure (MAP) range of approximately 80 to 180 mm Hg. 
*   **Physiological Importance:** This mechanism prevents extreme changes in renal excretion, ensuring that sudden spikes in blood pressure do not cause massive, potentially fatal losses of fluid and solutes, and that drops in pressure do not completely halt the filtration of metabolic wastes.

> [!warning] Diagram Alert
> Line graph showing the autoregulation curve, demonstrating relatively constant GFR and RBF across mean arterial pressures of 80 to 180 mm Hg

Two primary intrinsic mechanisms are responsible for the autoregulation of GFR: the myogenic mechanism and the [[tubuloglomerular feedback]] mechanism. 

---

### 1. The Myogenic Mechanism

The myogenic mechanism relies on the intrinsic property of vascular smooth muscle to contract when it is stretched. This process directly protects the delicate glomerular capillaries from hypertensive damage.

*   **When Blood Pressure Increases:**
    1. A rise in systemic blood pressure stretches the walls of the afferent arteriole.
    2. This mechanical stretch opens stretch-activated [[Methods of Transport Across cell Membrane|calcium channels]] in the smooth muscle cell membrane.
    3. The resulting influx of calcium triggers smooth muscle contraction, leading to vasoconstriction of the afferent arteriole.
    4. By increasing vascular resistance, the afferent arteriole reduces blood flow into the glomerulus, maintaining a stable glomerular hydrostatic pressure and preventing an abnormal increase in GFR.
*   **When Blood Pressure Decreases:**
    *   Reduced stretch on the afferent arteriole relaxes the smooth muscle, leading to vasodilation, which subsequently increases blood flow and restores GFR.

---

### 2. The Tubuloglomerular Feedback (TGF) Mechanism

The tubuloglomerular feedback mechanism is a complex, nephron-specific feedback loop that tightly couples the concentration of tubular fluid to the filtration rate. This process is orchestrated by the [[juxtaglomerular apparatus]] (JGA).

#### Components of the Juxtaglomerular Apparatus (JGA)
The JGA is strategically located where the thick ascending limb of the [[loop of Henle]] passes between the afferent and efferent arterioles of its own nephron. It consists of three specialized cell types:
1.  **Macula densa:** Specialized epithelial cells in the thick ascending limb that act as [[chemoreceptors]] to sense the sodium chloride (NaCl) concentration in the tubular fluid.
2.  **Juxtaglomerular cells (Granular cells):** Specialized smooth muscle cells in the wall of the afferent arteriole that synthesize and secrete the hormone renin.
3.  **Extraglomerular mesangial cells (Lacis cells):** Cells located between the arterioles and the macula densa that facilitate signal transmission.

#### Mechanism of Action During Increased GFR
1.  An increase in GFR leads to a rapid flow of tubular fluid, reducing the time available for ion reabsorption in the proximal segments.
2.  Consequently, the delivery of NaCl to the macula densa increases.
3.  The macula densa cells actively take up the excess NaCl via the **NKCC2** (1Naâº-1Kâº-2Clâ») symporter located on their apical membrane.
4.  This high rate of transport increases intracellular ATP hydrolysis, leading to an increased release of both [[adenosine triphosphate]] (ATP) and [[adenosine]] into the surrounding interstitium.
5.  ATP binds to P2X receptors, and adenosine binds to A1 receptors on the plasma membrane of the smooth muscle cells surrounding the afferent arteriole. 
    *   *Note on Adenosine:* Although adenosine acts as a vasodilator in most other vascular beds, it uniquely functions as a potent vasoconstrictor of the afferent arteriole in the kidney.
6.  Receptor activation triggers an increase in intracellular calcium within the smooth muscle, causing pronounced vasoconstriction of the afferent arteriole.
7.  This vasoconstriction decreases renal blood flow and glomerular hydrostatic pressure, successfully returning GFR to normal baseline levels. 
8.  Simultaneously, the released ATP and adenosine inhibit renin release from the granular cells.

> [!warning] Diagram Alert
> Flowchart of the tubuloglomerular feedback mechanism starting from increased GFR to macula densa NaCl sensing, adenosine release, and afferent arteriole vasoconstriction

#### Mechanism of Action During Decreased GFR
1.  A drop in GFR slows the flow of tubular fluid, allowing for excessive reabsorption of NaCl.
2.  The delivery of NaCl to the macula densa falls.
3.  The macula densa reduces its release of vasoconstrictive ATP and adenosine, causing the afferent arteriole to dilate and increase blood flow.
4.  The reduced NaCl entry into the macula densa also stimulates the juxtaglomerular cells to release renin. 
5.  Renin initiates a cascade forming angiotensin II, which enhances NaCl and water retention, ultimately helping to restore blood volume and GFR.

> **Mnemonic for Macula Densa Action (High GFR):**
> **"MAD Vasoconstriction"**
> **M**acula Densa senses high NaCl â†’ **A**denosine release â†’ **D**ecreases GFR (via Vasoconstriction of afferent arteriole).

---

### Summary of Autoregulation Responses

| Initiating Event | Myogenic Mechanism Response | Tubuloglomerular Feedback (TGF) Response | Net Effect on GFR |
| :--- | :--- | :--- | :--- |
| **Increased Arterial BP** | Stretch triggers afferent arteriole vasoconstriction. | High NaCl at macula densa releases adenosine/ATP â†’ afferent arteriole vasoconstriction. | Normalizes (Decreases back to baseline) |
| **Decreased Arterial BP** | Reduced stretch leads to afferent arteriole vasodilation. | Low NaCl at macula densa reduces adenosine â†’ afferent vasodilation + renin release. | Normalizes (Increases back to baseline) |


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
