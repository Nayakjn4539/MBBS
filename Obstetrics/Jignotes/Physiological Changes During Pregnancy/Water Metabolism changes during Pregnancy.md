---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 35
---

### Water Metabolism Changes During Pregnancy

During pregnancy, significant alterations occur in maternal body water metabolism and fluid balance. Normal gestation is fundamentally a state of hypervolemia and volume overload, characterized by the active retention of water, [[sodium]], and [[potassium]] to meet the physiological demands of the growing [[Human Chorionic Gonadotropin|fetus]] and maternal adaptations.

#### Total Water Gain and Distribution
By term, the average amount of water retained by the maternal body is approximately **6.5 liters**. This fluid is distributed between the maternal compartments and the products of conception.

| Compartment / Source | Approximate Fluid Volume |
| :--- | :--- |
| **Products of Conception** (fetus, placenta, [[amniotic fluid]]) | ~ 3.5 Liters |
| **Maternal Compartment** (expanded plasma volume, extracellular fluid, and enlarged organs) | ~ 3.0 Liters |
| **Total Water Retained** | **~ 6.5 Liters** |

#### Alterations in Electrolytes
Despite the massive accumulation of total body water, the ratio of fluid to electrolytes creates a state of **hemodilution**. 

*   **Sodium Retention:** There is an active retention of approximately **900 mEq** of sodium over the course of the pregnancy.
*   **Potassium Retention:** There is an active retention of approximately **300 mEq** of potassium.
*   **Serum Concentrations:** Despite this net positive retention, the extra retention of water exceeds the retention of solutes. Consequently, both serum sodium level and plasma osmolality decrease compared to the non-pregnant state. 

> [!warning] Diagram Alert
> flowchart showing the proportional increase of total body water versus sodium retention leading to decreased plasma osmolality and hemodilution

#### Mechanisms of Fluid and Sodium Retention
The active retention of sodium and the resulting volume overload are driven by a complex interplay of hormonal and hemodynamic shifts. 

*   **Changes in Osmoregulation:** Pregnancy induces a downward resetting of the osmotic thresholds for both thirst and arginine vasopressin (AVP/ADH) secretion. This new steady state of lower osmolality is established as early as 8 weeks of gestation.
*   **Steroid Hormones:** Elevated levels of [[estrogen]] and [[progesterone]] directly promote fluid retention.
*   **Renin-Angiotensin-Aldosterone System (RAAS):** There is a marked increase in renin-angiotensin activity alongside elevated levels of [[aldosterone]] and deoxycorticosterone, which heavily promote sodium reabsorption in the maternal kidneys.
*   **Atrial Natriuretic Peptide (ANP):** [[Atrial natriuretic peptide]] levels adjust to help manage the expanded intravascular volume and modulate sodium excretion. 

> **Mnemonic to remember the causes of water and sodium retention:**
> **"RAVE O"** (Pregnancy is a *RAVE O*f fluids!)
> *   **R** - **R**enin-Angiotensin-Aldosterone System increase
> *   **A** - **A**trial natriuretic peptide alterations
> *   **V** - **V**asopressin (AVP) threshold resetting
> *   **E** - **E**strogen and Progesterone elevation
> *   **O** - **O**smoregulation threshold decreases 

#### Arginine Vasopressin (AVP/ADH) Dynamics
The regulation of arginine vasopressin undergoes a unique physiological shift:
1.  **Lowered Threshold:** The maternal brain secretes AVP at a lower plasma osmolality than before pregnancy. 
2.  **Increased Clearance:** The placenta produces an enzyme called vasopressinase, which rapidly degrades circulating AVP. 
3.  **Net Result:** Even though the maternal posterior pituitary drastically *increases* the production of AVP to compensate for its rapid degradation, the actual measurable **plasma levels of AVP remain unchanged**. 

#### Clinical Manifestations of Water Metabolism Changes
*   **Early Pregnancy Polyuria:** The lowered osmotic threshold for thirst compels the pregnant woman to significantly increase her water intake early in gestation. This primary polydipsia is the main driver for polyuria (frequent urination) in the first trimester, independent of the mechanical pressure of the expanding [[uterus]] on the bladder.
*   **Hemodilution:** The disproportionate increase in plasma volume compared to red blood cell mass leads to physiological anemia of pregnancy.
*   **Physiological Edema:** The immense retention of water, combined with decreased plasma oncotic pressure and increased venous pressure in the lower extremities (due to the gravid uterus compressing the inferior vena cava), routinely results in dependent physiological edema in the ankles and legs.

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
