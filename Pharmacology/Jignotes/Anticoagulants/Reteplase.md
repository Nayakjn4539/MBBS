---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 700
---

# Reteplase

**Reteplase** is a potent fibrinolytic drug (often categorized under the broader umbrella of clot-managing medications alongside thrombolytic drugs and anticoagulants) used to actively lyse an existing thrombus to recanalize occluded [[blood vessels]]. 

#### Chemistry and Mechanism of Action
*   **Structure:** It is a nonglycosylated deletion mutant of recombinant tissue plasminogen activator (rt.PA). It is produced via recombinant technology in which specific [[amino acids]] normally present in the native t-PA are intentionally missing.
*   **Mechanism of Action:** It functions by activating the endogenous fibrinolytic system. It acts therapeutically to convert plasminogen into [[Fibrinolytics\|plasmin]], which is the active serine protease responsible for digesting the [[Coagulation Cascade)|fibrin]] meshwork of a clot.
*   **Selectivity:** Because of its specific structural deletions, it is somewhat less selective for fibrin bound plasminogen when compared to the native t-PA.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of reteplase converting plasminogen into plasmin leading to fibrin clot lysis

#### Pharmacokinetics
*   **Duration of Action:** The molecular modifications render it a longer-acting agent than native t-PA.
*   **Half-life:** It features an effective plasma half-life of 13 to 16 minutes.
*   **Clearance:** The drug undergoes clearance from the systemic circulation via both the liver and the kidneys.

#### Clinical Indications
Reteplase is utilized primarily as an acute therapeutic intervention in life-threatening thrombotic emergencies. Its major indications include:
1.  ST-segment elevation myocardial infarction (STEMI).
2.  [[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]] (PE).

#### Dosage and Administration
The extended duration of action of this drug permits a simplified and highly convenient dosing schedule, eliminating the need for continuous intravenous infusions. 

| Route of Administration | Dosage Regimen | Special Considerations |
| :--- | :--- | :--- |
| Intravenous injection | Double bolus i.v. administration of 18 mg (10 U) over 2 minutes each, administered exactly 30 minutes apart | Dose adjustment is mandatory in patients with liver damage or kidney damage |

*Note: A common commercial preparation is available under the brand name RETELEX, supplied as an 18 mg (10 U) per vial injection kit.*

#### Mnemonic
To easily remember the administration protocol and key characteristics of Reteplase, think of **RE-teplase = RE-peat**:
*   **R**ecombinant deletion mutant of t-PA
*   **E**ffective half-life is 13-16 mins
*   **P**lasminogen to plasmin conversion
*   **E**liminated by both liver and kidney
*   **A**cute STEMI and PE indication
*   **T**wo boluses, given Thirty minutes apart

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
