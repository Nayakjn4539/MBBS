---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 720
---

# Uses of antiplatelet Drugs

### General Rationale for Antiplatelet Therapy
[[Antiplatelet drugs]] are the cornerstone of therapy for the prevention and management of arterial thrombosis. Because arterial thrombi are primarily composed of platelets, these agents are highly effective in mitigating arterial occlusion, whereas their role is secondary in venous thrombosis. They are critical in reducing morbidity and mortality associated with ischemic events.

### Major Clinical Indications

#### 1. Acute Coronary Syndrome (ACS)
Antiplatelet drugs are the primary pharmacological intervention for the spectrum of Acute Coronary Syndrome, which includes unstable angina (UA), Non-ST elevation myocardial infarction (NSTEMI), and ST elevation myocardial infarction (STEMI).
*   **Acute Management:** [[Aspirin#Aspirin|Aspirin]] in doses of 162 mg to 325 mg is administered immediately in patients with suspected or definite [[Myocardial Infarction)|myocardial infarction]] (MI). 
*   **Aspirin Intolerance:** If a patient is allergic to Aspirin, [[Clopidogrel]] (300 mg loading dose) is administered as the standard alternative.
*   **Dual Antiplatelet Therapy (DAPT):** The combination of multiple antiplatelet agents (e.g., Aspirin plus a P2Y12 receptor antagonist like Clopidogrel) is widely utilized for secondary and tertiary antithrombotic prevention in [[Cardiovascular Diseases|cardiovascular disease]]. 

#### 2. Secondary Prevention of Myocardial Infarction
Following an initial ischemic event, patients are routinely prescribed platelet inhibitors (such as Aspirin or Clopidogrel) on a long-term basis. This daily maintenance therapy is essential to prevent future attacks and reduce the risk of reinfarction. 

#### 3. Cerebrovascular Disease
Antiplatelet drugs are heavily utilized in the neurological setting for the prevention and treatment of thrombotic stroke and to prevent the recurrence of transient ischemic attacks (TIAs). 

#### 4. Percutaneous Coronary Intervention (PCI)
During catheterization procedures like Percutaneous Coronary Intervention (PCI) or stenting, potent intravenous antiplatelet drugs are required to prevent acute device thrombosis. 
*   Injectable Glycoprotein IIb/IIIa receptor antagonists (e.g., Abciximab, [[Eptifibatide]], and [[Tirofiban]]) are specifically indicated for patients undergoing PCI, as well as for the management of unstable angina and NSTEMI. 

#### 5. Peripheral Arterial Disease (PAD)
In patients suffering from Peripheral Arterial Disease, antiplatelet therapy is instituted to prevent major systemic thromboembolic events and maintain vascular patency.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step clinical decision pathway for prescribing different classes of antiplatelet drugs in acute vs. chronic cardiovascular scenarios

### Summary of Antiplatelet Drug Classes and Their Specific Uses

| Drug Class | Specific Agents | Primary Clinical Uses |
| :--- | :--- | :--- |
| **Cyclooxygenase Inhibitors** | Aspirin | Suspected/definite MI, secondary prevention of MI and stroke. |
| **P2Y12 Receptor Antagonists** (Irreversible) | Clopidogrel, [[Prasugrel]], [[Ticlopidine]] | Acute coronary syndromes, alternative to aspirin in allergy, stroke prevention. |
| **P2Y12 Receptor Antagonists** (Reversible) | [[Ticagrelor]], Cangrelor | Prevention of thromboembolism in ACS. |
| **Glycoprotein IIb/IIIa Inhibitors** | Abciximab, Eptifibatide, Tirofiban | Given IV during PCI, NSTEMI, and unstable angina. |
| **Phosphodiesterase Inhibitors** | [[Dipyridamole]] | Prevention of stroke and thromboembolism (often combined with other agents). |

### Fun Mnemonic to Remember the Uses of Antiplatelet Drugs

Remember the word **C-A-M-P-S** to recall the major indications for prescribing antiplatelets:
*   **C** - **Coronary syndromes** (Acute management of ACS)
*   **A** - **Angina** (Unstable angina)
*   **M** - **Myocardial Infarction** (Prophylaxis and immediate treatment)
*   **P** - **Percutaneous Coronary Intervention** (PCI) & **Peripheral Arterial Disease** (PAD)
*   **S** - **[[Stroke and Rheumatic Heart Disease|Stroke]]** (Prevention of thrombotic stroke and TIAs)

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
