---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 575
---

# Hypoxic Hypoxia

### Hypoxic Hypoxia (Hypoxemia)

Hypoxic hypoxia is the most common form of [[hypoxia]] and is defined as a condition where the arterial PO2 ($PaO_2$) is abnormally reduced. Because the partial pressure of oxygen in the arterial blood is low, the amount of oxygen binding to [[hemoglobin]] decreases, leading to inadequate oxygen delivery to the tissues.

#### Causes and Pathophysiology
The etiologies of hypoxic hypoxia can be categorized based on the specific defect in the [[Examination of the Newborn#Respiratory System|respiratory system]] or [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] that prevents adequate oxygenation of the blood.

1.  **Decreased Oxygen in the Inspired Air:**
    *   Exposure to high altitude where the barometric pressure and atmospheric $PO_2$ are low.
    *   Breathing in enclosed spaces with diminished oxygen content.
2.  **Hypoventilation:**
    *   Airway obstruction (e.g., [[Foreign body aspiration, Tracheostomy and Hoarseness#Foreign Body Aspiration|foreign body aspiration]], [[asthma]], obstructive sleep apnea).
    *   Respiratory muscle paralysis (e.g., polio, [[myasthenia gravis]], [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]]).
    *   Depression of the respiratory center in the brainstem (e.g., due to morphine poisoning, [[barbiturates]], or [[traumatic brain injury]]).
3.  **Alveolar-Capillary Diffusion Defects:**
    *   Conditions that increase the thickness of the respiratory membrane or decrease the surface area available for gas exchange.
    *   Examples include [[Hemodynamic Pulmonary Edema|pulmonary edema]], pulmonary fibrosis, and [[emphysema]].
4.  **Ventilation-Perfusion Mismatch (V/Q Mismatch):**
    *   Occurs when areas of the lung are perfused with blood but not adequately ventilated, or vice versa.
    *   Common in chronic obstructive pulmonary disease (COPD), [[pneumonia]], and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]].
5.  **Anatomical Shunts (Right-to-Left Shunt):**
    *   Unoxygenated venous blood bypasses the pulmonary capillaries and mixes directly with arterial blood in the systemic circulation.
    *   Examples include [[cyanotic congenital heart diseases]] like [[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]] or [[ventricular septal defects]] with reversed flow.

> **Mnemonic:** To remember the causes of Hypoxic Hypoxia, think **"VAD SH"** (like a bad "VAD" heart pump causing a "SHunt"):
> *   **V** – **V**/Q Mismatch
> *   **A** – **A**ltitude (low inspired $PO_2$)
> *   **D** – **D**iffusion defect
> *   **S** – **S**hunt (Right-to-Left)
> *   **H** – **H**ypoventilation

> [!warning] Diagram Alert
> flowchart showing the pathophysiological mechanisms and causes of hypoxic hypoxia

#### Blood Gas Profile and Clinical Features
Because the primary defect lies in the failure to oxygenate the arterial blood, the classic laboratory signature reflects a drop across all arterial oxygen parameters.

| Parameter | Finding in Hypoxic Hypoxia |
| :--- | :--- |
| **Arterial PO2 ($PaO_2$)** | Decreased |
| **Arterial O2 Content** | Decreased |
| **Hemoglobin Saturation (% $SaO_2$)** | Decreased |
| **Arterial $PCO_2$ ($PaCO_2$)** | Normal, Decreased (due to hyperventilation), or Increased (if caused by hypoventilation) |
| **Peripheral Chemoreceptor Stimulation** | Strongly Stimulated |
| **Arteriovenous O2 Difference** | Normal or Decreased |

*   **Cyanosis:** Readily visible in hypoxic hypoxia because the absolute amount of deoxygenated hemoglobin easily exceeds 5 g/dL in the capillary beds.
*   **Reflex Hyperventilation:** The drop in arterial PO2 stimulates the [[peripheral chemoreceptors]] (found in the carotid bodies and aortic bodies), driving an increase in the rate and depth of respiration.

#### Role of [[Oxygen Therapy]]
The effectiveness of administering 100% pure oxygen (at 1 atmospheric pressure or via hyperbaric oxygen therapy) depends heavily on the underlying cause of the hypoxic hypoxia:

*   **Highly Effective:** In cases caused by high altitude, hypoventilation, diffusion defects, and ventilation-perfusion mismatch. Providing an oxygen-enriched mixture massively increases the alveolar $PO_2$, driving oxygen across the [[alveolar-capillary membrane]] and fully saturating the hemoglobin.
*   **Poorly Effective / Blunted Response:** In cases caused by a right-to-left shunt (venous-to-arterial shunt). Because a fraction of the [[cardiac output]] completely bypasses the ventilated alveoli, the shunted blood never gets exposed to the enriched oxygen. The only extra oxygen added to the non-shunted blood is a minuscule amount of dissolved oxygen in the plasma, which is generally insufficient to overcome the severe mixing with deoxygenated shunted blood.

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
