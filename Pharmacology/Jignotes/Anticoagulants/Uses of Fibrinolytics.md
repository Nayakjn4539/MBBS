---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 702
---

# Uses of Fibrinolytics

### General Principles of Fibrinolytic Therapy
Fibrinolytic drugs (also known as [[thrombolytics]]) are exclusively *therapeutic* rather than *prophylactic* agents. They are utilized in acute medical emergencies to lyse an already formed thrombus or blood clot in order to recanalize occluded [[blood vessels]]. They achieve this by activating the natural fibrinolytic system, converting inactive plasminogen into the active serine protease [[Fibrinolytics\|plasmin]], which systematically digests the [[Coagulation Cascade)|fibrin]] meshwork of the clot.

> [!warning] Diagram Alert
> flowchart showing the activation of plasminogen to plasmin by fibrinolytics and their respective sites of action in the coronary, cerebral, and pulmonary vasculature

### Major Clinical Uses

**1. [[Myocardial Infarction)|Acute Myocardial Infarction]] (AMI / STEMI)**
*   **Objective**: Rapid lysis of the coronary artery thrombus to restore blood flow, salvage the myocardium, and reduce mortality. 
*   **Administration**: Frequently administered via a specialized accelerated intravenous regimen. For example, [[Alteplase]] is given as a 15 mg IV bolus, followed by a continuous infusion. [[Reteplase]] can be administered as a double bolus injection separated by 30 minutes for acute ST elevation myocardial infarction.

**2. Acute Ischemic Stroke**
*   **Objective**: Dissolution of a cerebral thrombus or circulating embolus to restore cerebral perfusion and minimize the extent of [[infarction]].
*   **Crucial Prerequisite**: It is strictly required to rule out hemorrhagic stroke via neuroimaging before administration to prevent fatal cerebral bleeding.
*   **Administration**: Alteplase is the standard of care, typically dosed at 0.9 mg/kg given as an intravenous infusion over 60 minutes, with the first 10% administered as an initial bolus. 

**3. Pulmonary Embolism (PE)**
*   **Objective**: Rapid clot dissolution in the pulmonary arteries for patients presenting with massive or high-risk pulmonary embolism who exhibit severe hemodynamic instability or right ventricular dysfunction.
*   **Administration**: Alteplase is typically given as a 100 mg IV infusion over a 2-hour period. Reteplase also possesses indications for managing PE.

**4. [[Deep Vein Thrombosis]] (DVT)**
*   **Objective**: While standard anticoagulants prevent the propagation of venous clots, fibrinolytics are reserved for severe, massive cases of deep vein thrombosis (such as iliofemoral thrombosis). 
*   **Benefit**: Helps to quickly relieve severe symptoms and reduce the long-term risk of post-thrombotic syndrome or permanent valve damage. 

### Summary of Fibrinolytic Clinical Applications

| Clinical Condition | Primary Target | Representative Agents |
| :--- | :--- | :--- |
| **Acute Myocardial Infarction** | Coronary artery | Alteplase, Reteplase |
| **Acute Ischemic Stroke** | Cerebral arteries | Alteplase |
| **Pulmonary Embolism** | [[Pulmonary circulation]] | Alteplase, Reteplase |
| **Deep Vein Thrombosis** | Deep [[Duplex doppler ultrasound#Venous System\|venous system]] of the limbs | Alteplase |

### Mnemonic for Indications

To remember the primary uses of fibrinolytics, just think of the acronym **SPAM**:
*   **S** - **[[Stroke and Rheumatic Heart Disease|Stroke]]** (Acute Ischemic)
*   **P** - **Pulmonary Embolism**
*   **A** - **Acute Myocardial Infarction**
*   **M** - **Massive Deep Vein Thrombosis**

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
