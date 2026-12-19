---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 74
---

# Coagulation Cascade)

The coagulation cascade is the cornerstone of secondary hemostasis. It consists of a sequence of enzymatic reactions wherein inactive proenzymes (zymogens) are converted to active enzymes. This cascade resembles a "dance" where coagulation factors are passed sequentially, culminating in the formation of an insoluble, cross-linked [[Coagulation Cascade)|fibrin clot]] that stabilizes the primary platelet plug.

#### Principles of Coagulation
*   **Enzyme Cascade**: Each step involves an active enzyme, a specific substrate (proenzyme), and a cofactor.
*   **Assembly on Phospholipids**: These reactions typically occur on the surface of activated [[platelets]] or damaged [[Mechanisms maintining Fluidity of Blood|endothelial cells]], requiring platelet phospholipids (PL).
*   **Calcium Dependency**: [[Calcium|Calcium ions]] ($Ca^{2+}$) are strictly required for the assembly and activation of most complexes.

---

### Pathways of Coagulation

The cascade is traditionally divided into three pathways: the intrinsic pathway, the extrinsic pathway, and the common pathway. In vivo, the extrinsic pathway is the primary initiator of coagulation, while the intrinsic pathway serves as an amplification loop.

#### 1. Extrinsic Pathway (Tissue Factor Pathway)
This is the most physiologically relevant pathway for initiating coagulation following vascular injury.
*   **Initiator**: Triggered by the exposure of tissue factor (TF, also known as Factor III or thromboplastin) at the site of endothelial damage.
*   **Mechanism**: TF binds to and activates Factor VII.
*   **Action**: The TF-VIIa complex (in the presence of $Ca^{2+}$ and PL) directly activates Factor X into Factor Xa.

#### 2. Intrinsic Pathway (Contact Activation Pathway)
*   **Initiator**: Activated when blood comes into contact with negatively charged surfaces (e.g., subendothelial [[Alveolar-Capillary Membrane|collagen]] or glass in a laboratory setting).
*   **Mechanism**: 
    *   Factor XII (Hageman factor) is activated to Factor XIIa.
    *   Factor XIIa activates Factor XI to Factor XIa.
    *   Factor XIa activates Factor IX to Factor IXa.
    *   Factor IXa combines with its cofactor, Factor VIIIa (along with $Ca^{2+}$ and PL), to form a complex that activates Factor X into Factor Xa.
*   **Mnemonic**: *12 $\rightarrow$ 11 $\rightarrow$ 9 $\rightarrow$ 8* (counts down from 12, skipping 10, because 10 is the start of the common pathway).

#### 3. Common Pathway
Both the intrinsic and extrinsic pathways converge at the activation of Factor X.
*   **Prothrombinase Complex**: Formed by Factor Xa, cofactor Factor Va, $Ca^{2+}$, and PL.
*   **Thrombin Generation**: The prothrombinase complex converts prothrombin (Factor II) into the highly active enzyme [[Direct Thrombin Inhibitors|thrombin]] (Factor IIa).
*   **Fibrin Formation**: Thrombin cleaves soluble [[fibrinogen]] (Factor I) into insoluble fibrin (Factor Ia) monomers.
*   **Clot Stabilization**: Thrombin also activates Factor XIII into Factor XIIIa (a transglutaminase), which covalently cross-links the fibrin monomers to form a stable, solid fibrin clot.

---

### Coagulation Cascade Flowchart

> [!warning] Diagram Alert
> Detailed diagram of the intrinsic, extrinsic, and common pathways of the coagulation cascade including cofactors and calcium

```mermaid
graph TD
    %% Intrinsic Pathway
    subgraph Intrinsic Pathway
        XII([Factor XII]) -->|Contact with collagen| XIIa([Factor XIIa])
        XIIa --> XI([Factor XI])
        XI --> XIa([Factor XIa])
        XIa --> IX([Factor IX])
        IX --> IXa([Factor IXa])
    end

    %% Extrinsic Pathway
    subgraph Extrinsic Pathway
        TF([Tissue Factor / Factor III]) --> VII([Factor VII])
        VII --> VIIa([Factor VIIa])
    end

    %% Convergence
    IXa -->| + Factor VIIIa + Ca2+ + PL| X([Factor X])
    TF & VIIa -->| + Ca2+ + PL| X

    %% Common Pathway
    subgraph Common Pathway
        X --> Xa([Factor Xa])
        Xa -->| + Factor Va + Ca2+ + PL <br> Prothrombinase Complex| II([Prothrombin / Factor II])
        II --> IIa([Thrombin / Factor IIa])
        IIa --> I([Fibrinogen / Factor I])
        I --> Ia([Fibrin / Factor Ia])
        Ia --> XIIIa([Factor XIIIa])
        XIIIa --> Clot([Cross-linked Fibrin Clot])
        IIa -.->|Activates| XIIIa
    end
    
    classDef pathway fill:#f9f9f9,stroke:#333,stroke-width:2px;
    class Intrinsic,Extrinsic,Common pathway;
```

---

### Endogenous Regulation of Coagulation

To prevent uncontrolled, widespread thrombosis (as seen in disseminated intravascular coagulation), the body utilizes a robust system of natural anticoagulants.

| Inhibitor System | Mechanism of Action | Clinical Significance |
| :--- | :--- | :--- |
| **Antithrombin III** | Serine protease inhibitor; directly inactivates thrombin (IIa), IXa, Xa, XIa, and XIIa. | Activity is massively amplified by endogenous and therapeutic [[heparin]]. |
| **[[Protein C]]** and **[[Protein S]]** | Vitamin K-dependent proteins. Activated Protein C (APC), assisted by cofactor Protein S, cleaves and inactivates cofactors **Va** and **VIIIa**. | Deficiencies lead to hypercoagulable states (e.g., Factor V Leiden involves resistance to Protein C). |
| **Tissue Factor Pathway Inhibitor** (TFPI) | Secreted by endothelium; directly inactivates the TF-VIIa complex and Factor Xa. | Key physiological inhibitor blocking the extrinsic pathway shortly after its initiation. |

#### Role of Vitamin K
[[Vitamin K]] is an essential cofactor required for the hepatic $\gamma$-carboxylation of specific coagulation factors, allowing them to bind $Ca^{2+}$ and attach to phospholipid surfaces.
*   **Vitamin K-Dependent Factors**: II, VII, IX, X, Protein C, and Protein S.
*   **Mnemonic**: **1972** (*10, 9, 7, 2*).
*   **Pharmacology**: Warfarin (Coumadin) acts as an anticoagulant by inhibiting vitamin K epoxide reductase, preventing the $\gamma$-carboxylation of these factors.

---

### The Fibrinolytic System

Once vascular healing is complete, the clot must be dissolved to restore normal blood flow. This process is called [[fibrinolysis]].
1.  **Activation**: Endothelial cells secrete tissue plasminogen activator (tPA).
2.  **Plasmin Generation**: tPA converts circulating plasminogen into the active protease [[Fibrinolytics|plasmin]].
3.  **Clot Lysis**: Plasmin enzymatically degrades the cross-linked fibrin mesh into fibrin degradation products (FDPs).
4.  **Clinical Marker**: The most notable FDP is the D-dimer, which serves as a highly sensitive blood test for the presence of active thrombosis and fibrinolysis (e.g., in [[deep vein thrombosis]] or [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]).

---

### Laboratory Evaluation of the Coagulation Cascade

Clinical assessment of secondary hemostasis relies on targeted blood tests that evaluate specific pathways:

*   **[[Abnormalities of Coagulation|Prothrombin Time]] (PT)**: 
    *   Tests the **Extrinsic** and **Common** pathways (Factors VII, X, V, II, I).
    *   Used to monitor warfarin therapy.
    *   Standardized clinically using the International Normalized Ratio (INR).
*   **[[Activated Partial Thromboplastin Time|Activated Partial Thromboplastin Time]] (aPTT)**:
    *   Tests the **Intrinsic** and **Common** pathways (Factors XII, XI, IX, VIII, X, V, II, I).
    *   Used to monitor heparin therapy.
    *   Prolonged in [[hemophilia A]] (Factor VIII deficiency) and [[hemophilia B]] (Factor IX deficiency).
*   **Thrombin Time (TT)**:
    *   Evaluates the final step of the common pathway (conversion of fibrinogen to fibrin).
    *   Prolonged in the presence of heparin, hypofibrinogenemia, or dysfibrinogenemia.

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
