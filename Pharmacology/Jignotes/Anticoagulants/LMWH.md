---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 681
---

# LMWH

### Low Molecular Weight Heparins (LMWH)

**Definition & Chemistry**
*   Low Molecular Weight Heparins (LMWHs) are fragments of unfractionated heparin (UFH) produced by chemical or enzymatic depolymerization. 
*   They are widely used as anticoagulants for the prevention and treatment of various thrombotic disorders.

**Mechanism of Action**
*   Like UFH, LMWHs act by binding to antithrombin III to accelerate the inactivation of coagulation factors.
*   However, because of their shorter chain length, they possess a higher ratio of **anti-Factor Xa** to **anti-Factor IIa (thrombin)** activity. They strongly inhibit [[Coagulation Cascade)|Factor Xa]] but have much less effect on [[Direct Thrombin Inhibitors\|thrombin]]. 

**Examples of LMWHs**
*   **Enoxaparin**: Most commonly used (Administered 20-40 mg OD, s.c. for prophylaxis).
*   **Nadroparin**
*   **Dalteparin**
*   **Parnaparin**
*   **Ardeparin**
*   **Reviparin**

**Pharmacokinetics**
*   **Absorption**: Excellent bioavailability after subcutaneous injection (>90%).
*   **Distribution**: Well distributed, and the anticoagulant effect is more predictable than UFH.
*   **Half-life**: Longer half-life compared to UFH, allowing for convenient once or twice daily dosing.
*   **Excretion**: Predominantly cleared by the kidneys. Therefore, dose reduction or switching to UFH is required in patients with [[Acute renal failure|renal failure]].

**Advantages over Unfractionated Heparin (UFH)**
LMWHs have largely replaced UFH in clinical practice (except in specific situations) due to several advantages:
1.  **Predictable response**: Dosage is based on body weight, and routine laboratory monitoring (like activated partial thromboplastin time or aPTT) is generally not required.
2.  **Convenient administration**: Can be given by deep subcutaneous injection on an outpatient basis, avoiding the need for continuous intravenous infusion.
3.  **Longer duration of action**: Permits once or twice daily dosing.
4.  **Lower risk of heparin-induced thrombocytopenia (HIT)**.
5.  **Lower risk of [[osteoporosis]]** with long-term use.

**Disadvantages compared to UFH**
*   **Renal clearance**: Because they are renally excreted, LMWHs can accumulate in patients with kidney disease. UFH is preferred in these patients because its clearance is affected to a lesser extent by renal impairment.
*   **Incomplete reversal**: The effects of LMWHs are not fully reversed by **protamine sulfate** (the antidote for heparin overdose). UFH is preferred in major surgeries or high-risk cases because it can be rapidly and fully neutralized by protamine.
*   **Catheter thrombosis**: They are less effective than UFH in preventing catheter thrombosis.

**Therapeutic Indications**
*   **Prophylaxis of [[deep vein thrombosis]] (DVT) and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (PE)**: Used in high-risk patients undergoing surgery (e.g., orthopaedic surgeries like hip/knee replacement), stroke patients, or other immobilized individuals.
*   **Treatment of established deep vein thrombosis**.
*   **Unstable angina (UA) and [[Myocardial Infarction)|myocardial infarction]] (MI)**: Have largely replaced the continuous infusion of UFH in the management of acute coronary syndromes.
*   **Hemodialysis**: Used to maintain the patency of cannulae and shunts in dialysis patients.

> [!warning] Diagram Alert
> Flowchart comparing the mechanism of action, monitoring parameters, and clinical indications of UFH vs. LMWH

**Mnemonic to remember LMWH drugs**
**"END PAR"**
*   **E**noxaparin
*   **N**adroparin
*   **D**alteparin
*   **P**arnaparin
*   **A**rdeparin
*   **R**eviparin

**Summary Table: UFH vs. LMWH**

| Feature | Unfractionated Heparin (UFH) | Low Molecular Weight Heparins (LMWH) |
| :--- | :--- | :--- |
| **Target specificty** | Factor Xa and [[Coagulation Cascade)\|Factor IIa]] equally | More selective for Factor Xa |
| **Administration** | Mostly continuous IV | Deep SC injection |
| **Bioavailability (SC)** | Variable / Low | High (>90%) |
| **Half-life** | Short | Longer |
| **Laboratory monitoring** | Required (aPTT) | Not routinely required |
| **Clearance** | Hepatic / Reticuloendothelial | Renal (Caution in kidney disease) |
| **Reversal by Protamine** | Complete | Incomplete |
| **Risk of HIT** | Higher | Lower |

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
