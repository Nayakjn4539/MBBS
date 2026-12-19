---
status: pending
tags: []
subject: Physiology
topic: Renal Blood Flow
up: 328
---
# Feedback Mechanisms of blood flow control
The regulation of renal blood flow (RBF) and glomerular filtration rate (GFR) is heavily dependent on intrinsic autoregulatory mechanisms. These feedback systems ensure that the kidneys maintain a relatively constant blood flow and filtration rate despite wide fluctuations in systemic arterial blood pressure. The two primary feedback mechanisms are [[tubuloglomerular feedback]] and the myogenic mechanism.
#### 1. Tubuloglomerular Feedback (TGF)
Tubuloglomerular feedback is a specialized, localized negative feedback loop mediated by the [[juxtaglomerular apparatus]] (JGA). This system continuously monitors the flow and composition of the tubular fluid to adjust vascular resistance in the afferent arteriole.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of the tubuloglomerular feedback mechanism, showing the pathway from increased GFR to afferent arteriolar vasoconstriction

**Mechanism in Response to Increased RBF/GFR:**
*   **Initial Stimulus:** An increase in systemic blood pressure raises both renal blood flow and [[Measurement of GFR|GFR]].
*   **Sensor Activation:** The increased GFR leads to an elevated concentration of sodium chloride (NaCl) and increased fluid flow reaching the macula densa, a specialized epithelial structure in the early distal tubule.
*   **Cellular Uptake:** The macula densa cells take up the excess NaCl across their apical membranes via the **NKCC2 symporter** (1Na+-1K+-2Cl- cotransporter).
*   **Chemical Mediators Released:** The enhanced ion transport requires energy, resulting in increased intracellular [[Adenosine Triphosphate|ATP]] and the subsequent extracellular release of ATP and its metabolite, [[adenosine]] (ADO).
*   **Receptor Binding:** Adenosine binds to **adenosine A1 receptors**, and ATP binds to **P2X receptors** located on the plasma membrane of the vascular smooth muscle cells surrounding the adjacent afferent arteriole.
*   **Vasoconstriction:** Activation of these receptors leads to an influx of intracellular [[calcium]] ($Ca^{2+}$) within the smooth muscle cells, causing intense vasoconstriction of the afferent arteriole.
*   **Final Result:** The increased afferent arteriolar resistance decreases renal blood flow and normalizes the glomerular hydrostatic pressure and GFR.

**Modulators of TGF:**
*   **Inhibitors/Attenuators:** [[Nitric oxide]] (NO), a potent vasodilator produced by the macula densa, attenuates the TGF response.
*   **Enhancers:** [[Angiotensin|Angiotensin II]] acts to sensitize and enhance the tubuloglomerular feedback mechanism.

#### 2. Macula Densa Feedback & Renin-Angiotensin System
When renal blood flow and GFR fall below normal (e.g., due to [[Postural Hypotension|hypotension]] or hemorrhage), the feedback mechanism acts to preserve filtration through a dual response involving both vasodilation and hormonal activation.

> [!warning] Diagram Alert
> Schematic of the Juxtaglomerular Apparatus highlighting the interaction between the macula densa, granular juxtaglomerular cells, and the afferent/efferent arterioles

**Mechanism in Response to Decreased RBF/GFR:**
*   **Initial Stimulus:** A drop in arterial pressure decreases GFR, resulting in sluggish tubular flow and a *decrease* in NaCl delivery to the macula densa.
*   **Direct Vasodilation:** The decreased NaCl uptake by the macula densa cells reduces the secretion of the vasoconstrictors ATP and adenosine. This withdrawal of vasoconstriction leads to direct vasodilation of the afferent arteriole, improving blood flow into the glomerulus.
*   **Renin Secretion:** Simultaneously, the low NaCl entry stimulates the macula densa to produce Prostaglandin E2 ($PGE_2$), which acts on the adjacent granular cells (juxtaglomerular cells) of the afferent arteriole to trigger the release of renin.
*   **Efferent Vasoconstriction:** Renin initiates the cascade that forms Angiotensin II. Angiotensin II preferentially constricts the efferent arteriole.
*   **Final Result:** The combination of afferent arteriole dilation and efferent arteriole constriction traps blood in the glomerular capillaries, thereby increasing glomerular hydrostatic pressure and returning GFR toward normal despite the low systemic pressure.

| Parameter | Response to High Blood Pressure | Response to Low Blood Pressure |
| :--- | :--- | :--- |
| **GFR & Tubular Flow** | Increased | Decreased |
| **NaCl at Macula Densa** | Increased | Decreased |
| **Primary Mediators** | Increased ATP and Adenosine | Decreased ATP/Adenosine; Increased PGE2 & Renin |
| **Vascular Response** | Afferent arteriole constricts | Afferent dilates; Efferent arteriole constricts |
| **Net Effect** | Lowers GFR & RBF back to normal | Raises GFR & preserves glomerular pressure |

#### 3. The Myogenic Mechanism
The myogenic mechanism is a fundamental property of the vascular smooth muscle itself, independent of external neural or hormonal input, ensuring that changes in systemic pressure do not drastically alter renal blood flow. 

*   **Mechanism:** When increased systemic blood pressure stretches the walls of the afferent arteriole, it physically distorts the smooth muscle cell membranes.
*   **Ion Channel Activation:** This mechanical stretch forces open **stretch-activated calcium channels** (along with voltage-gated $Ca^{2+}$ channels), allowing a rapid influx of calcium ions ($Ca^{2+}$) into the cell.
*   **Response:** The rise in intracellular calcium initiates [[smooth muscle contraction]] (vasoconstriction).
*   **Result:** By constricting in proportion to the stretch, the afferent arteriole increases its vascular resistance precisely enough to offset the increased perfusion pressure, thereby preventing fluctuations in renal blood flow and protecting the delicate glomerular capillaries from hypertensive damage.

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
