---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 504
---
# Thrombotic Thrombocytopenic Purpura (TTP)
[[Thrombotic Thrombocytopenic Purpura]] (TTP) is a severe, life-threatening disorder belonging to the spectrum of microangiopathic hemolytic anemia (MAHA). It is characterized by the widespread formation of microthrombi within the microcirculation (arterioles, capillaries, and venules) throughout the body, leading to platelet consumption and mechanical shearing of red blood cells.

### Etiopathogenesis and Molecular Pathology
The fundamental defect in TTP lies in the coagulation system and endothelial interaction, specifically involving the enzyme ADAMTS-13.
* **The Defect:** TTP is caused by a genetic mutation or an acquired autoantibody against ADAMTS-13 (a disintegrin and metalloproteinase with a thrombospondin type 1 motif, member 13).
* **Mechanism:** 
  1. Normally, ADAMTS-13 is responsible for cleaving ultra-large multimers of [[Platelets|von Willebrand factor]] (vWF) into smaller, less active fragments.
  2. Deficiency of this enzyme leads to the accumulation of these ultra-large vWF multimers in the plasma.
  3. These abnormally large multimers tether to the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] and strongly promote [[Platelets\|platelet aggregation]] and adhesion.
  4. This results in the formation of platelet-rich hyaline microthrombi within small vessels.
  5. As red blood cells are forced through these partially occluded vessels, they undergo mechanical destruction, resulting in [[Pre-Hepatic Jaundice|intravascular hemolysis]].

> [!warning] Diagram Alert
> flowchart showing deficiency of ADAMTS-13 leading to accumulation of ultra-large vWF multimers, widespread platelet aggregation, microthrombi formation, and subsequent mechanical hemolysis (schistocytes) and systemic ischemia

### Clinical Features
The clinical presentation of TTP is classically described by a diagnostic pentad. 

**Mnemonic to remember the Classic Pentad:** **FAT RN**
* **F**ever
* **A**nemia (due to microangiopathic hemolytic anemia)
* **T**hrombocytopenia (presents as petechiae, [[Hemorrhagic Disorders|purpura]], or overt mucosal bleeding)
* **R**enal abnormalities (mild acute [[Acute renal failure|renal failure]]; much less severe than in HUS)
* **N**eurological abnormalities (transient neurologic deficits, altered mental status, or seizures. This is the *most common and prominent feature* in TTP).

*Note: [[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]] may also be palpable in some patients.*

### Laboratory Diagnosis
The diagnosis of TTP is confirmed through a combination of hematological and biochemical findings indicating both consumption of platelets and mechanical hemolysis.

#### 1. Hematological Findings
* **Complete Blood Count (CBC):** 
  * Severe [[Drug Induced Thrombocytopenia|thrombocytopenia]].
  * Moderate to severe [[Definition and Classification of Anemia|anemia]].
  * Leucocytosis, occasionally presenting with a leukaemoid reaction.
* **Peripheral Blood Smear:** 
  * The hallmark finding is the presence of schistocytes (fragmented red blood cells, helmet cells, and burr cells) caused by the physical slicing of RBCs by fibrin and platelet strands.
  * Marked anisocytosis and poikilocytosis.
* **Bone Marrow Examination:** Reveals normal or slightly increased megakaryocytes accompanied by mild myeloid hyperplasia (a compensatory response to peripheral platelet destruction).

#### 2. Biochemical Findings
* **Hemolysis Markers:** 
  * Increased indirect [[Bilirubin|serum bilirubin]] (unconjugated hyperbilirubinemia).
  * Markedly elevated serum [[lactate dehydrogenase]] (LDH).
  * Decreased serum haptoglobin.
  * Intermittent hemoglobinuria and hemosiderinuria.
* **Direct Antiglobulin Test (Coombs' test):** Negative (This is crucial to differentiate MAHA from autoimmune hemolytic anemia).
* **Coagulation Profile:** 
  * Prothrombin time (PT) and Activated partial thromboplastin time (aPTT) are **normal**.
  * Fibrin degradation products (FDP) and D-dimer levels are typically normal or only mildly elevated.

### Histopathology / Biopsy Findings
* **Preferred Sites:** Gingival, skin, or bone marrow biopsy.
* **Microscopy:** Demonstrates typical platelet-rich microthrombi occluding the lumens of arterioles, capillaries, and venules. 
* *Key distinguishing feature:* These thrombi are bland, meaning they are completely **unassociated** with any inflammatory changes or [[vasculitis]] in the vessel wall.

### Differential Diagnosis
TTP must be rapidly distinguished from other disorders causing systemic microthrombi, primarily [[Hemolytic Uremic Syndrome]] (HUS) and Disseminated Intravascular Coagulation (DIC).

| Feature | Thrombotic Thrombocytopenic Purpura (TTP) | Hemolytic Uremic Syndrome (HUS) | Disseminated Intravascular Coagulation (DIC) |
| :--- | :--- | :--- | :--- |
| **Primary Defect/Trigger** | ADAMTS-13 deficiency | Escherichia coli O157:H7 (Shiga-like toxin) | Obstetric complications, sepsis, Acute promyelocytic leukemia |
| **Primary Target Organ** | Brain (Neurological abnormalities) | Kidney (Renal failure) | Systemic (Multiple organ failure) |
| **Age Group Typically Affected** | Adults | Children (usually following bloody diarrhea) | Any age |
| **Coagulation Profile (PT/aPTT)** | Normal | Normal | Prolonged / Abnormal |
| **Peripheral Smear** | Schistocytes | Schistocytes | Schistocytes |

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
