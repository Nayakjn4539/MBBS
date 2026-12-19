---
status: pending
tags: []
subject: Physiology
topic: Renal Blood Flow
up: 327
---
### Autoregulation of Renal Blood Flow
Autoregulation of renal blood flow (RBF) is the intrinsic ability of the [[kidney]] to maintain a relatively constant blood flow and glomerular filtration rate (GFR) despite significant fluctuations in mean arterial pressure (MAP). 
*   **Autoregulatory Range:** Renal blood flow and glomerular filtration rate remain strictly constant when the mean arterial pressure fluctuates between **80 and 180 mm Hg** (or 80 to 170 mm Hg, depending on the text). 
*   **Intrinsic Nature:** This regulation is entirely intrinsic to the kidney; it functions perfectly even in a denervated, isolated kidney.
*   **Exception:** While RBF and GFR are autoregulated, **urine output is NOT autoregulated**. An increase in mean arterial pressure directly increases urine volume, a phenomenon known as pressure diuresis and pressure natriuresis.

> [!warning] Diagram Alert
> graph showing autoregulation of renal blood flow and glomerular filtration rate remaining constant while urine output increases against mean arterial pressure

#### Mechanisms of Autoregulation

Autoregulation is mediated primarily by adjusting the resistance of the afferent arteriole. There are two major mechanisms responsible for this process:

##### 1. The Myogenic Mechanism
This mechanism relies on the intrinsic property of vascular smooth muscle cells within the wall of the afferent arteriole to contract when stretched. 

*   **When Blood Pressure Increases:**
    1. Increased arterial pressure stretches the walls of the afferent arteriole.
    2. Stretch induces the opening of stretch-activated calcium channels (voltage-gated [[Methods of Transport Across cell Membrane|calcium channels]]) in the [[cell membrane]].
    3. Influx of calcium ions (Ca++) into the smooth muscle cells triggers contraction.
    4. Resulting vasoconstriction increases vascular resistance, offsetting the increased pressure and maintaining a constant renal blood flow and glomerular filtration rate.
*   **When Blood Pressure Decreases:**
    1. Decreased stretch causes the calcium channels to close.
    2. The afferent arteriole undergoes vasodilation, decreasing resistance to maintain constant flow.

##### 2. Tubuloglomerular Feedback (TGF)
This is a flow-dependent mechanism mediated by the [[juxtaglomerular apparatus]], specifically sensing the sodium chloride (NaCl) concentration in the tubular fluid. 

*   **When GFR/Blood Pressure Increases:**
    1. Increased GFR leads to an increased flow of tubular fluid through the [[loop of Henle]].
    2. This results in increased delivery of sodium chloride to the macula densa cells located in the early distal tubule.
    3. The macula densa cells actively take up the excess NaCl via the **1Na+-1K+-2Cl− symporter** (NKCC2).
    4. Increased intracellular NaCl causes increased production and release of [[Adenosine Triphosphate|ATP]] and [[adenosine]] into the [[Chemical acid-base buffer systems\|interstitial fluid]].
    5. Adenosine binds to **A1 receptors**, and ATP binds to **P2X receptors** on the adjacent vascular smooth muscle of the afferent arteriole.
    6. This binding triggers an influx of calcium ions, causing powerful vasoconstriction of the afferent arteriole, thereby reducing GFR and RBF back to normal levels.

*   **When GFR/Blood Pressure Decreases:**
    1. Decreased GFR reduces NaCl delivery to the macula densa.
    2. Decreased NaCl uptake leads to a drop in ATP and adenosine release, causing vasodilation of the afferent arteriole.
    3. Simultaneously, the decreased NaCl sensing stimulates the juxtaglomerular cells to release renin.
    4. Renin ultimately increases levels of angiotensin II, which selectively constricts the efferent arteriole, helping to elevate glomerular hydrostatic pressure and restore GFR.

> [!warning] Diagram Alert
> flowchart showing the tubuloglomerular feedback mechanism starting from increased GFR to the release of adenosine and subsequent afferent arteriole constriction

> **Mnemonic for Tubuloglomerular Feedback Mediators:**
> Remember the 3 **A**'s: 
> **A**TP and **A**denosine cause **A**fferent arteriole constriction!

#### Comparison of Autoregulatory Mechanisms

| Feature | Myogenic Mechanism | [[Tubuloglomerular Feedback]] |
| :--- | :--- | :--- |
| **Primary Trigger** | Stretch of the afferent arteriole wall due to increased [[blood pressure]] | Increased sodium chloride delivery to the macula densa |
| **Sensor** | Vascular smooth muscle of the afferent arteriole | Macula densa cells of the juxtaglomerular apparatus |
| **Mediators** | Calcium ions influx via stretch-activated channels | Adenosine and ATP |
| **Effector** | Contraction of afferent arteriole | Contraction of afferent arteriole |
| **Role of Renin** | Not directly involved | Low flow state stimulates renin release for efferent arteriole constriction |

#### Factors Modulating Autoregulation

While the primary mechanisms function autonomously, various paracrine and endocrine factors can fine-tune or shift the autoregulatory response:
*   **Enhancers of TGF:** Angiotensin II makes the tubuloglomerular feedback mechanism more sensitive, enhancing the vasoconstrictive response.
*   **Attenuators of TGF:** [[Nitric oxide]] (NO) and [[prostaglandins]] (like PGE2 and PGI2) are vasodilators that blunt the tubuloglomerular feedback response, ensuring the kidney does not suffer from severe ischemic damage during profound vasoconstriction.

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
