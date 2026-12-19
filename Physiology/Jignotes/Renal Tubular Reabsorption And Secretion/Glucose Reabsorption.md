---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 346
---
# Glucose Reabsorption

### Overview of Glucose Handling by the Kidneys
In a healthy individual, [[glucose]] is freely filtered by the glomerular capillaries and is almost completely reabsorbed from the renal tubules. Under normal physiological conditions, 100% of the filtered glucose is reabsorbed, resulting in zero glucose appearing in the urine. 

*   **Reabsorption:** Occurs exclusively in the proximal tubule.
*   **Secretion:** There is **no** tubular secretion of glucose.

---

### Mechanism of Glucose Reabsorption
The reabsorption of glucose is a classic example of **[[secondary active transport]]** coupled with sodium reabsorption. The process involves two distinct steps across the tubular epithelial cell membranes:

#### 1. Apical (Luminal) Membrane Transport
*   **Mechanism:** Secondary active transport.
*   **Transporter:** Sodium-glucose cotransporter ([[SGLT]]).
*   **Driving Force:** The transport of glucose into the cell goes against its concentration gradient. The energy for this process is provided by the downhill electrochemical gradient of sodium ions moving into the cell.
*   This gradient is ultimately maintained by the **Na+-K+ ATPase pump** located on the basolateral membrane, which actively pumps Na+ out of the cell (primary active transport).

#### 2. Basolateral Membrane Transport
*   **Mechanism:** [[Facilitated diffusion]].
*   **Transporter:** Glucose transporter ([[GLUT]]).
*   **Driving Force:** Glucose moves passively down its concentration gradient from the high intracellular concentration into the [[Chemical acid-base buffer systems|interstitial fluid]] and subsequently into the [[peritubular capillaries]].

> [!warning] Diagram Alert
> Flowchart illustrating the entry of Na+ and Glucose via SGLT on the apical membrane, the exit of Na+ via Na+-K+ ATPase, and the exit of Glucose via GLUT on the basolateral membrane of the proximal tubule cell.

---

### Segmental Differences in the Proximal Tubule
Glucose reabsorption dynamics change as the filtrate moves through the first and second halves of the proximal tubule. 

| Feature | Early Proximal Tubule (First Half) | Late Proximal Tubule (Second Half) |
| :--- | :--- | :--- |
| **Apical Transporter** | SGLT2 | SGLT1 |
| **Basolateral Transporter** | [[Glucose Transporters\|GLUT2]] | GLUT1 |
| **Stoichiometry** | 1 Na+ : 1 Glucose | 2 Na+ : 1 Glucose |
| **Affinity & Capacity** | Low affinity, High capacity | High affinity, Low capacity |
| **Proportion Reabsorbed** | ~90-98% of filtered load | Remaining 2-10% of filtered load |

*Mnemonic:* **"Early birds get the 2s, latecomers get the 1s."** 
(The **early** proximal tubule uses SGLT**2** and GLUT**2**; the **late** proximal tubule uses SGLT**1** and GLUT**1**).

---

### Transport Maximum (Tm) and Renal Splay
The carrier proteins that reabsorb glucose have a maximum functional capacity. 
*   **Transport Maximum (Tm):** When large quantities of glucose enter the renal tubules (such as in [[diabetes mellitus]]), the transport enzymes become completely saturated. Once the filtered load of glucose exceeds this saturation point, further increases in tubular glucose cannot be reabsorbed. 
*   **[[Renal Threshold]]:** The plasma glucose concentration at which glucose first begins to appear in the urine. 
*   Because the rate of glucose reabsorption is limited by the concentration of the transport enzymes in the proximal tubular cells, any excess glucose spilling past the proximal tubule cannot be reabsorbed by distal segments and is excreted.

---

### Applied Physiology and Clinical Correlation

*   **Diabetes Mellitus:** The most common cause of glucosuria (glucose in the urine). The filtered load of glucose exceeds the Transport Maximum of the SGLT carriers due to chronic hyperglycemia, leading to osmotic diuresis and polyuria.
*   **Fanconi Syndrome:** A generalized defect in proximal tubular reabsorption. It involves impaired reabsorption of glucose, [[amino acids]], [[phosphate]], and bicarbonate, leading to glucosuria despite a normal plasma glucose level.
*   **GLUT2 Mutations:** Inactivating mutations in the gene encoding GLUT2 lead to decreased glucose reabsorption in the proximal tubule, directly causing glucosuria.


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
