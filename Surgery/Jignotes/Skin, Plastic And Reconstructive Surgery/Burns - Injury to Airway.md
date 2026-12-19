---
status: pending
tags: []
subject: Surgery
topic: Skin, Plastic And Reconstructive Surgery
up: 68
---

# Burns - Injury to Airway

Airway management is the primary priority in the assessment of a burn patient (ABCDE protocol). Inhalation injury significantly increases mortality in burn victims. Damage can occur via direct thermal injury, chemical irritation from smoke, or systemic toxicity.

### Pathophysiology and Classification

The injury to the respiratory system in burns is classified based on the anatomical level and mechanism of injury.

| Type | Level | Mechanism | Clinical Consequence |
| :--- | :--- | :--- | :--- |
| **Supraglottic Injury** | Upper airway (Nose to Glottis) | Direct **Thermal Injury** (Heat) | Mucosal edema causing rapid Upper airway obstruction. |
| **Infraglottic Injury** | Lower airway (Trachea to Alveoli) | **Chemical Irritation** from smoke/combustion products | Ciliary dysfunction, mucosal necrosis, surfactant loss, Bronchospasm. |
| **Systemic Toxicity** | Cellular level | Inhalation of toxins (CO, Cyanide) | Cellular hypoxia, metabolic acidosis. |

> **Note:** Direct thermal injury rarely extends below the Vocal cords because the glottis closes reflexively and the upper airway efficiently exchanges heat. Lower airway damage is usually chemical (smoke).

---

### Clinical Indicators of Inhalation Injury

Suspicion should be high in any patient with a history of being trapped in a closed space.

**History**
*   Being trapped in a closed room/space with smoke.
*   History of loss of consciousness.
*   Exposure to high-tension electrical burns or concentrated hydrofluoric acid.

**Physical Signs (The "Red Flags")**
*   **Singed nasal hairs** (Most significant sign).
*   **Carbonaceous deposits** (Soot) in the oropharynx or sputum.
*   Burns on the palate or nasal mucosa.
*   Deep burns involving the face, mouth, and neck.
*   **Hoarseness of voice** or change in voice quality.
*   Stridor (A late and ominous sign of Laryngeal edema).
*   Respiratory distress (Tachypnea, Dyspnea).
*   Altered sensorium/confusion (Suggests [[Hypoxia]] or [[Carbon monoxide poisoning]]).

> [!warning] Diagram Alert
> diagram showing the face of a burn patient highlighting singed nasal hairs, soot in mouth, and burns around the lips

---

### Phases of Airway Injury

The clinical course of airway injury typically follows three phases.

**1. Acute Pulmonary Insufficiency (Immediate - 24 hours)**
*   Caused by reflex bronchospasm and airway edema.
*   Results in Hypoxia.

**2. Pulmonary Edema (24 - 48 hours)**
*   Pathology resembles [[Respiratory distress syndrome|ARDS]] (Acute Respiratory Distress Syndrome).
*   Occurs due to epithelial injury and inflammatory response.
*   Features: Bilateral lung infiltrates on X-ray, worsening hypoxia.

**3. Bronchopneumonia (Late: > 3 days)**
*   Secondary bacterial infection due to loss of protective ciliary function and immunosuppression.
*   **Causative Organisms:**
    *   *Early:* [[Staphylococcus aureus]].
    *   *Late (>3 days):* Gram-negative bacteria (e.g., *[[Pseudomonas aeruginosa]]*).

---

### Management of Airway and Breathing

#### 1. Immediate Airway Control
The airway is at risk of rapid occlusion due to edema. The swelling typically peaks between **4 and 24 hours**.

*   **Prophylactic Intubation:**
    *   Do not wait for stridor or respiratory distress (these are late signs and intubation may become impossible).
    *   **Indication:** Any patient with deep facial burns, singed nasal hairs, or hoarseness should be intubated early before edema sets in.
    *   Secure the Endotracheal tube firmly (often difficult due to facial burns).
    *   If intubation is delayed and edema obstructs the view, a surgical airway ([[Cricothyroidotomy]] or [[Tracheostomy]]) may be required immediately.

#### 2. Management of Mechanical Restriction (Escharotomy)
Full-thickness burns (eschar) on the chest wall can become rigid and leather-like, restricting chest expansion and ventilation.

*   **Pathophysiology:** Circumferential eschar prevents chest excursion $\rightarrow$ Respiratory acidosis, High inspiratory pressures on ventilator.
*   **Treatment:** [[Burns - treatment#Escharotomy|Escharotomy]].
*   **Technique:**
    *   Incision made through the burnt skin (eschar) down to subcutaneous fat/muscle to release tension.
    *   Usually performed in the anterior axillary lines and transverse incisions (Creating a breastplate appearance).
    *   Can be done at the bedside; usually painless in full-thickness burns as nerve endings are destroyed.

> [!warning] Diagram Alert
> diagram of the chest wall showing the lines of incision for escharotomy - mid-axillary lines and transverse connection

#### 3. Management of Carbon Monoxide (CO) Poisoning
CO has an affinity for hemoglobin 240 times greater than oxygen, causing a left shift in the dissociation curve (impairing oxygen release to tissues).

*   **Clinical Features:** Confusion, cherry-red skin (rare), headache, coma.
*   **Diagnosis:** Pulse oximetry is **unreliable** (reads Carboxyhemoglobin as Oxyhemoglobin, giving falsely high readings). Arterial Blood Gas (ABG) with Co-oximetry is needed.
*   **Treatment:**
    *   Administer **100% Oxygen** via non-rebreather mask or ET tube.
    *   Hyperbaric oxygen may be considered in severe cases (though logistical challenges with burn care often preclude this).

---

### Summary of Management Protocol

| Component | Action | Reason |
| :--- | :--- | :--- |
| **Airway** | **Early Intubation** | Prevent complete obstruction from rapid laryngeal edema. |
| **Breathing** | **100% Oxygen** | Washout Carbon Monoxide (half-life reduces from 4 hours to 40 mins). |
| **Restriction** | **Escharotomy** | Relieve mechanical restriction of the chest wall. |
| **Circulation** | **Fluid Resuscitation** | Parkland formula; Monitor urine output. Note: Inhalation injury increases fluid requirements. |
| **Infection** | **Antibiotics** | Treat pneumonia based on culture (Staph/Pseudomonas); Prophylactic antibiotics generally avoided. |

### Mnemonic for Indications of Early Intubation
**"SCORCH"**
*   **S**wallowing difficulty
*   **C**arbonaceous sputum
*   **O**ral/Facial burns (Deep)
*   **R**espiratory distress/Stridor
*   **C**onsciousness altered
*   **H**oarseness of voice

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
