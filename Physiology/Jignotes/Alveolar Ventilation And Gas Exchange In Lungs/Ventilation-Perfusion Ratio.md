---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 547
---
# Ventilation-Perfusion Ratio

### Definition and Normal Values

The ventilation-perfusion ratio ($V_A/Q$) represents the dynamic relationship between the volume of air reaching the functioning alveoli per minute ([[alveolar ventilation]], $V_A$) and the volume of blood reaching the pulmonary capillaries per minute (pulmonary blood flow or perfusion, $Q$). It is the most critical determinant of exact gas exchange within the lungs.

*   **Normal Alveolar Ventilation ($V_A$):** ~ 4 L/min.
*   **Normal Pulmonary Blood Flow ($Q$):** ~ 5 L/min (which equals total [[cardiac output]]).
*   **Normal Global $V_A/Q$ Ratio:** $4 / 5$ = **0.8**.

> [!warning] Diagram Alert
> An anatomical diagram of the lungs illustrating the distribution of ventilation and perfusion from the apex to the base, including the resulting V/Q ratios at different lung levels

### Regional Variations in the Lung

Due to the effects of gravity, both ventilation and perfusion are unequal across different regions of the upright lung. 
*   **Both ventilation and perfusion** are greater at the lung base than at the lung apex.
*   However, the gravitational effect on blood is greater than on air. Therefore, **perfusion increases much more steeply from apex to base than alveolar ventilation does**. 

| Characteristic | Lung Apex (Top) | Lung Base (Bottom) |
| :--- | :--- | :--- |
| **Ventilation ($V_A$)** | Lower | Higher |
| **Perfusion ($Q$)** | Much lower | Much higher |
| **$V_A/Q$ Ratio** | **High** (~ 2.5 to 3.0) | **Low** (~ 0.6) |
| **Gas Exchange State** | Acts somewhat as physiologic dead space | Acts somewhat as a physiologic shunt |
| **Alveolar $PO_2$** | High (~ 132 mmHg) | Lower (~ 89 mmHg) |
| **Alveolar $PCO_2$** | Low (~ 28 mmHg) | Higher (~ 42 mmHg) |

*Mnemonic:* **A**pex = **A**ir (High V/Q, relatively more ventilation than perfusion). **B**ase = **B**lood (Low V/Q, relatively more perfusion than ventilation).

### Extremes of the V/Q Ratio 

The normal $V_A/Q$ ratio lies on a continuum between two absolute extremes:

#### 1. $V_A/Q = 0$ (Physiologic Shunt)
*   **Mechanism:** Occurs when there is **perfusion but absolutely no ventilation** ($V_A = 0$). 
*   **Alveolar Gases:** Because fresh air cannot reach the alveolus, the trapped alveolar gas completely equilibrates with incoming mixed venous blood.
*   **Values:** Alveolar $PO_2$ drops to 40 mmHg and Alveolar $PCO_2$ rises to 45 mmHg.
*   **Clinical Correlates:** Airway obstruction, severe [[pneumonia]], [[atelectasis]], or mucous plugs.

#### 2. $V_A/Q = \infty$ (Physiologic Dead Space)
*   **Mechanism:** Occurs when there is **ventilation but absolutely no perfusion** ($Q = 0$).
*   **Alveolar Gases:** Because there is no capillary blood extracting oxygen or delivering carbon dioxide, the alveolar gas completely equilibrates with inspired air.
*   **Values:** Alveolar $PO_2$ rises to 149 mmHg and Alveolar $PCO_2$ drops to 0 mmHg.
*   **Clinical Correlates:** [[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]] blocking a branch of the pulmonary artery. 

> [!warning] Diagram Alert
> An O2-CO2 diagram showing the continuous curve of V/Q ratios from V/Q=0 (mixed venous blood values) through normal V/Q=0.8, up to V/Q=infinity (inspired air values)

### Pathological V/Q Mismatch

Mismatching of ventilation and perfusion is the most frequent cause of systemic arterial hypoxemia in cardiopulmonary disease. 
*   **Effects of V/Q Mismatch:** Widens the alveolar-arterial oxygen gradient ($AaDO_2$) and predominantly causes [[hypoxic hypoxia]]. 
*   **Response to 100% Oxygen:** If hypoxemia is purely due to V/Q mismatch, administering 100% oxygen will correct the hypoxemia. However, if a true anatomical right-to-left shunt exists ($V_A/Q = 0$), administering 100% oxygen will *not* fully correct the hypoxemia because the shunted blood never interfaces with the oxygen-enriched alveoli.

### Compensatory Mechanisms for V/Q Mismatch

The body possesses intrinsic autoregulatory mechanisms to minimize wasted ventilation and wasted perfusion:

1.  **Hypoxic Pulmonary Vasoconstriction (HPV):**
    *   When an alveolus is poorly ventilated (Low V/Q), the localized drop in alveolar $PO_2$ triggers contraction of local pulmonary vascular smooth muscle.
    *   This unique reflex diverts desaturated blood *away* from poorly ventilated (hypoxic) alveoli and redirects it toward well-ventilated (normoxic) alveoli, improving the overall V/Q match and oxygenation.
2.  **Bronchoconstriction:**
    *   When an area of the lung is poorly perfused (High V/Q), such as in a pulmonary embolism, the localized drop in alveolar $PCO_2$ triggers local bronchoconstriction.
    *   This diverts ventilation away from non-perfused areas, reducing wasted dead space ventilation.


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
