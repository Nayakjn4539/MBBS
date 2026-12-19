---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 687
---

# Warfarin Sodium

**Mechanism of Action**
Warfarin is a widely used oral anticoagulant belonging to the class of [[vitamin K antagonists]]. It acts by competitively inhibiting the enzyme vitamin K epoxide reductase (VKORC1). This prevents the conversion of oxidized vitamin K epoxide into its active, reduced form. The reduced form of [[Vitamin K|vitamin K]] is an essential cofactor for the gamma-carboxylation of glutamyl residues. Consequently, warfarin halts the hepatic synthesis of biologically active vitamin K-dependent [[clotting factors]] (Factor II, VII, IX, and X) as well as the endogenous anticoagulant proteins, [[Protein C]] and [[Protein S]]. 

> [!warning] Diagram Alert
> flowchart showing the vitamin k cycle including vitamin k epoxide reductase inhibited by warfarin leading to decreased synthesis of active clotting factors ii vii ix x

**Pharmacokinetics & Pharmacogenomics**
*   **Absorption & Distribution:** Highly absorbed orally and exhibits extensive plasma protein binding, with >99% bound to [[albumin]].
*   **Metabolism:** Extensively metabolized in the liver by cytochrome P450 enzymes, predominantly the CYP2C9 isoenzyme.
*   **Onset of Action:** Warfarin has a delayed onset of action. It does not affect already circulating clotting factors. It takes 6 to 24 hours to affect the synthesis of new factors, and 3 to 5 days to reach its full therapeutic effect as the existing clotting factors are progressively degraded and cleared from the systemic circulation.
*   **Pharmacogenomics:** Genetic polymorphisms in the CYP2C9 gene (which affects metabolic clearance) and the VKORC1 gene (which affects target enzyme sensitivity) strongly influence individual dosing requirements and the risk of bleeding.

**Therapeutic Indications**
Warfarin is utilized for long-term anticoagulation therapy. It is usually initiated after a primary course of rapid-acting parenterals like [[heparin]], low-molecular-weight heparin, or fondaparinux.
*   Prophylaxis and treatment of [[deep vein thrombosis]] (DVT) and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (PE).
*   Prevention of [[Stroke and Rheumatic Heart Disease|stroke]] and systemic embolization in patients with [[atrial fibrillation]].
*   Prevention of thromboembolism in patients with [[Types of Porsthetic valves for heart#Prosthetic Heart Valves|prosthetic heart valves]] or ventricular assist devices.
*   Management of protein C and S deficiency and antiphospholipid syndrome.
*   Prevention of [[venous thromboembolism]] following orthopedic surgery.

**Monitoring Therapy**
The anticoagulant effect is routinely monitored using the [[Abnormalities of Coagulation|prothrombin time]] (PT) and standardized via the international normalized ratio (INR). The target therapeutic INR range varies based on the specific clinical indication but is generally kept between 2.0 and 3.0 for most conditions.

**Adverse Effects**
*   **Bleeding:** The most common and potentially fatal complication. 
*   **Skin necrosis:** A rare but severe complication that usually occurs early in therapy. It is caused by the rapid depletion of the short-lived anticoagulant Protein C before the longer-lived procoagulant factors fall, temporarily creating a paradoxical hypercoagulable state and microvascular [[thrombosis]].
*   **Purple toe syndrome:** A rare cutaneous complication characterized by painful, purplish discoloration of the toes.
*   **Teratogenicity:** Highly contraindicated in pregnancy. It easily crosses the placenta and can cause [[Vitamin K#Fetal Warfarin Syndrome|fetal warfarin syndrome]], characterized by mid-facial hypoplasia, stippled epiphyseal calcification, and central nervous system defects. 

**Toxicity Management & Reversal Agents**
In cases of warfarin overdose or severe bleeding:
1.  **Withhold Drug:** Immediately stop warfarin administration.
2.  **Specific Antidote:** Administer Vitamin K1 (phytonadione). This is the definitive antidote, though it takes 6 to 24 hours for the liver to synthesize and release new clotting factors.
3.  **Rapid Reversal:** For life-threatening hemorrhage requiring immediate correction, replenish ready-made clotting factors by infusing [[Blood|fresh frozen plasma]] (FFP) or a four-factor prothrombin complex concentrate.

**Important Drug Interactions**
Warfarin is notorious for significant drug interactions due to its high plasma protein binding and reliance on hepatic metabolism.

| Interaction Mechanism | Drugs Implicated | Clinical Effect |
| :--- | :--- | :--- |
| **Enzyme Induction** | [[Rifampicin]], [[Phenytoin]], [[Carbamazepine]], [[Phenobarbitone]], Chronic alcohol | Increases warfarin metabolism â†’ **Decreased anticoagulant effect** (Risk of thrombosis). |
| **Enzyme Inhibition** | [[Erythromycin]], [[Clarithromycin]], [[Cimetidine]], Amiodarone, [[Fluconazole]], [[Ketoconazole]], Acute alcohol | Decreases warfarin metabolism â†’ **Increased anticoagulant effect** (Risk of bleeding). |
| **Protein Binding Displacement** | [[Aspirin#Aspirin\|Aspirin]], [[Sulfonamides]], NSAIDs | Displaces warfarin from albumin â†’ **Increased free drug levels** (Risk of bleeding). |
| **Pharmacodynamic Synergy** | Aspirin, NSAIDs, SSRIs, SNRIs, Ginkgo biloba | Inhibits [[Platelets\|platelet aggregation]] or damages gastric mucosa â†’ **Increased bleeding risk**. |

**Mnemonic to remember Warfarin features: WARFARIN**
*   **W** - **W**eapons against platelets (Avoid NSAIDs, Aspirin - increase bleeding)
*   **A** - **A**bnormal bone/cartilage in fetus (Teratogenic: fetal warfarin syndrome)
*   **R** - **R**ifampin decreases effectiveness (enzyme inducer)
*   **F** - **F**resh Frozen Plasma (FFP) for rapid emergency reversal
*   **A** - **A**miodarone increases effectiveness (enzyme inhibitor)
*   **R** - **R**ed/Purple toes & Skin necrosis
*   **I** - **I**NR monitoring required
*   **N** - **N**inety-nine percent bound to albumin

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
