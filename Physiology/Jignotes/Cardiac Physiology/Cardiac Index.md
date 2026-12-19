---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 204
---

# Cardiac Index

### Definition
The Cardiac Index (CI) is a vital hemodynamic parameter that relates the [[Cardiac Output]] (CO) from the left ventricle in one minute to the Body Surface Area (BSA) of the individual. It provides a standardized measure of myocardial performance and circulatory efficiency, allowing for accurate cardiovascular assessment among individuals of varying body sizes. 

### Formula and Calculation
The formula for calculating the Cardiac Index is:

**CI = CO / BSA**

*   **CO** = Cardiac Output (measured in L/min), which is the product of Stroke Volume and Heart Rate.
*   **BSA** = Body Surface Area (measured in $m^2$), often calculated in clinical settings using the Dubois formula.

### Normal Values and Units
*   **Normal Average Value:** Approximately 3.2 $L/min/m^2$. 
*   **Unit of Measurement:** Liters per minute per square meter ($L/min/m^2$).

> [!warning] Diagram Alert
> flowchart illustrating the derivation of cardiac index from heart rate, stroke volume, and body surface area

### Physiological Significance
Relying solely on Cardiac Output can be misleading in a clinical setting because a normal absolute CO for a small individual would be entirely inadequate for a much larger person. The Cardiac Index corrects for this discrepancy by factoring in the patient's physical size.
*   **Standardization:** It is the primary metric used to standardize Cardiac Output across individuals of different weights and heights, offering a normalized baseline of tissue perfusion.
*   **Exercise Response:** During muscular exercise, the body's oxygen consumption increases dramatically, demanding a parallel rise in the Cardiac Index to meet the heightened metabolic needs of the active skeletal muscles.

### Clinical Application and Alterations
Evaluating the Cardiac Index is essential in diagnosing and managing patients in critical care and assessing overall cardiac health.

*   **Decreased Cardiac Index:**
    *   A reduction in CI generally indicates inadequate tissue perfusion and inability of the heart to meet metabolic demands.
    *   It is classically observed in pathological states such as [[heart failure]], [[cardiogenic shock]], acute [[Myocardial Infarction)|myocardial infarction]], and severe [[valvular heart disease]].
    *   Clinically, severe drops in CI are hallmarks of circulatory failure and require immediate intervention.

*   **Increased Cardiac Index:**
    *   A rise in CI normally occurs during physiological stress such as intense [[Glycogenesis|exercise]].
    *   It can also be observed in hyperdynamic pathological states where peripheral vascular resistance drops, such as [[septic shock]], severe [[Definition and Classification of Anemia|anemia]], and [[thyrotoxicosis]] (or [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]).

### Summary of Major Cardiac Parameters
| Parameter | Formula | Normal Value | Significance |
| :--- | :--- | :--- | :--- |
| Cardiac Output (CO) | HR × SV | ~ 5 L/min | Total volume of blood pumped by the heart per minute |
| Stroke Volume (SV) | EDV - ESV | ~ 70 mL | Volume of blood ejected per beat |
| Ejection Fraction (EF) | (SV / EDV) × 100 | ~ 65% | Index of ventricular contractility |
| Cardiac Index (CI) | CO / BSA | ~ 3.2 $L/min/m^2$ | Standardized measurement of cardiac output relative to patient size |

### Mnemonic
To easily remember the formula for calculating Cardiac Index:
**C**ardiologists **I**nspect **C**ardiac **O**utput **B**y **S**urface **A**rea 
(CI = CO / BSA)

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
