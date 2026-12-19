---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 541
---

# Physiological Dead Space

Physiological Dead Space (PDS) is defined as the total volume of air within the [[Examination of the Newborn#Respiratory System|respiratory system]] that does not equilibrate with blood or participate in gaseous exchange. It is also functionally referred to as wasted ventilation.

#### Components of Physiological Dead Space
The Physiological Dead Space is the sum of two distinct volumetric compartments in the respiratory tract:

**1. [[Anatomical Dead Space]] (ADS)**
*   **Definition:** The volume of air trapped within the conducting airways (from the nostrils down to the terminal bronchioles). These structures lack the ability to exchange gases with the blood.
*   **Normal Value:** Approximately **150 mL** in a healthy adult (roughly equivalent to 1 mL per pound of ideal body weight).
*   **Measurement:** Typically measured using Fowler's method (also known as the single-breath nitrogen technique).

**2. Alveolar Dead Space (ALDS)**
*   **Definition:** The volume of air contained within [[alveoli]] that are well-ventilated but receive decreased or zero pulmonary blood flow (lack of perfusion).
*   **Normal Value:** Approximately **0 mL** in healthy individuals, because all ventilated alveoli are adequately perfused.

**Formula:**
> **Physiological Dead Space = Anatomical Dead Space + Alveolar Dead Space**

#### Measurement of Physiological Dead Space
The Physiological Dead Space is measured clinically using **Bohr's equation**, which relies on the principle that the carbon dioxide in expired air comes exclusively from perfused alveoli, and none comes from the dead space.

**Bohr's equation:**
$$V_D = V_T \times \frac{PaCO_2 - PECO_2}{PaCO_2}$$

*   **$V_D$**: Volume of Physiological Dead Space
*   **$V_T$**: Tidal volume
*   **$PaCO_2$**: Partial pressure of $CO_2$ in arterial blood (assumed to equal alveolar $CO_2$)
*   **$PECO_2$**: Average partial pressure of $CO_2$ in mixed expired air

> [!warning] Diagram Alert
> schematic representation of Bohr's equation variables showing the mixing of alveolar air and dead space air during expiration

#### Normal vs. Pathological States

| Condition | Relationship | Explanation |
| :--- | :--- | :--- |
| **Healthy Individuals** | PDS $\approx$ ADS | Alveolar Dead Space is negligible (~0 mL). Therefore, the physiological dead space equals the volume of the conducting airways (~150 mL). |
| **Pathological States** | PDS $>$ ADS | Alveolar Dead Space increases due to disrupted [[pulmonary circulation]]. In severe cases, PDS can be up to 10 times the ADS (reaching 1 to 2 liters). |

#### Applied Physiology and Clinical Significance

*   **[[Ventilation-Perfusion Ratio]] (V/Q) Mismatch:** Physiological Dead Space occurs in areas of the lung where the V/Q ratio approaches infinity (V/Q = $\infty$). This means there is normal ventilation but zero perfusion.
*   **Positional Variation:** In an upright, healthy individual, the pulmonary apex has a much higher V/Q ratio compared to the base, resulting in a small, normal degree of physiological dead space in the apical regions. 
*   **Impact on the [[Work of Breathing]]:** A high Physiological Dead Space means that a significant portion of minute ventilation is wasted. To maintain normal blood gases, the body must compensate by increasing the tidal volume or respiratory rate. This significantly increases the work of breathing and can eventually lead to respiratory muscle fatigue and respiratory failure.
*   **Common Pathological Causes:** Conditions that obliterate or obstruct pulmonary capillaries heavily increase Alveolar Dead Space. Examples include:
    *   [[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]] (sudden blockage of pulmonary blood flow)
    *   [[Emphysema]] (destruction of alveolar walls and their capillary beds)
    *   [[Heart failure]] (decreased [[cardiac output]] reaching the lungs)
    *   Pulmonary fibrosis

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
