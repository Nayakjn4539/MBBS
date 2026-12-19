---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 355
---

### Blood Pressure Regulation

[[Blood pressure]] is a critical physiological parameter that must be tightly regulated to ensure adequate systemic perfusion without causing damage to the vascular bed. The integration of multiple genetic, environmental, neural, and humoral inputs maintains this homeostasis.

**Core Equation of Blood Pressure**
Blood pressure is fundamentally determined by two main haemodynamic forces:
**Blood Pressure = [[Cardiac Output]] × Peripheral Vascular Resistance**

> [!warning] Diagram Alert
> flowchart showing the regulation of blood pressure by cardiac output and peripheral resistance

---

#### 1. Determinants of Cardiac Output (CO)
Cardiac output is the volume of blood pumped by the heart per minute. It is determined by heart rate and stroke volume.

*   **Heart Rate & Myocardial Contractility:** Regulated by intrinsic cardiac factors and neural inputs.
*   **Blood Volume:** Strongly influences stroke volume. Blood volume is heavily dependent on renal sodium excretion or resorption.
    *   *Regulators of Blood Volume:*
        *   [[Sodium]] levels.
        *   [[Mineralocorticoids]] (e.g., [[aldosterone]]).
        *   [[Atrial natriuretic peptide]] (ANP).

#### 2. Determinants of Peripheral Vascular Resistance (PVR)
Peripheral vascular resistance is predominantly regulated at the level of the arterioles. The tone of the vascular smooth muscle cells in these vessels is influenced by various neural, humoral, and local factors.

**A. Neural Factors**
*   *Constrictors:* Alpha-adrenergic systems.
*   *Dilators:* Beta-adrenergic systems.

**B. Humoral Factors**
These are circulating chemical mediators that alter the caliber of the blood vessels.

| Action | Humoral Mediators |
| :--- | :--- |
| **Constrictors** | [[Angiotensin\|Angiotensin II]], [[Catecholamines]], Thromboxane, [[Leukotrienes]], Endothelin |
| **Dilators** | [[Prostaglandins]], [[Kinins]], [[Nitric oxide]] (NO) |

> *Mnemonic for Humoral Constrictors:* **CATE** likes to **L**ock vessels!
> *   **C**atecholamines
> *   **A**ngiotensin II
> *   **T**hromboxane
> *   **E**ndothelin
> *   **L**eukotrienes

**C. Local Factors**
Tissues can locally adjust their own blood flow via *autoregulation* based on metabolic needs.
*   Changes in **pH**.
*   Tissue **[[hypoxia]]**.

---

#### 3. The Renin-Angiotensin-Aldosterone System (RAAS)
The [[renin-angiotensin-aldosterone system]] is a major regulator of both blood volume and peripheral vascular resistance.

> [!warning] Diagram Alert
> flowchart showing the sequence of the renin-angiotensin-aldosterone system from the kidney to blood pressure elevation

1.  **Renin Secretion:** Renin is an enzyme secreted by the juxtaglomerular cells of the kidneys in response to decreased blood pressure in the afferent arterioles.
2.  **Conversion to Angiotensin I:** Renin cleaves circulating plasma angiotensinogen (produced by the liver) to form angiotensin I.
3.  **Conversion to Angiotensin II:** Angiotensin I is converted to angiotensin II by angiotensin-converting enzyme (ACE), which is primarily located on the surface of pulmonary and renal [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
4.  **Effects of Angiotensin II:**
    *   *Potent vasoconstrictor:* Directly increases vascular smooth muscle tone, thus raising peripheral vascular resistance.
    *   *Stimulates adrenals:* Triggers adrenal aldosterone secretion.
5.  **Effects of Aldosterone:** Increases renal sodium resorption (and consequently water retention) in the distal tubules, expanding blood volume.

---

#### 4. Counter-Regulatory Mechanisms: Natriuretic Peptides
The heart acts as an endocrine organ to counter-balance the RAAS and prevent volume overload and excessive [[Systemic hypertension|hypertension]].
*   **Atrial natriuretic peptide (ANP):** Stored in cytoplasmic granules of atrial cardiomyocytes.
*   **B-type natriuretic peptide (BNP):** Found in ventricular myocytes.
*   **Release Mechanism:** Secreted in response to increased stretch of the heart chambers (indicating increased blood volume).
*   **Action:** Promote arterial vasodilation and stimulate renal salt and water elimination (natriuresis and diuresis), thereby lowering blood pressure.

---

#### 5. Additional Systemic Regulators
*   **[[Antidiuretic hormone]] (ADH):** Released by the posterior pituitary, promotes water conservation by the kidneys and contributes to vasoconstriction in states of [[hypovolemic shock]].
*   **Neurologic/Psychogenic Factors:** Increased intracranial pressure, sleep apnea, and acute stress (including surgery) can also profoundly influence blood pressure dynamics.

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
