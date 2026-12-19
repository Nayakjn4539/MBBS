---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 620
---

# Protein S

**Overview**
Protein S is a vital plasma glycoprotein and a critical component of the body's anticoagulation system. Synthesized primarily in the liver, it serves as a non-enzymatic protein cofactor to regulate and inhibit the blood coagulation cascade. 

**Synthesis and Biochemical Properties**
*   **Vitamin K-Dependency:** Protein S requires [[Vitamin K]] for essential post-translational modifications.
*   **Gamma-Carboxylation:** The protein undergoes a vitamin K-dependent reaction that converts specific glutamate residues into gamma-carboxyglutamate residues (Gla residues). 
*   **Calcium Binding:** The Gla residues allow Protein S to chelate calcium ions ($Ca^{2+}$). This calcium binding is strictly required for the protein to anchor itself to negatively charged phospholipid membranes on the surfaces of [[platelets]] and [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
*   **Classification:** Unlike its partner [[Protein C]] (which acts as an [[Digestion of Proteins|endopeptidase]]), Protein S lacks intrinsic enzymatic activity and functions solely as a protein cofactor.

**Role in [[Hemostasis]] (Anticoagulation Phase)**
*   Protein S participates in the inhibition of both the [[Hemostasis#Intrinsic Pathway|intrinsic pathway]] and the [[Coagulation Cascade)|extrinsic pathway]] of the coagulation cascade.
*   It directly binds to and acts as a cofactor for Activated Protein C (APC).
*   By anchoring APC to the [[cell membrane]], Protein S significantly enhances APC's ability to cleave and inactivate procoagulant factors (specifically Factors Va and VIIIa).
*   Through this extrinsic pathway inhibition and intrinsic modulation, the APC-Protein S complex effectively halts the progression of thrombus formation and prevents excessive clotting.

> [!warning] Diagram Alert
> mechanism of action of protein s acting as a cofactor for activated protein c on the phospholipid membrane to inhibit blood coagulation

**Clinical Significance**
*   **Protein S Deficiency:** An inherited or acquired coagulation disorder that leads to a dangerous hypercoagulable state (thrombophilia).
*   Because the normal function of Protein S is to act as a "brake" on blood clotting, its absence results in unchecked blood coagulation.
*   Patients with this deficiency are at a highly increased risk for [[venous thromboembolism]] (VTE), which classically manifests as [[deep vein thrombosis]] (DVT) or [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (PE).

### Summary of Vitamin K-Dependent Proteins

| Protein / Factor | Primary Function | Classification |
| :--- | :--- | :--- |
| **[[Coagulation Cascade)\|Factor II]] (Prothrombin)** | Procoagulant | Zymogen |
| **Factor VII** | Procoagulant | Zymogen |
| **Factor IX** | Procoagulant | Zymogen |
| **Factor X** | Procoagulant | Zymogen |
| **Protein C** | Anticoagulant | Endopeptidase with Gla residues |
| **Protein S** | Anticoagulant | Protein cofactor with Gla residues |

> **Mnemonic for Vitamin K-Dependent Proteins:** 
> To easily remember the factors and proteins that require Vitamin K for gamma-carboxylation, think of the television station: **"1972 Channel S"**
> **1972** = Factors **1**0, **9**, **7**, and **2** 
> **Channel S** = Protein **C** and Protein **S**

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
