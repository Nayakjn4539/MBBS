---
status: pending
tags: []
subject: Physiology
topic: Blood Coagulation
up: 475
---
# Anticoagulants

### Classification of Anticoagulants
Anticoagulants are specialized chemical substances used to prevent blood coagulation. They are broadly classified based on their application into two major categories: those used for **in vitro** purposes (blood collection, laboratory tests, and storage) and those used for **in vivo** purposes (anticoagulation therapy in patients).

#### 1. In Vitro Anticoagulants (For Blood Collection and Storage)
These agents are primarily used to prevent clotting in laboratory samples or banked blood, typically by removing or binding calcium ions ($Ca^{2+}$), which are essential for multiple steps in the coagulation cascade.

*   **[[Chelating agents]]**: Bind with [[calcium]] to prevent it from participating in the coagulation process. 
    *   **EDTA (Ethylenediaminetetraacetic acid)**
    *   **[[Sodium citrate]]**
*   **Oxalates**: Combine with calcium to form insoluble calcium salts.
*   **Sodium fluoride**: Used commonly in blood glucose estimation tubes.
*   **[[Heparin]]**: Can also be used in vitro (at a concentration of 10–20 IU per ml of blood). It is commonly utilized for the osmotic fragility test, blood gas determination, and pH assays, as well as during animal experiments.

#### 2. In Vivo Anticoagulants (Anticoagulation Therapy)
Administered to patients for the treatment or prophylaxis of [[thrombosis]] and intravascular clots. They are divided into injectable/intravenous and oral formulations.

**A. Intravenous/Subcutaneous Anticoagulants**
*   **Unfractionated Heparin**: A naturally occurring glycosaminoglycan.
    *   **Mechanism of Action**: Facilitates and significantly accelerates the action of antithrombin III. This complex neutralizes [[Direct Thrombin Inhibitors\|thrombin]] ([[Coagulation Cascade)|Factor IIa]]) and other activated clotting factors, preventing the conversion of [[fibrinogen]] into [[Coagulation Cascade)\|fibrin]].
    *   **Reversal Agent**: **Protamine**. It is a highly basic protein that forms an irreversible complex with the acidic heparin molecule, neutralizing its effects.
*   **Low-molecular-weight heparin (LMWH)**: Fragments produced from unfractionated heparin. They are increasingly used clinically because they have a longer half-life and produce a more predictable anticoagulant response.

**B. Oral Anticoagulants**
*   **[[Vitamin K antagonists]]**: Includes coumarin derivatives such as **Warfarin** and **Dicumarol**.
    *   **Mechanism of Action**: Inhibit the enzymes Vitamin K epoxide reductase and Vitamin K reductase. This prevents the formation of Vitamin KH2 (the active form of Vitamin K). 
    *   **Effect**: Blocks the $\gamma$-carboxylation of [[glutamic acid]] residues on specific [[clotting factors]], rendering them inactive.
*   **Inhibitors of factor Xa**: Target and inhibit activated Factor X.
*   **Inhibitors of thrombin**: Directly inhibit thrombin activity.

> **Mnemonic for Vitamin K-Dependent Factors:**
> Remember the year **"1972"** to recall the clotting factors requiring Vitamin K for synthesis:
> **1**0 = Factor X
> **9** = Factor IX
> **7** = Factor VII
> **2** = Factor II (Prothrombin)
> *(Note: [[Protein C]] and [[Protein S]] are also Vitamin K-dependent endogenous anticoagulants).*

> [!warning] Diagram Alert
> Flowchart illustrating the coagulation cascade highlighting the specific inhibition points of Heparin (via Antithrombin III on Thrombin/Factor Xa) and Warfarin (on factors II, VII, IX, X)

---

### Indications for Anticoagulation Therapy
Anticoagulation therapy is crucial for the management and prevention of various thrombotic diseases and hypercoagulable states. Common clinical indications include:
1.  Management of [[venous thromboembolism]] (e.g., [[deep vein thrombosis]], [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]).
2.  Placement and maintenance of mechanical heart valves (which carry a high risk of thromboembolism).
3.  Prevention of thromboembolism in patients with chronic nonrheumatic atrial fibrillation.
4.  Prophylaxis after attacks of cerebral ischemia or [[Stroke and Rheumatic Heart Disease|stroke]].
5.  Management of [[ischemic heart disease]] and [[Myocardial Infarction)|myocardial infarction]].
6.  Management of peripheral vascular diseases.
7.  Placement of central venous catheters.

---

### Summary of Major Anticoagulants and Mechanisms

| Anticoagulant Type | Examples | Primary Mechanism of Action | Route of Administration | Reversal Agent / Antidote |
| :--- | :--- | :--- | :--- | :--- |
| **Vitamin K Antagonists** | Warfarin, Dicumarol | Inhibits Vitamin K epoxide reductase, preventing $\gamma$-carboxylation of factors II, VII, IX, X, Protein C & S | Oral | [[Vitamin K]], [[Blood\|Fresh frozen plasma]] |
| **[[Indirect Thrombin Inhibitors]]** | Unfractionated Heparin | Potentiates antithrombin III to neutralize thrombin and Factor Xa | IV / Subcutaneous | Protamine sulfate |
| **Low-Molecular-Weight Heparin** | Enoxaparin, Dalteparin | Potentiates antithrombin III, greater specificity for inhibiting Factor Xa over thrombin | Subcutaneous | Partially reversed by Protamine sulfate |
| **Calcium Chelators** | EDTA, [[Citrate]], Oxalate | Binds and precipitates $Ca^{2+}$ (Factor IV), halting the entire cascade | In Vitro (Tubes/Blood Bags) | N/A (for lab use) |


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
