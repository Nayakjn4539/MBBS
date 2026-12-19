---
status: pending
tags: []
subject: Surgery
topic: Preoperative Care
up: 33
---
# Day Surgery

### Definition
Day Surgery, also known as **ambulatory surgery**, is defined as the admission of selected patients to the hospital for a planned surgical procedure, returning home on the same day.
*   **True Day Surgery:** Patients requiring full operating theatre facilities and/or General Anaesthesia (or sedation) who are discharged on the same calendar day.
*   **Exclusion:** Surgery requiring a 23-hour stay or an overnight stay is **not** classified as day surgery.

### Benefits of Day Surgery
*   **For the Patient:** Reduced disruption to daily life, less psychological stress, reduced risk of Hospital-Acquired Infections, and early mobilization.
*   **For the System:** Cost-effective, efficient use of resources, and shorter waiting lists.

### Selection Criteria
Success depends on careful patient selection based on social, medical, and surgical factors.

#### 1. Social Criteria
A patient is eligible only if **all** the following are met:
*   **Responsible Adult:** Must be available to escort the patient home and stay with them for the first 24 hours.
*   **Home Conditions:** Suitable environment with access to a telephone.
*   **Transport:** The journey home should generally be less than 1 hour.
*   **Compliance:** Patient must be able to understand instructions and comply with preoperative and postoperative care.

#### 2. Medical Criteria
This involves assessing the patient's fitness for anaesthesia and the specific procedure.

| Parameter | Criteria for Eligibility | Notes |
| :--- | :--- | :--- |
| **ASA physical status classification system** | **ASA 1 & 2:** Eligible for stand-alone units.<br>**ASA 3:** Eligible for **integrated** day care centres (attached to a main hospital). | Stable comorbidities are acceptable. |
| **Body Mass Index (BMI)** | **< 40 kg/m²:** For surface procedures.<br>**< 35–38 kg/m²:** For laparoscopic procedures. | Obese patients have higher airway risks. |
| **[[Blood Pressure]]** | **< 180 / 100 mmHg** | Uncontrolled hypertension is a contraindication. |
| **[[Diabetes Mellitus]]** | **HbA1c < 8.5%** | Patients should skip morning dose of Oral Hypoglycaemic Agents. |
| **[[Epilepsy]]** | Well-controlled | |
| **Age** | Extremities of age (neonates, very elderly) require careful assessment but are not absolute contraindications if biological fitness is adequate. | |

#### 3. Surgical Criteria
Procedures suitable for day surgery should have:
*   **Minimal Risk of Hemorrhage:** Low risk of major bleeding requiring transfusion.
*   **Manageable Pain:** Postoperative pain controllable with oral [[Teratology and prescribing in pregnancy#Analgesics|Analgesics]].
*   **Rapid Recovery:** The procedure should allow rapid return of drinking and mobility.
*   **Examples:** Inguinal Hernia Repair, Laparoscopic Cholecystectomy, Cataract Surgery, Varicose Vein surgery, [[Anal Fissure]]/Hemorrhoid surgery.

---

### Preoperative Preparation
*   **Assessment:** Usually nurse-led to identify risk factors and optimize comorbidities (e.g., blood pressure control).
*   **Education:** Written and verbal instructions regarding fasting, transport, and postoperative care.
*   **Investigations:** Kept to a minimum based on age and comorbidity (e.g., ECG not routine for healthy young patients).

### Anaesthetic Management
The goal is rapid onset and rapid offset (recovery) with minimal side effects (specifically nausea).

*   **Technique:**
    *   **Total Intravenous Anaesthesia (TIVA):** Use of **[[Propofol]]** is preferred as it significantly reduces the risk of Postoperative Nausea and Vomiting (PONV) and ensures rapid recovery.
    *   **Airway:** Use of Laryngeal Mask Airway (LMA) is preferred over endotracheal intubation where safe.
    *   **Regional/Local:** Use of short-acting spinal anaesthesia or regional nerve blocks (e.g., **Bupivacaine** infiltration) to provide excellent postoperative analgesia.
*   **Analgesia:**
    *   **Multimodal approach:** [[Paracetamol]] + NSAIDs (if not contraindicated).
    *   **Avoid Long-acting Opioids:** Intravenous [[Morphine]] is discouraged as it delays recovery due to sedation and nausea.
*   **Antiemetics:** Prophylactic administration to prevent PONV is crucial (e.g., Ondansetron, Dexamethasone).

### Surgical Technique
*   **Technique:** Standard surgical technique is used; "day surgery" does not imply a "lesser" operation.
*   **Drains:** Generally avoided. If used, clear plans for removal must be in place.
*   **Minimally Invasive Surgery:** Laparoscopic approaches are favored for faster recovery.

---

### Postoperative Care & Discharge
Patients are moved to the recovery area (Phase 1) and then to the step-down unit (Phase 2).

#### Discharge Criteria (e.g., PADSS or ERAS protocols)
A patient is considered "Street Ready" if:
1.  **Vitals:** Stable for at least 1 hour.
2.  **Orientation:** Fully oriented to time, place, and person.
3.  **Mobility:** Able to dress and walk (with assistance if necessary).
4.  **[[Anaesthesia and Pain Relief#Pain Management|Pain Management]]:** Pain is controlled with oral analgesics supplied on discharge.
5.  **Nausea:** Minimal or no nausea/vomiting.
6.  **Surgical Site:** No bleeding or excessive ooze.
7.  **Voiding:** Essential after spinal anaesthesia or pelvic/hernia surgery, but not mandatory for all peripheral surgeries.

> [!warning] Diagram Alert
> Flowchart showing the Day Surgery Pathway: GP Referral -> Pre-assessment Clinic -> Admission -> Surgery -> Phase 1 Recovery -> Phase 2 Recovery -> Discharge Home

### Complications
Despite careful selection, complications can occur:
1.  **Postoperative Nausea and Vomiting (PONV):** The **most common** complication in day surgery. Risk is assessed using the **Apfel Score**.
2.  **Hemorrhage:** The **most common** complication requiring **readmission** to the hospital.
3.  **Pain:** Inadequate pain control is a common cause of delayed discharge.
4.  **Dizziness/Drowsiness.**

### Summary of Differences: Day Care vs Inpatient
| Feature | Day Surgery | Inpatient Surgery |
| :--- | :--- | :--- |
| **Stay** | < 24 hours (Same day discharge) | > 24 hours |
| **Complexity** | Low to Moderate | Moderate to High |
| **Patient Health** | ASA 1, 2 (mostly), stable 3 | ASA 1-4 |
| **Analgesia** | Oral/Local/Regional dominant | IV/Epidural/PCA often used |
| **Cost** | Lower | Higher |

---
**Mnemonic for Discharge Criteria: STABLE**
*   **S**table vitals
*   **T**olerating oral fluids
*   **A**ble to walk/mobilize
*   **B**leeding controlled
*   **L**ucid (Oriented)
*   **E**limination (Voiding, if required)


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
