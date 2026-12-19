---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 690
---

# Bishydroxycoumarin

*Note: Specific pharmacological details regarding Bishydroxycoumarin are derived from external medical knowledge, as the provided sources do not explicitly cover this individual agent. However, the general principles, adverse effects, and toxicity management of coumarin anticoagulants are directly supported by the provided text. Please verify the external information independently.*

### **Bishydroxycoumarin (Dicoumarol)**

Bishydroxycoumarin, widely known as Dicoumarol, is a naturally occurring anticoagulant and the prototype of the coumarin class of drugs. It functions as a Vitamin K antagonist. Due to its erratic pharmacokinetic profile, it has largely been replaced in modern clinical practice by newer agents like Warfarin and [[Acenocoumarol]], which are considered more suitable and better tolerated.

#### **Mechanism of Action**
*   **Target:** Acts as a competitive inhibitor of the enzyme Vitamin K epoxide reductase (VKORC1).
*   **Process:** Prevents the regeneration of the active, reduced form of [[Vitamin K]] (hydroquinone). 
*   **Effect:** Inhibits the $\gamma$-carboxylation of glutamate residues on Vitamin K-dependent coagulation factors, rendering them biologically inactive.
*   **Affected Entities:** Decreases the synthesis of active [[Coagulation Cascade)|Factor II]] (Prothrombin), Factor VII, Factor IX, and Factor X, as well as the endogenous anticoagulant proteins [[Protein C]] and [[Protein S]].

> **Mnemonic for Vitamin K-Dependent Factors:**
> **"1972"** 
> *   **10** (Factor X)
> *   **9** (Factor IX)
> *   **7** (Factor VII)
> *   **2** (Factor II)

> [!warning] Diagram Alert
> Flowchart illustrating the Vitamin K cycle, showing the blockade of Vitamin K epoxide reductase by Bishydroxycoumarin, and the subsequent inhibition of Factors II, VII, IX, and X synthesis in the liver.

#### **Pharmacokinetics**
*   **Absorption:** Slow, incomplete, and highly erratic from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (the primary reason it fell out of clinical favor).
*   **Onset of Action:** Delayed. It takes several days to achieve a full anticoagulant effect because it only prevents the synthesis of *new* [[clotting factors]]; existing circulating factors must first naturally deplete.
*   **Metabolism:** Primarily undergoes hepatic metabolism.

#### **Clinical Use & Therapeutic Monitoring**
*   **Historical Use:** Prophylaxis and treatment of venous thrombosis, [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]], and thromboembolic complications associated with [[atrial fibrillation]].
*   **Dose Regulation:** The dose of any Vitamin K antagonist must be heavily individualized to achieve a therapeutic effect without unduly increasing the chances of bleeding.
*   **Monitoring:** Therapy is strictly guided by repeated measurement of [[Abnormalities of Coagulation|prothrombin time]] (PT), which is standardized using the International Normalized Ratio (INR). 

### **Adverse Effects**
1.  **Bleeding:** The most common, dose-dependent, and potentially life-threatening side effect.
2.  **Cutaneous necrosis:** A rare but severe complication that can occur with any coumarin anticoagulant. It typically occurs within the first few days of therapy due to the rapid, early depletion of the short-lived natural anticoagulant Protein C, creating a transient hypercoagulable state.
3.  **Teratogenicity:** Coumarin anticoagulants cross the placenta and can cause fatal hemorrhaging and severe congenital malformations (e.g., [[Vitamin K#Fetal Warfarin Syndrome|fetal warfarin syndrome]]). 

### **Management of Toxicity / Overdose**
If a patient develops severe bleeding or dangerous supratherapeutic INR levels while on a coumarin anticoagulant, specific steps must be taken:
*   **Stop Medication:** Immediately halt the administration of the drug.
*   **Specific Antidote:** Administer Vitamin K1 (phytonadione), which serves as the specific antidote. *Note:* It takes 6–24 hours for the new clotting factors to be resynthesized and released into the blood after Vitamin K administration.
*   **Immediate Reversal (Emergency):** If immediate correction is required due to active hemorrhage, the patient must be given ready-made clotting factors and replenishment for lost blood. This is achieved by administering [[Blood|fresh frozen plasma]] (FFP) or prothrombin complex concentrate (PCC).

### **Comparison of Coumarin Anticoagulants**

| Feature | Bishydroxycoumarin (Dicoumarol) | Warfarin | Acenocoumarol |
| :--- | :--- | :--- | :--- |
| **Clinical Status** | Largely obsolete | Standard of care | Commonly used alternative |
| **GI Absorption** | Slow and erratic | Rapid and complete | Rapid and complete |
| **Tolerance** | Poor | Better tolerated | Better tolerated |
| **Antidote** | Vitamin K1 | Vitamin K1 | Vitamin K1 |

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
