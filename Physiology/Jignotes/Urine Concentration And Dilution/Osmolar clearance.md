---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 356
---
# Osmolar clearance

### Osmolar Clearance ($C_{osm}$)

Osmolar clearance is a critical physiological and clinical parameter used to quantify the kidney's ability to excrete solutes independently of water. It is defined as the volume of plasma that is completely cleared of osmotically active solutes per minute by the kidneys. Evaluating this parameter helps in understanding the concentrating and diluting ability of the kidney and serves as a highly effective marker of overall tubular function.

#### Formula for Osmolar Clearance
The calculation for osmolar clearance mirrors the general formula for renal clearance:

**$C_{osm} = \frac{U_{osm} \times V}{P_{osm}}$**

*   **$C_{osm}$** = Osmolar clearance (ml/min)
*   **$U_{osm}$** = Urine osmolality (mOsm/kg $H_2O$ or mOsm/L)
*   **$P_{osm}$** = Plasma osmolality (mOsm/kg $H_2O$ or mOsm/L)
*   **$V$** = Urine flow rate (ml/min)

#### Relationship with Free Water Clearance ($C_{H_2O}$)
The total volume of urine excreted ($V$) can be conceptually divided into two distinct parts:
1.  **$C_{osm}$**: The volume needed to dissolve all excreted solutes so that they are isosmotic to plasma.
2.  **$C_{H_2O}$** ([[Free water clearance]]): The volume of pure, solute-free water that is either added to or subtracted from the isosmotic fluid to create the final urine.

This relationship is expressed mathematically as:
**$V = C_{osm} + C_{H_2O}$** 
*which rearranges to:* 
**$C_{H_2O} = V - C_{osm}$**

> [!warning] Diagram Alert
> A flowchart showing the calculation of Osmolar Clearance and Free Water Clearance from Urine Volume, Plasma Osmolality, and Urine Osmolality, leading to the clinical interpretation of positive vs. negative free water clearance.

#### Interpretation of Osmolar and Free Water Clearance
The kidneys adjust the proportion of water and solutes excreted based on the hydration status and the levels of [[Antidiuretic hormone]] (ADH). The following table illustrates the physiological states defined by these parameters:

| Physiological State | Osmolality Relationship | $C_{osm}$ vs. $V$ | Free water clearance ($C_{H_2O}$) | Clinical Context / Causes |
| :--- | :--- | :--- | :--- | :--- |
| **Isosmotic Urine** | $U_{osm} = P_{osm}$ | $C_{osm} = V$ | **Zero** ($C_{H_2O} = 0$) | Standard resting state; use of a loop diuretic (which blocks the concentrating/diluting mechanisms). |
| **Hypotonic Urine** (Dilute) | $U_{osm} < P_{osm}$ | $C_{osm} < V$ | **Positive** ($C_{H_2O} > 0$) | Solute-free water is being excreted. Seen in Water diuresis, Primary polydipsia, or [[Diabetes Insipidus]]. |
| **Hypertonic Urine** (Concentrated) | $U_{osm} > P_{osm}$ | $C_{osm} > V$ | **Negative** ($C_{H_2O} < 0$) | Solute-free water is being conserved. Seen in dehydration or high levels of Antidiuretic hormone (ADH). *Also called Free Water Reabsorption ($T^c_{H_2O}$)*. |

#### Clinical Significance
Calculating osmolar clearance and free water clearance is highly useful in clinical practice for evaluating the underlying mechanisms of polyuria (excessive urination). 

*   **[[Water diuresis and osmotic diuresis#Osmotic Diuresis|Osmotic Diuresis]]:** In conditions like [[Diabetes Mellitus]] (where excess glucose spills into the urine), the high solute load drags water with it into the tubules. In this scenario, **$C_{osm}$ is significantly elevated**, driving up the total urine volume ($V$), while $C_{H_2O}$ remains relatively close to zero.
*   **Water Diuresis:** In conditions like Diabetes Insipidus (lack of ADH or renal resistance to ADH) or excess water drinking, the total solute excretion remains normal. Here, **$C_{osm}$ is normal**, but the Urine flow rate ($V$) is huge, resulting in a massively positive $C_{H_2O}$.

> **Mnemonic for Urine Volume Components:**
> Think of urine volume (**V**) as a combination of two "C"s:
> **V** = **C**learance of Osmoles ($C_{osm}$) + **C**learance of Water ($C_{H_2O}$)
> *If you have more volume than osmoles ($V > C_{osm}$), the extra is FREE water!*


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
