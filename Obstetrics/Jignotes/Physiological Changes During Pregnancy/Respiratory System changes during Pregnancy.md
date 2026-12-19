---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 38
---

# Respiratory System changes during Pregnancy

### Anatomical Changes
During pregnancy, the enlarging gravid uterus alters the physical dimensions of the chest cavity and the resting position of the respiratory muscles:
*   **Diaphragmatic Shift**: The diaphragm is elevated by approximately 4 cm.
*   **Diaphragmatic Excursion**: Despite the elevation, the diaphragmatic excursion increases by 1–2 cm, which causes breathing to become predominantly diaphragmatic.
*   **Chest Expansion**: Due to the relaxation of ligaments attaching the ribs to the sternum, the transverse diameter of the chest expands by 2 cm, and the overall chest circumference increases by 5–7 cm.
*   **Subcostal Angle**: The subcostal angle widens significantly from 68° to 103°.

### Mucosal Changes
Hormonal changes (predominantly mediated by [[estrogen]] and [[progesterone]]) lead to significant alterations in the lining of the [[upper respiratory tract]]:
*   The mucosa of the [[nasopharynx]] and respiratory tract becomes markedly hyperemic and edematous.
*   There is a noticeable increase in mucus secretion.
*   *Clinical presentation*: These mucosal changes frequently cause nasal stuffiness and, occasionally, [[Vitamin K|epistaxis]] (nosebleeds). 

### Pulmonary Function and Lung Volumes
Pregnancy causes dramatic shifts in lung capacities and volumes to accommodate increased oxygen demands. 

> [!warning] Diagram Alert
> Bar chart or spirometry graph comparing non-pregnant vs. term pregnant lung volumes, specifically highlighting the increase in Tidal Volume and decrease in Functional Residual Capacity

*Mnemonic to remember Decreased Lung Volumes:* **FRED** 
(**F**unctional residual capacity, **R**esidual volume, **E**xpiratory reserve volume all **D**ecrease).

| Parameter | Change during Pregnancy | Value / Percentage Change |
| :--- | :--- | :--- |
| **Tidal volume (TV)** | **Increased** | Increases by ~40%. |
| **Minute ventilation** | **Increased** | Increases by ~40%. |
| **Inspiratory capacity (IC)** | **Increased** | Increases by 5–10% (200–250 mL). |
| **Airway conductance** | **Increased** | Total pulmonary resistance is reduced due to the relaxing effect of progesterone. |
| **Oxygen consumption** | **Increased** | Overall O2 demand increases by ~20%. |
| **Functional residual capacity (FRC)** | **Decreased** | Decreases by 20–30% (400–700 mL) due to diaphragm elevation. |
| **Expiratory reserve volume (ERV)** | **Decreased** | Decreases by 15–20% (200–300 mL). |
| **Residual volume (RV)** | **Decreased** | Decreases by ~20% (200–400 mL). |
| **Total lung capacity (TLC)** | **Decreased** | Decreases slightly by ~5%. |
| **Respiratory rate (RR)** | **Unchanged** | Remains normal. |
| **Vital capacity (VC)** | **Unchanged** | Maintained throughout pregnancy. |
| **Maximum breathing capacity** | **Unchanged** | Unaffected by pregnancy. |

### Biochemical and Acid-Base Changes
The pregnant state necessitates enhanced gas exchange to support the [[Human Chorionic Gonadotropin|fetus]]:
*   **Hyperventilation**: A state of physiological hyperventilation occurs, primarily driven by the action of progesterone on the respiratory center, which increases its sensitivity to carbon dioxide.
*   **Acid-Base Balance**: The hyperventilation leads to a drop in maternal PaCO2, creating a state of chronic respiratory alkalosis. 
*   **Compensation**: This [[respiratory alkalosis]] is partially compensated by increased renal excretion of bicarbonate, resulting in a mild [[metabolic acidosis]].
*   **Blood pH**: The maternal [[Acid Base Equillibrium|blood pH]] slightly increases to approximately 7.42.

### Clinical Implications
Understanding these physiological shifts is crucial for managing the pregnant patient, especially in acute care settings:
1.  **Physiological Dyspnea**: Due to hyperventilation and decreased PaCO2, the pregnant woman often feels shortness of breath (dyspnea) even without underlying pathology. If oxygen saturation is normal (above 95%), this breathlessness is considered physiological.
2.  **Anesthesia and Intubation Risks**: 
    *   The combination of a reduced functional residual capacity (FRC) and increased oxygen consumption means that a pregnant woman will develop [[hypoxia]] much more rapidly during periods of apnea (e.g., during the induction of general anesthesia). 
    *   Hyperemia and mucosal edema increase the risk of bleeding and trauma during procedures such as [[endotracheal intubation]] or nasogastric tube placement.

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
