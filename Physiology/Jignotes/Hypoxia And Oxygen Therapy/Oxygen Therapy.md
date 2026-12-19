---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 579
---
# Oxygen Therapy

### METHODS OF OXYGEN ADMINISTRATION

Oxygen therapy is administered to combat various forms of [[hypoxia]] by increasing the partial pressure of oxygen in the inspired air ($PIO_2$). 

*   **Nasal cannula / Intranasal tube:** Delivers a continuous flow of oxygen at relatively low concentrations. It is highly useful in conditions like chronic obstructive pulmonary disease ([[Chronic Bronchitis|COPD]]) where maintaining the hypoxic drive is essential to stimulate ventilation.
*   **Face mask:** (e.g., non-rebreathing masks) Allows patients to breathe pure $O_2$ or high concentrations of $O_2$. 
*   **Oxygen tent:** Places the patient's head or upper body in a "tent" that contains air fortified with $O_2$. 
*   **Mechanical ventilator:** Delivers controlled concentrations of oxygen via an endotracheal tube or tracheostomy tube in patients who are semiconscious, comatose, or in acute respiratory failure.

---

### EFFICACY OF OXYGEN THERAPY IN DIFFERENT TYPES OF HYPOXIA

The clinical value of inhaling 100% $O_2$ at normal atmospheric pressure (1 atm or 760 mmHg) depends entirely on the underlying mechanism of the hypoxia. 

| Type of Hypoxia | Primary Defect | Usefulness of Oxygen Therapy | Rationale |
| :--- | :--- | :--- | :--- |
| **[[Hypoxic Hypoxia]]** | Low arterial $PO_2$ (e.g., high altitude, hypoventilation, V/Q mismatch) | **Highly Useful (100%)** | Increases alveolar $PO_2$, rapidly replacing $N_2$ and providing a steep gradient for gas exchange. *(Note: Efficacy is blunted in right-to-left shunts because shunted blood completely bypasses ventilated [[alveoli]])*. |
| **[[Anemic Hypoxia]]** | Reduced oxygen-carrying capacity (e.g., severe hemorrhage, [[carbon monoxide poisoning]]) | **Moderately Useful (~70%)** | Hemoglobin is already fully saturated or unavailable. Therapy only marginally increases $O_2$ content by maximizing the amount of **dissolved oxygen** in the [[Blood\|blood plasma]]. |
| **[[Stagnant Hypoxia]] / Ischemic Hypoxia** | Decreased tissue blood flow (e.g., [[heart failure]], [[shock]]) | **Slightly Useful (<50%)** | The primary issue is impaired perfusion, not oxygenation. Adding $O_2$ slightly increases dissolved $O_2$ in the plasma, offering marginal benefit. |
| **[[Histotoxic Hypoxia]]** | Impaired cellular utilization of oxygen (e.g., [[cyanide poisoning]]) | **No Use (0%)** | The cells are poisoned (e.g., inhibited cytochrome oxidase) and cannot utilize the oxygen delivered to them, making external $O_2$ futile. |

**Mnemonic to remember O2 Therapy Efficacy:**
***H*igh *A*ltitudes *S*eldom *H*elp**
*   **H**ypoxic: Highly useful
*   **A**nemic: Average usefulness
*   **S**tagnant: Slightly useful
*   **H**istotoxic: Hopeless (no use)

---

### HYPERBARIC OXYGEN THERAPY (HBOT)

Hyperbaric oxygen therapy involves the inhalation of 100% pure $O_2$ at high barometric pressures (typically 2 to 3 atmospheres). 

*   **Mechanism:** Under normal conditions, only 0.3 mL of $O_2$ is transported in dissolved form per 100 mL of blood. By increasing the ambient pressure to 2–3 atm, the amount of dissolved $O_2$ in the plasma can rise dramatically (up to ~6 mL/dL). This dissolved $O_2$ alone is often sufficient for complete tissue oxygenation, independent of [[hemoglobin]].
*   **Major Clinical Indications:**
    *   Carbon monoxide poisoning (Accelerates the displacement of CO from hemoglobin).
    *   [[Decompression sickness]] / Caisson's disease.
    *   Arterial gas embolism.
    *   [[Clostridium Perfringens#Gas Gangrene|Gas gangrene]] (High $O_2$ is toxic to anaerobic bacteria like *Clostridium*).
    *   Infections Of Bone and slow-healing wounds (e.g., diabetic leg ulcers).
    *   Rescue of compromised skin grafts and [[flaps]].

> [!warning] Diagram Alert
> A flowchart demonstrating the mechanism of hyperbaric oxygen exponentially increasing dissolved plasma oxygen compared to hemoglobin-bound oxygen

---

### OXYGEN TOXICITY

While vital for life, 100% $O_2$ can become highly toxic when administered for prolonged periods (>8 hours) or at extremely high pressures. 

#### Mechanism of Toxicity
Toxicity is driven by the excessive generation of highly reactive oxygen free radicals, including the superoxide anion ($O_2^-$) and [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$). These [[reactive oxygen species]] (ROS) overwhelm the body's natural antioxidant enzymes (e.g., peroxidases, catalases, [[superoxide dismutase]]), leading to the oxidation of [[Lipid Chemistry\|polyunsaturated fatty acids]] and the destruction of critical cellular enzymes.

#### Systemic Manifestations
1.  **Respiratory System Effects:**
    *   Decreased synthesis of [[pulmonary surfactant]].
    *   Tracheobronchial irritation causing substernal distress, nasal congestion, sore throat, and coughing.
    *   Development of [[Hemodynamic Pulmonary Edema|pulmonary edema]] and [[atelectasis]].
2.  **Central Nervous System (CNS) Effects:**
    *   Symptoms occur much faster under hyperbaric conditions (e.g., within 30 minutes at 4 atm).
    *   Manifests as nausea, irritability, dizziness, muscle twitching, [[tinnitus]] (ringing in the ears), convulsions, and [[coma]].
3.  **Ophthalmic Effects (in premature infants):**
    *   Administration of high $O_2$ to premature neonates (often for [[respiratory distress syndrome]]) can lead to abnormal vascular tissue growth in the eye.
    *   This condition is known as retrolental fibroplasia or [[retinopathy of prematurity]], potentially causing visual defects or blindness.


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
