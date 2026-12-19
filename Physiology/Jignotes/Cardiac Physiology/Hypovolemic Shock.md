---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 229
---

# Hypovolemic Shock
Hypovolemic shock is a clinical syndrome characterized by inadequate tissue perfusion resulting from a critical decrease in [[cardiac output]] due to a loss of [[Blood Volume Measurement|blood volume]] or fluid volume. It is the most common type of circulatory shock. 

**Common Causes:**
*   **Hemorrhage:** Acute blood loss (e.g., trauma, surgical bleeding).
*   **Plasma loss:** Severe burns.
*   **Fluid and electrolyte loss:** Severe vomiting, diarrhea, or profound dehydration.

**Clinical Manifestations:**
*   Hypotension
*   [[Tachycardia]] (rapid, thready pulse)
*   Cold, pale, and clammy skin (due to peripheral vasoconstriction)
*   Tachypnea (rapid breathing)
*   Intense thirst
*   Restlessness or altered mental status

*Mnemonic for Signs of Shock: "SHOCKED"*
*   **S**kin (cold, pale, clammy)
*   **H**ypotension
*   **O**liguria (decreased urine output)
*   **C**onfusion / Restlessness
*   **K**arate-chop pulse (rapid and thready tachycardia)
*   **E**xtreme thirst
*   **D**eep, rapid breathing (tachypnea)

### Stages of Circulatory Shock

> [!warning] Diagram Alert
> Flowchart showing the three stages of circulatory shock transitioning from non progressive to progressive to irreversible including the positive feedback loops involved in the progressive stage

#### 1. Non-progressive Stage (Compensated Stage)
In this early stage, normal compensatory mechanisms operate successfully to maintain cardiac output and arterial blood pressure without the need for outside medical intervention. This stage typically manages acute blood loss of roughly 10% to 15% of the total blood volume.

*   **Sympathetic Nervous System Activation:** Triggered by baroreceptor reflexes and chemoreceptor reflexes, leading to immediate sympathetic discharge. This causes:
    *   Tachycardia and increased myocardial contractility.
    *   Widespread vasoconstriction in non-vital organs (skin, splanchnic bed) to divert blood to the heart and brain.
*   **[[Renin-Angiotensin-Aldosterone System]]:** Decreased renal perfusion stimulates renin release, which promotes the formation of angiotensin II (a potent vasoconstrictor). This in turn stimulates [[aldosterone]] secretion for sodium and water retention by the kidneys.
*   **[[Antidiuretic Hormone|Vasopressin]] (ADH) Release:** Secreted from the posterior pituitary, enhancing water reabsorption in the renal tubules and acting as a direct vasoconstrictor.
*   **Capillary Fluid Shift Mechanism:** Decreased capillary hydrostatic pressure pulls fluid from the interstitial space into the intravascular compartment to restore blood volume.
*   **Reverse Stress-Relaxation:** The [[blood vessels]] actively contract around the diminished blood volume to increase [[venous return]].

#### 2. Progressive Stage
If the initial cause of the shock is severe enough or remains untreated, the shock steadily worsens. Without medical therapy, the patient will progress toward death. This stage is driven by a vicious cycle of **[[positive feedback mechanisms]]** that continuously further depress cardiac output and tissue perfusion.

*   **Cardiac Depression:** Decreased coronary blood flow leads to myocardial ischemia, weakening the heart muscle and progressively dropping cardiac output.
*   **Vasomotor Failure:** Severe cerebral ischemia causes the vasomotor center in the medulla to depress and eventually fail, leading to widespread vasodilation and a precipitous drop in [[blood pressure]].
*   **Increased Capillary Permeability:** Tissue ischemia damages capillary [[Mechanisms maintining Fluidity of Blood|endothelial cells]], causing fluid to leak into the interstitium, which further reduces intravascular volume.
*   **Release of Toxins:** Ischemic tissues release toxic substances (e.g., [[histamine]], [[bradykinin]], and various tissue enzymes). Additionally, decreased intestinal blood flow impairs the mucosal barrier, allowing [[Septic Shock|endotoxin]] from gut bacteria to enter the circulation, causing further vasodilation and severe cardiac depression.
*   **Cellular Deterioration:** Cells are forced to switch to anaerobic metabolism, producing excess [[Lactic Acid Formation\|lactic acid]] and causing severe [[metabolic acidosis]]. Essential cellular energy reserves ([[Adenosine Triphosphate|ATP]]) become rapidly depleted.
*   **Sludged Blood:** Sluggish blood flow and accumulated tissue metabolites cause red blood cells to agglutinate, leading to microvascular thrombosis.

#### 3. Irreversible Stage (Refractory Stage)
In this final, terminal stage, the shock has progressed to such an extreme extent that all forms of known medical therapy (including massive blood transfusions and vasopressors) are inadequate to save the patient's life. 

*   **Catastrophic Tissue Damage:** Cellular and tissue damage is widespread and irreparable. Even if cardiac output and blood pressure are temporarily restored via clinical interventions, the underlying tissue deterioration continues unchecked.
*   **High-Energy Phosphate Depletion:** There is massive depletion of cellular ATP reserves. Furthermore, degraded [[adenosine]] is converted into [[Uric Acid Synthesis Inhibitors|uric acid]] and diffuses out of the cells. Because cells cannot synthesize new ATP fast enough, cellular death is inevitable.
*   **Multi-Organ Failure:** The patient experiences progressive failure of the kidneys ([[acute renal failure]]), lungs (shock lung syndrome), liver, and brain, culminating inevitably in death.

### Summary Table: Stages of Hypovolemic Shock

| Stage | Pathophysiological Focus | Reversibility | Key Mechanisms & Features |
| :--- | :--- | :--- | :--- |
| **Non-progressive Stage** | Compensation | Reversible without therapy | Sympathetic stimulation, Renin-Angiotensin System, Vasopressin release, Fluid shift |
| **Progressive Stage** | Deterioration | Reversible WITH active medical therapy | Positive feedback loops, Cardiac depression, Vasomotor failure, Metabolic acidosis, Capillary leakage |
| **Irreversible Stage** | Terminal damage | Irreversible (Fatal) | Severe ATP depletion, widespread cellular necrosis, Multi-organ failure |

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
