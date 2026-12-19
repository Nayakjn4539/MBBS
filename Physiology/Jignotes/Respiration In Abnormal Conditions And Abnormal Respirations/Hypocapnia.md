---
status: pending
tags: []
subject: Physiology
topic: Respiration In Abnormal Conditions And Abnormal Respirations
up: 588
---

# Hypocapnia

**Definition**
*   Hypocapnia is defined as a marked reduction in the arterial partial pressure of carbon dioxide (PaCO2) in the blood. During this state, PaCO2 drops from its normal physiological value of approximately 40 mm Hg to levels as low as 15 mm Hg.
*   Simultaneously, the alveolar partial pressure of oxygen (alveolar PO2) steeply rises, frequently reaching between 120 and 140 mm Hg. 

**Etiology**
*   **Voluntary hyperventilation:** Conscious, rapid, and deep breathing mechanisms.
*   **Psychogenic/Emotional states:** Chronic hypocapnia is classically observed in neurotic patients or individuals suffering from acute anxiety and panic disorders who chronically hyperventilate.

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiological cascade from hyperventilation to hypocapnia and its resulting systemic effects on the brain, heart, and kidneys

### Pathophysiology and Systemic Effects

**1. Central Nervous System (CNS) Effects**
The nervous system is highly sensitive to carbon dioxide variations, making neurological symptoms the most prominent feature of hypocapnia.
*   **Cerebral Vasoconstriction:** Hypocapnia exerts a potent and direct constrictor effect on cerebral blood vessels. This reduces overall cerebral blood flow by 30% or more.
*   **Cerebral Ischemia:** The subsequent drop in cerebral perfusion leads to transient cerebral ischemia, which manifests clinically as dizziness, light-headedness, and sensory abnormalities such as paresthesia (numbness and tingling in the extremities).
*   **Calcium Shift:** A drop in CO2 creates an alkalotic state, prompting plasma proteins to bind more freely to calcium. This dramatically lowers **ionic Ca2+** levels (while total serum calcium remains normal). This functional [[hypocalcemia]] triggers enhanced neuromuscular excitability (tingling, numbness, and potential tetany).

*Mnemonic for the CNS features of Hypocapnia:* **C-L-I-P**
*   **C**erebral vasoconstriction
*   **L**ight-headedness
*   **I**onic calcium drop (causing tingling/numbness)
*   **P**aresthesias

**2. Respiratory System Effects**
*   **Loss of Respiratory Drive:** The sharp drop in CO2 removes the primary chemical drive acting on the [[central chemoreceptors]]. This directly depresses the respiratory center in the medulla oblongata.
*   **[[Periodic Breathing]]:** Following a short burst of hyperventilation (2-3 minutes), the sudden drop in PaCO2 frequently results in apnea (cessation of breathing). This can be followed by alternating cycles of shallow and deep breaths—known as periodic breathing—until normal CO2 levels gradually re-accumulate and stabilize the respiratory drive.

**3. Cardiovascular System (CVS) Effects**
The cardiovascular response to hypocapnia is a complex tug-of-war between direct vessel effects and central nervous system reflexes.
*   **Vascular Tone:** Hypocapnia has a direct constricting effect on many peripheral blood vessels. 
*   **Central Control:** Simultaneously, it acts centrally to depress the vasomotor center.
*   **Net Hemodynamic Result:** Because the peripheral vasoconstriction and the central vasodilation effectively oppose each other, the mean arterial blood pressure is usually unchanged or only slightly elevated. [[Cardiac output]] generally exhibits a slight increase, though coronary flow restriction may sometimes impair output.

**4. Acid-Base and Renal Effects**
*   **[[Respiratory Alkalosis]]:** The excessive washout of CO2 shifts the carbonic acid-bicarbonate buffer system, resulting in alkalemia.
*   **Renal Compensation:** The kidneys act to correct the blood pH by inhibiting acid secretion (H+ ion secretion) within the renal tubule. 
*   **Urine Alteration:** This renal compensatory mechanism leads to the excretion of alkaline urine rich in bicarbonate (HCO3-), actively decreasing plasma bicarbonate levels to normalize the pH.

### Duration-Dependent Effects of Hyperventilation

| Duration of Hyperventilation | Primary Physiological Alterations | Clinical Manifestations |
| :--- | :--- | :--- |
| **Short Duration (2-3 min)** | Rise in alveolar PO2, drop in arterial PCO2 | Transient apnea, periodic breathing |
| **Long Duration (5-30 min)** | Extensive CO2 washout, alkalemia, initiation of renal compensation | Dizziness, paresthesia, slight increase in [[blood pressure]], excretion of alkaline urine |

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
