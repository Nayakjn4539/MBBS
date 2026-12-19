---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 686
---

# Vitamin k antagonists

### Vitamin K Antagonists (VKAs)

**Overview**
Vitamin K antagonists are a class of oral anticoagulants primarily used for the long-term prevention and treatment of [[Puerperal Emergencies#Thromboembolic Disorders|thromboembolic disorders]]. 
*   **Prototype Drug:** Warfarin
*   **Other Examples:** [[Acenocoumarol]], Dicumarol

**Mechanism of Action**
*   VKAs act by competitively inhibiting the enzyme **Vitamin K epoxide reductase** (**VKOR**).
*   This enzyme is normally responsible for converting oxidized Vitamin K epoxide back into its active, reduced form (Vitamin K hydroquinone).
*   Active [[Vitamin K]] is an essential cofactor for the gamma-carboxylation of glutamic acid residues on specific clotting factors in the liver.
*   **Affected Procoagulant Factors:** VKAs inhibit the synthesis of functional **[[Coagulation Cascade)|Factor II]] (Prothrombin), Factor VII, Factor IX, and Factor X**.
*   **Affected Anticoagulant Proteins:** VKAs also inhibit the synthesis of the endogenous anticoagulants **[[Protein C]]** and **[[Protein S]]**.
*   *Clinical Pearl:* Because Protein C has a shorter half-life than the procoagulant factors, initiating Warfarin creates a transient hypercoagulable state before full anticoagulation is achieved.

> [!warning] Diagram Alert
> Mechanism of action of Vitamin K antagonists showing the Vitamin K cycle, VKOR enzyme inhibition by Warfarin, and the affected clotting factors II, VII, IX, X, Protein C, and Protein S

**Mnemonic for Vitamin K Dependent Factors:**
*   **"1972"** = Factors **10, 9, 7, 2**.

**Pharmacokinetics & Pharmacogenomics**
*   **Absorption:** Well absorbed orally with high bioavailability.
*   **Distribution:** Extremely high plasma protein binding (approx. 99% bound to [[Albumin|plasma albumin]]). Because of this, it stays mostly in the intravascular space and has a low [[volume of distribution]].
*   **Metabolism:** Metabolized in the liver by the cytochrome P450 system, primarily by the **CYP2C9** isoenzyme.
*   **Pharmacogenomics:** Genetic polymorphisms in the **CYP2C9** gene (affecting metabolism rate) and the **VKORC1** gene (affecting target enzyme sensitivity) significantly alter patient dose requirements. Testing can prevent severe bleeding or therapeutic failure.
*   **Placental Transfer:** Readily crosses the placental barrier (unlike [[Heparin]]), making it highly teratogenic.

**Clinical Indications**
VKAs are primarily used for maintenance therapy (often bridged initially with parenteral Heparin or [[LMWH]]):
*   Prevention and treatment of [[Deep vein thrombosis]] (DVT) and [[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]] (PE).
*   Prevention of [[Stroke and Rheumatic Heart Disease|stroke]] and systemic embolization in patients with [[Atrial fibrillation]].
*   Thrombosis prophylaxis in patients with [[Types of Porsthetic valves for heart#Prosthetic Heart Valves|prosthetic heart valves]] / mechanical heart valves.

**Monitoring Therapy**
*   **Test:** Therapy must be heavily monitored using the [[Abnormalities of Coagulation|Prothrombin Time]] (PT) and standardized via the **International Normalized Ratio (INR)**.
*   **Target INR:**
    *   Standard therapeutic target for most indications (e.g., DVT, PE, Atrial fibrillation): **2.0 - 3.0**.
    *   Higher target for high-risk conditions (e.g., mechanical heart valves): **2.5 - 3.5**.

**Adverse Effects**
*   **Bleeding:** The most common and potentially life-threatening complication (e.g., intracranial hemorrhage, [[Upper GI bleeding|gastrointestinal bleeding]]).
*   **Warfarin-induced skin necrosis / Purple toe syndrome:** Occurs in the first few days of therapy due to the rapid depletion of the short-lived anticoagulant Protein C, causing microvascular thrombosis. *Prevention:* Always bridge the initiation of Warfarin with a rapidly acting parenteral anticoagulant like Heparin.
*   **Teratogenicity:** Causes **[[Vitamin K#Fetal Warfarin Syndrome|Fetal warfarin syndrome]]**, characterized by mid-facial hypoplasia, stippled epiphyseal calcification, CNS defects, and phocomelia. *Strictly contraindicated in pregnancy*.

**Management of Overdose / Toxicity**
Treatment strictly depends on the severity of bleeding and the degree of INR elevation:

| Clinical Scenario | Recommended Management |
| :--- | :--- |
| **Elevated INR, no bleeding** | Hold or reduce the dose of Warfarin. |
| **Elevated INR, mild bleeding** | Give slow, low-dose **Vitamin K1** (Phytonadione) orally or IV. *(Note: Takes 6-24 hours for the liver to synthesize new clotting factors).* |
| **Severe/life-threatening bleeding** | **Fastest reversal:** Give **[[Blood\|Fresh frozen plasma]]** (**FFP**) or **Four-factor prothrombin complex concentrate** (**PCC**) for immediate clotting factors + IV Vitamin K1. |

**Drug Interactions**
Warfarin has a narrow therapeutic index and is highly susceptible to drug-drug interactions via CYP2C9 alteration and displacement from plasma albumin.

| Interaction Type | Offending Drugs | Consequence |
| :--- | :--- | :--- |
| **Enzyme Inhibitors** | Amiodarone, [[Cimetidine]], [[Erythromycin]] (and other Macrolides), Azole antifungals | Decreases Warfarin metabolism $\rightarrow$ **Increased INR** $\rightarrow$ **High bleeding risk**. |
| **Enzyme Inducers** | [[Rifampin]], Phenobarbital, [[Phenytoin]], [[Carbamazepine]] | Increases Warfarin metabolism $\rightarrow$ **Decreased INR** $\rightarrow$ **High clotting/thrombosis risk**. |
| **Protein Displacement** | NSAIDs (e.g., [[Aspirin#Aspirin\|Aspirin]]), [[Sulfonamides]] | Displaces Warfarin from albumin $\rightarrow$ Transient increase in free drug $\rightarrow$ **High bleeding risk**. (Note: NSAIDs also inhibit platelets, compounding the bleeding risk). |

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
