---
status: pending
tags: []
subject: Physiology
topic: Blood Coagulation
up: 469
---

# Clotting Factors

### Overview of Clotting Factors
Blood coagulation is a vital physiological process that converts liquid blood into a solid gel to seal a vascular injury and stop bleeding (hemostasis). This definitive hemostasis relies on a cascade of clotting factors (also known as coagulation proteins) that are predominantly synthesized by the liver and normally circulate in the blood plasma in their inactive zymogen forms. 

Upon vascular injury, these factors are sequentially activated, leading to the formation of a fibrin mesh that stabilizes the initial platelet plug. 

> [!warning] Diagram Alert
> flowchart showing the intrinsic, extrinsic, and common pathways of blood coagulation with associated clotting factors

### Classification and Nomenclature of Clotting Factors
Clotting factors are conventionally designated by Roman numerals (I through XIII). The activated form of a factor is indicated by the addition of a lowercase "a" (e.g., Factor Xa is the active form of Factor X). *Note: There is no Factor VI, as it was discovered to simply be activated Factor V and the numeral was subsequently dropped*.

| Factor Numeral | Common Name / Synonym | Primary Function / Pathway |
| :--- | :--- | :--- |
| **Factor I** | [[Fibrinogen]] | Converted to fibrin to form the structural clot matrix |
| **Factor II** | Prothrombin | Precursor to thrombin; central enzyme of coagulation |
| **Factor III** | Tissue Factor (Tissue Thromboplastin) | Initiator of the extrinsic pathway |
| **Factor IV** | [[Calcium]] ions ($Ca^{2+}$) | Essential cofactor linking factors to phospholipid surfaces |
| **Factor V** | Proaccelerin (Labile Factor) | Cofactor for Factor X in the common pathway |
| **Factor VII** | Proconvertin (Stable Factor) | Key enzyme in the extrinsic pathway |
| **Factor VIII** | Antihemophilic Factor (AHF) | Cofactor for Factor IX in the intrinsic pathway |
| **Factor IX** | [[Hemophilia B\|Christmas Factor]] | Key enzyme in the intrinsic pathway |
| **Factor X** | Stuart-Prower Factor | Central enzyme initiating the common pathway |
| **Factor XI** | Plasma Thromboplastin Antecedent (PTA) | Intrinsic pathway enzyme |
| **Factor XII** | Hageman Factor | Contact activation factor for the intrinsic pathway |
| **Factor XIII** | Fibrin-Stabilizing Factor (Laki-Lorand Factor) | Cross-links and stabilizes the fibrin clot |

**Additional Non-Numbered Factors:**
*   **HMW-K:** High-molecular-weight kininogen (Fitzgerald factor)
*   **Pre-Ka:** Prekallikrein (Fletcher factor)
*   **Ka:** Kallikrein
*   **PL:** Platelet phospholipid

> **Mnemonic for Clotting Factors (I to XIII):**
> **F**oolish **P**eople **T**ry **C**limbing **L**ong **S**lopes **A**fter **C**hristmas, **S**ome **P**eople **H**ave **F**allen
> *(**F**ibrinogen, **P**rothrombin, **T**issue Factor, **C**alcium, **L**abile Factor, **S**table Factor, **A**ntihemophilic Factor, **C**hristmas Factor, **S**tuart-Prower Factor, **P**TA, **H**ageman Factor, **F**ibrin-Stabilizing Factor).*

### Key Clotting Factors and Their Specific Roles

#### 1. Factor I (Fibrinogen)
*   **Structure:** A dimeric glycoprotein with a molecular weight of 340,000. Each of its two subunits consists of three chains: Aα, Bβ, and γ.
*   **Action:** Acted upon by [[Direct Thrombin Inhibitors|thrombin]] (Factor IIa), which separates the A and B fibrinopeptides, converting soluble fibrinogen into insoluble fibrin monomers. These monomers polymerize to form the clot.

#### 2. Factor II (Prothrombin)
*   **Action:** Converted into the active serine protease, **thrombin**, by the prothrombinase complex (Factor Xa, Factor Va, calcium, and platelet phospholipids).
*   **Role of Thrombin:** Thrombin converts fibrinogen to fibrin, activates platelets, and positively feeds back to activate Factors V, VIII, XI, and XIII.

#### 3. Factor III (Tissue Factor)
*   **Action:** A transmembrane receptor exposed on the surface of subendothelial cells following vascular injury. It binds with Factor VII to initiate the [[Coagulation Cascade)|extrinsic pathway]] of blood coagulation. 

#### 4. Factor IV (Calcium)
*   **Action:** Essential inorganic cofactor required in almost all stages of the clotting cascade. It facilitates the binding of specific clotting factors to negatively charged platelet phospholipids.
*   **Clinical Application:** Blood collection tubes use chelating agents like EDTA or citrate to bind blood calcium, keeping the blood in a fluid (unclotted) state for laboratory testing.

#### 5. Vitamin K-Dependent Factors (II, VII, IX, X)
*   Factors II, VII, IX, X, along with endogenous anticoagulants [[Protein C]] and [[Protein S]], require the presence of [[Vitamin K]] for their synthesis in the liver.
*   **Mechanism:** Vitamin K acts as an essential cofactor for the $\gamma$-carboxylation of specific glutamic acid residues on these proteins. This carboxylation allows the factors to effectively bind calcium.
*   **Pharmacology:** Coumarin derivatives (like [[Warfarin Sodium|warfarin]] and dicumarol) function as [[Vitamin K antagonists]], preventing this carboxylation and serving as effective clinical anticoagulants.

### Applied Physiology and Pathophysiology

#### 1. [[Hemophilia]]
*   **[[Hemophilia A]]:** Caused by a congenital deficiency of **Factor VIII**. It is an X-linked recessive disorder leading to severe bleeding tendencies.
*   **[[Hemophilia B]] (Christmas Disease):** Caused by a deficiency of **Factor IX**.
*   **Treatment:** Transfusion of fresh blood, fresh-frozen plasma, cryoprecipitate, or recombinant Factor VIII/IX concentrates.

#### 2. [[Von Willebrand Disease]]
*   Caused by a deficiency or defect in [[Platelets|von Willebrand factor]] (vWF).
*   While vWF is not a strictly numbered clotting factor, it is crucial for platelet adhesion and also acts as a circulating carrier protein that protects **Factor VIII** from rapid degradation. Its deficiency thereby lowers plasma Factor VIII levels. 

#### 3. Liver Disease and [[Clotting Factors|Coagulopathy]]
*   Because almost all blood-clotting factors are synthesized by the liver, extensive hepatocyte damage (such as in hepatitis, cirrhosis, or acute yellow atrophy) severely depresses the clotting system, leaving the patient highly susceptible to hemorrhage.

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
