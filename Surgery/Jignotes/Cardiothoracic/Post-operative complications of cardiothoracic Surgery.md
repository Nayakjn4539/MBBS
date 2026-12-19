---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 210
---

### Post-operative Complications of Cardiothoracic Surgery

Post-operative complications in cardiothoracic surgery can be broadly categorized into those related to **cardiac surgery** (often associated with [[cardiopulmonary bypass]]), **thoracic/pulmonary resection**, and **oesophageal surgery**. These can further be divided into general systemic complications and procedure-specific local complications.

---

### 1. Complications of Cardiac Surgery & Cardiopulmonary Bypass (CPB)

Surgery involving cardiopulmonary bypass (CPB) induces a systemic inflammatory response and alters physiology, leading to specific complications.

#### **A. Systemic Effects of CPB**
> [!warning] Diagram Alert
> Flowchart showing the inflammatory cascade triggered by contact activation during CPB leading to coagulopathy and organ dysfunction

*   **Coagulopathy:** Bleeding due to platelet dysfunction and dilution of clotting factors.
*   **Systemic Organ Dysfunction:** Due to the inflammatory response (SIRS).
*   **Neurological Dysfunction:** ranging from subtle cognitive changes to **Stroke** (CVA) due to microembolisation (air or particulate matter).
*   **Renal Failure:** [[Acute kidney injury]] may occur due to hypoperfusion or embolism.
*   **Pulmonary Injury:** "Pump lung" or [[Acute Respiratory Distress Syndrome]] (ARDS).
*   **Gastrointestinal Complications:** Bowel ischemia, liver ischemia, or [[Acute Pancreatitis|pancreatitis]].

#### **B. Cardiac Specific Complications**
*   **Myocardial Depression:** Reduced contractility requiring inotropic support.
*   **Arrhythmias:**
    *   **[[Atrial Fibrillation]] (AF):** Occurs in 15–20% of patients; usually benign but may reflect underlying complications like anastomotic leak or ischaemia.
    *   **Heart Block:** May require permanent cardiac pacemaker implantation if conduction defects persist.
*   **Perioperative Myocardial Infarction (MI):** Diagnosis is difficult due to surgical trauma; serial [[troponin]] levels are required as ECG changes (ST elevation/LBBB) may be masked or non-specific.
*   **Cardiac Tamponade:** Accumulation of blood in the mediastinum compressing the heart.
    *   **Beck's Triad:** Hypotension, muffled heart sounds, distended neck veins.
    *   *Management:* Emergency re-exploration/sternotomy is indicated if drainage exceeds >200 cc/hr for 3 consecutive hours or if tamponade physiology develops.
*   **Postcardiotomy Syndrome:** (Similar to Dressler’s syndrome); an autoimmune inflammatory reaction involving the pericardium and pleura.

---

### 2. Complications of Pulmonary Resection (Lung Surgery)

These complications are specific to procedures like lobectomy or pneumonectomy.

| Complication | Pathophysiology & Features | Management |
| :--- | :--- | :--- |
| **[[Haemorrhage]]** | Bleeding from hilar vessels or chest wall, often due to dense adhesions or slipped ligatures. | Re-exploration if output >1.5L initially or >200ml/hr for 3 hours. |
| **Respiratory Infection** | Basal collapse and hypoxaemia are common, especially in ex-smokers. | Chest physiotherapy, antibiotics, sputum suction via [[bronchoscopy]]. |
| **Persistent Air Leak** | Air leak continuing beyond the expected period preventing lung expansion. | Prolonged chest drain; rarely requires re-thoracotomy to seal the leak. |
| **Bronchopleural Fistula** | Communication between the bronchial stump and pleural space. A serious complication leading to empyema. | Surgical closure, drainage of empyema. |
| **Empyema** | Infection of the pleural space, often following pneumonia or haemothorax. | Drainage (chest tube), antibiotics, decortication if organized . |

**> [!warning] Diagram Alert
> Illustration of a chest drain system with an underwater seal bottle demonstrating air leak bubbles**

---

### 3. Complications of Oesophageal Surgery

Esophagectomy is a major procedure with high morbidity.

*   **Anastomotic Leak:**
    *   A major cause of death.
    *   Leads to mediastinitis and sepsis.
    *   *Features:* Tachycardia, fever, chest pain, surgical empyema.
*   **Chylothorax:**
    *   Damage to the **thoracic duct** during dissection.
    *   Results in accumulation of lymph in the pleural cavity.
*   **Stricture Formation:**
    *   Narrowing at the anastomosis site causing dysphagia.
    *   *Management:* Endoscopic dilatation.
*   **Nerve Injury:**
    *   **Recurrent Laryngeal Nerve (RLN) Injury:** Causes hoarseness and ineffective cough, increasing aspiration risk.

---

### 4. General Post-Operative Complications

#### **Haemorrhage**
Classified by timing:
1.  **Primary:** Occurs during the operation.
2.  **Reactionary:** Occurs within 24–48 hours. usually due to slippage of a ligature or dislodgement of a clot when blood pressure normalizes (cessation of vasoconstriction).
3.  **Secondary:** Occurs 7–14 days post-op, usually due to **infection** eroding a vessel.

#### **Post-operative Fever (Timeline)**
*Mnemonic: The 5 W's (Wind, Water, Wound, Walk, Wonder drugs)*

| Post-op Day (POD) | Cause | Mechanism/Key Feature |
| :--- | :--- | :--- |
| **Day 1-2** | **[[Atelectasis]]** | Collapse of alveoli. M/C cause of early fever. |
| **Day 3** | **Superficial Thrombophlebitis** | IV line infection. |
| **Day 3** | **Urinary Tract Infection (UTI)** | M/C hospital-acquired infection (catheter related). |
| **Day 4-5** | **[[Surgical Site Infection]] (SSI)** | Wound infection. |
| **Day 5-6** | **[[Deep Vein Thrombosis]] (DVT)** | Venous stasis/hypercoagulability. |
| **Day 7+** | **Abscess/Collection** | Intra-abdominal or intrathoracic collections. |

#### **Wound Complications**
*   **Surgical Site Infection (SSI):** Can be superficial, deep, or organ/space. Risk factors include diabetes, obesity, and malnutrition.
*   **Wound Dehiscence (Burst Abdomen):** Separation of wound edges, typically around Day 6.
*   **Seroma:** Fluid accumulation beneath the flap.

#### **Thromboembolism**
*   **Deep Vein Thrombosis (DVT):** Calf vein thrombosis may propagate. Clinical diagnosis is unreliable; **Duplex Ultrasound** is the investigation of choice.
*   **Pulmonary Embolism (PE):**
    *   Can present as sudden cardiovascular collapse or dyspnea.
    *   **Diagnosis:** CT Pulmonary Angiogram (CTPA).
    *   **Management:** Anticoagulation (Heparin/LMWH) or thrombolysis in massive PE.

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
