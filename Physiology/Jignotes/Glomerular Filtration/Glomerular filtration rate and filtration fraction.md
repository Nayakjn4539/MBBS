---
status: pending
tags: []
subject: Physiology
topic: Glomerular Filtration
up: 314
---

# Glomerular filtration rate and filtration fraction

### Glomerular Filtration Rate (GFR)

Glomerular Filtration Rate (GFR) is defined as the total volume of plasma ultrafiltrate formed each minute by the glomeruli of all functioning nephrons in both kidneys. It serves as the most reliable aggregate index of overall [[Kidney function tests|kidney function]].

*   **Normal Values:** 
    *   **Males:** 90 to 140 mL/min
    *   **Females:** 80 to 125 mL/min
    *   **Daily Average:** Approximately 125 mL/min, which equates to an astounding **180 L/day** of filtered plasma. 

Because the entire plasma volume is only about 3 liters, a GFR of 180 L/day means the entire plasma volume is filtered and processed roughly 60 times each day, allowing for rapid and precise regulation of [[extracellular fluid]] volume and composition.

---

### Filtration Fraction (FF)

The Filtration Fraction (FF) represents the proportion of the renal plasma flow (RPF) that is actually filtered through the glomerular capillaries into Bowman's space.

*   **Formula:** FF = GFR / RPF
*   **Normal Value:** Normally ranges between **0.15 and 0.20 (15% to 20%)**.
*   **Physiological Significance:** Since only about 20% of the plasma is filtered, the remaining 80% to 85% continues through the efferent arteriole and into the [[peritubular capillaries]]. A high FF concentrates the plasma proteins in the efferent arteriole, increasing the peritubular capillary oncotic pressure, which drives downstream tubular reabsorption.

---

### Dynamics of Glomerular Filtration (Starling Forces)

Glomerular filtration is a passive process driven by the balance of [[Starling forces]] across the glomerulo-capsular filtration barrier.

**Mathematical Equation:**
GFR = $K_f \times [(P_{GC} - P_T) - (\pi_{GC} - \pi_T)]$

| Variable | Description | Effect on GFR |
| :--- | :--- | :--- |
| **$K_f$** | **Ultrafiltration coefficient** (product of membrane permeability and filtration surface area) | Increases |
| **$P_{GC}$** | **Glomerular capillary hydrostatic pressure** (blood pressure within the glomerulus) | Promotes (Increases) |
| **$P_T$** (or $P_{BS}$) | **Tubular hydrostatic pressure** (pressure of fluid in Bowman's space) | Opposes (Decreases) |
| **$\pi_{GC}$** | **Glomerular capillary oncotic pressure** (osmotic pull of plasma proteins) | Opposes (Decreases) |
| **$\pi_T$** (or $\pi_{BS}$) | **Tubular oncotic pressure** (osmotic pull of filtrate proteins; normally essentially 0) | Promotes (Increases) |

> [!warning] Diagram Alert
> Schematic of a renal corpuscle demonstrating the direction of Starling forces (PGC pushing out, piGC and PBS pushing in) across the glomerular capillary membrane into Bowman's space.

---

### Measurement of GFR

Because GFR cannot be measured directly, it is determined using the clearance concept. The ideal substance for measuring GFR must be freely filtered at the glomerulus, and neither reabsorbed, secreted, synthesized, nor metabolized by the renal tubules.

*   **Inulin clearance**: The gold standard for measuring GFR. Inulin is an exogenous fructose polymer that perfectly fits the criteria.
    *   **Formula:** GFR = $(U_{inulin} \times V) / P_{inulin}$ 
    *   *(Where U = urine concentration, V = urine flow rate, P = plasma concentration)*
*   **Creatinine clearance**: Endogenous [[Routine urine analysis|creatinine]] is used clinically to estimate GFR. However, because a small amount of creatinine is secreted by the tubules, creatinine clearance slightly overestimates true GFR. As GFR declines in [[chronic kidney disease]], the plasma creatinine concentration rises inversely.

---

### Regulation of GFR and Renal Blood Flow

The kidneys tightly regulate GFR to prevent large fluctuations in water and solute excretion despite changes in systemic blood pressure.

#### 1. Autoregulation (Intrinsic Control)
Maintains GFR and RBF relatively constant when mean arterial pressure (MAP) fluctuates between 80 and 180 mm Hg.
*   **Myogenic mechanism**: Increased arterial pressure stretches the afferent arteriole, opening stretch-activated ion channels. The resulting depolarization and calcium influx cause smooth muscle contraction, restricting blood flow and keeping $P_{GC}$ constant.
*   **[[Tubuloglomerular feedback]]**: 
    1. An increase in GFR leads to increased delivery of NaCl to the macula densa in the distal tubule.
    2. The macula densa cells sense this and release [[adenosine]] and ATP.
    3. These paracrine signals cause vasoconstriction of the afferent arteriole, lowering $P_{GC}$ and returning GFR to normal.

#### 2. Hormonal and Neural Regulation (Extrinsic Control)

| Regulatory Factor | Source / Trigger | Vascular Effect | Net Effect on GFR |
| :--- | :--- | :--- | :--- |
| **Sympathetic nervous system** | Hemorrhage, severe stress | Intense vasoconstriction of afferent and efferent arterioles | $\downarrow$ GFR |
| **[[Angiotensin\|Angiotensin II]]** | Activation of RAAS via low blood pressure/volume | Preferential constriction of the **efferent arteriole** | $\leftrightarrow$ or slightly $\uparrow$ GFR (Maintains GFR despite low RBF) |
| **[[Prostaglandins]]** (PGE2, PGI2) | Dampens excessive sympathetic/Ang II vasoconstriction | Vasodilation of the **afferent arteriole** | $\uparrow$ GFR |
| **[[Atrial Natriuretic Peptide]]** (ANP) | Atrial stretch (volume expansion) | Dilates afferent arteriole; constricts efferent arteriole | $\uparrow$ GFR |

> **💡 Mnemonic for Arteriolar Control:**
> To remember which hormones act on which arterioles:
> **PDA** – **P**rostaglandins **D**ilate **A**fferent (maintains blood flow in).
> **ACE** – **A**ngiotensin II **C**onstricts **E**fferent (maintains GFR by increasing back-pressure).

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
