---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 704
---

# Epsilon Amino-caproic Acid

### Epsilon Amino-caproic Acid (EACA)

**Overview and Classification**
Epsilon Amino-caproic Acid (EACA) is a potent antifibrinolytic agent used primarily to treat and prevent excessive bleeding. While it is often discussed alongside anticoagulants, its role is exactly the opposite: it acts as a hemostatic agent by promoting and preserving the integrity of a blood clot. 

> [!warning] Diagram Alert
> Flowchart illustrating the physiological fibrinolytic pathway and the exact site of inhibition by Epsilon Amino-caproic Acid (EACA) blocking the conversion of plasminogen to active plasmin

### Mechanism of Action
* **Inhibits [[Fibrinolysis]]:** EACA competitively binds to the lysine-binding sites on plasminogen.
* **Blocks Plasmin Formation:** By binding to these sites, it prevents plasminogen from binding to [[Coagulation Cascade)|fibrin]], thereby inhibiting its activation into plasmin (the active enzyme responsible for the breakdown of a thrombus). 
* **Clot Preservation:** The ultimate result is the stabilization and preservation of the fibrin clot, effectively reducing pathological or surgical hemorrhage.

### Pharmacokinetics (ADME)
* **Absorption:** It is absorbed rapidly and completely after oral administration.
* **Excretion:** EACA is eliminated predominantly via the kidneys. Approximately 50% of the drug is excreted unchanged in the urine within 12 hours.

### Clinical Indications
Epsilon Amino-caproic Acid is indicated in scenarios where there is excessive fibrinolysis leading to severe bleeding:
* **Prostatic Surgery:** Administered intravenously to reduce life-threatening postoperative bleeding.
* **Dental Extractions:** Used orally as a prophylactic or therapeutic agent to prevent bleeding after tooth extractions, especially in patients with [[hemophilia]].
* **Overdose of Fibrinolytic Drugs:** Acts as an antidote for life-threatening bleeding induced by thrombolytic agents (e.g., streptokinase, [[alteplase]]).

### Dosage and Administration
EACA is available in both oral and intravenous (IV) formulations.
* **Intravenous (IV) Dosage:**
  * *Loading Dose:* 4 to 5 g given over 1 hour.
  * *Maintenance Infusion:* 1 to 1.25 g/hr continuous infusion until the bleeding is adequately controlled.
* **Oral Dosage:**
  * 1 to 1.25 g/hr for up to 8 hours or until [[hemostasis]] is achieved.
* **Maximum Limit:** The total dose should not exceed 30 g in a 24-hour period.

### Adverse Effects and Complications
EACA is generally well-tolerated but can produce significant complications, particularly related to unwanted clotting and muscular toxicity.

| Body System | Adverse Effects | Clinical Notes |
| :--- | :--- | :--- |
| **Genitourinary** | Ureteral obstruction, [[Acute renal failure\|Renal failure]] | Excessive clot formation in the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract\|urinary tract]] can physically obstruct the [[ureters]], leading to secondary kidney damage. |
| **Musculoskeletal** | Myopathy, Muscle necrosis | A rare but well-documented complication; patients should be monitored for unexplained muscle pain or weakness. |
| **Cardiovascular** | Systemic thrombosis | General risk of unwanted systemic clotting (e.g., [[deep vein thrombosis]], [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]]). |

### Important Drug Interactions
* **Factor IX Complex / Prothrombin Complex Concentrates:** Concurrent use increases the risk of dangerous [[thrombosis]].
* **[[Estrogen]]-containing [[Oral Contraceptives]]:** May further increase the risk of a hypercoagulable state and thromboembolism.

### Mnemonic for EACA (Epsilon Amino-Caproic Acid)
**EACA**
* **E** - **Extractions** (Used orally in dental extractions for hemophilia patients)
* **A** - **Antifibrinolytic** (Main pharmacological classification)
* **C** - **Clot preserver** / **Carcinoma of prostate surgeries** (Used to stop bleeding after prostatic surgery)
* **A** - **Acute renal failure & Aches** (Side effects: ureteral obstruction causing renal failure, and myopathy causing muscle aches)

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
