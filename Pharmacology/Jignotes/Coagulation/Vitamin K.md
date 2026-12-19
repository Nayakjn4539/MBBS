---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 670
---

# Vitamin K

### Vitamin K in Coagulation

#### Overview and Chemistry
Vitamin K is an essential fat-soluble vitamin possessing a basic naphthoquinone structure. It plays a critical role in [[hemostasis]] by serving as an indispensable cofactor for the hepatic synthesis of biologically active [[clotting factors]].

> [!warning] Diagram Alert
> Flowchart illustrating the Vitamin K Cycle, showing the conversion of oxidized Vitamin K epoxide to reduced Vitamin K hydroquinone by VKOR, its utilization in the gamma-carboxylation of prozymogens, and the inhibitory action of Warfarin on VKOR

#### Forms of Vitamin K
| Type | Chemical Name | Source | Solubility |
| :--- | :--- | :--- | :--- |
| **Vitamin K1** | Phytomenadione / Phytonadione | Dietary plants (spinach, cabbage, cauliflower, tomatoes) and animal tissues | Fat-soluble |
| **Vitamin K2** | Menaquinone | Synthesized endogenously by intestinal bacteria (colonic flora) | Fat-soluble |
| **Vitamin K3** | Menadione | Synthetic | Fat-soluble (its salts, like menadiol sodium phosphate, are water-soluble) |

#### Mechanism of Action
*   **Role in Carboxylation**: Vitamin K (in its reduced active form, vitamin K hydroquinone) acts as a crucial cofactor for the enzyme gamma-glutamyl carboxylase.
*   **Target Proteins**: It facilitates the post-translational gamma-carboxylation of [[glutamic acid]] (Glu) residues into gamma-carboxylated glutamic acid (Gla) residues on inactive precursor proteins (prozymogens).
*   **The "1972" Factors**: The coagulation proteins that strictly depend on Vitamin K for activation are:
    *   [[Coagulation Cascade)|Factor X]]
    *   Factor IX
    *   Factor VII
    *   Factor II (Prothrombin)
    *   *Note: It also activates endogenous anticoagulant proteins, [[Protein C]] and [[Protein S]].*
*   **Binding Capability**: The newly formed Gla residues allow these clotting factors to effectively bind calcium ions ($Ca^{2+}$) and attach to negatively charged phospholipid surfaces on activated [[platelets]]. This structural change is mandatory for the functional propagation of the coagulation cascade.

> **Mnemonic for Vitamin K dependent factors:**
> Remember the year **1972** -> Factors **IX**, **X**, **VII**, and **II**.

#### Pharmacokinetics
*   **Absorption**:
    *   *Fat-soluble forms (K1, K2, Menadione)*: Require [[bile salts]] for absorption via a saturable, energy-requiring process in the proximal small intestine. They are absorbed into the lymphatic system via [[chylomicrons]].
    *   *Water-soluble forms (Menadiol sodium phosphate)*: Absorbed directly into the portal circulation independent of bile salts.
*   **Storage**: There are no significant long-term stores of Vitamin K in the human body; a continuous supply is required.
*   **Metabolism & Excretion**: Metabolized in the liver via side-chain cleavage and glucuronide conjugation. The polar metabolites are excreted in [[bile]] and urine.

#### [[Vitamins (Fat Soluble - A, D, E, K)|Vitamin K Deficiency]]
Though dietary deficiency is rare in healthy adults due to continuous supply from [[Intestinal Bacterial Flora|intestinal flora]] and diet, specific clinical scenarios predispose to deficiency.

**Causes of Deficiency:**
*   **Biliary Obstruction**: Lack of bile salts (e.g., [[Post-Hepatic Jaundice|obstructive jaundice]], biliary fistula) impairs fat-soluble vitamin absorption.
*   **Malabsorption Syndromes**: Conditions like [[Chronic Diarrhoea#Coeliac Disease|coeliac disease]], sprue, and steatorrhoea.
*   **Prolonged Antimicrobial Therapy**: Broad-spectrum antibiotics can eradicate the intestinal bacteria responsible for synthesizing Vitamin K2.
*   **Neonatal Period**: Newborns are prone to deficiency because of a sterile [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], poor placental transport of the vitamin, and low levels of Vitamin K in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]].
*   **Severe [[Chronic Liver Disease|Liver Disease]]**: Even with adequate Vitamin K, extensive hepatocellular damage leads to decreased synthesis of clotting factors.

**Clinical Manifestations:**
*   Increased bleeding tendency.
*   Initial presentation is often [[hematuria]], followed by [[Upper GI bleeding|gastrointestinal bleeding]], [[Vitamin K|epistaxis]] (nosebleeds), and cutaneous [[Hemorrhagic Disorders|ecchymoses]].
*   Laboratory tests show a prolonged [[Abnormalities of Coagulation|prothrombin time]] (PT) and elevated International Normalized Ratio (INR).

#### Clinical Uses and Indications
1.  **Warfarin Toxicity / Overdose**:
    *   Warfarin exerts its anticoagulant effect by inhibiting vitamin K epoxide reductase (VKOR), disrupting the Vitamin K cycle.
    *   Vitamin K1 is the specific antidote for severe warfarin-induced bleeding or profoundly elevated INR.
    *   *Dosing*: Oral administration (2.5-5 mg) effectively lowers INR over 24-48 hours. If immediate reversal is required, slow intravenous Vitamin K1 is administered alongside [[Blood|fresh frozen plasma]] or prothrombin complex concentrate.
2.  **Hemorrhagic Disease of the Newborn**:
    *   Routine prophylactic intramuscular injection of Vitamin K1 (usually 0.5 to 1 mg) is given to neonates immediately after birth to prevent spontaneous bleeding.
3.  **Correction of Hypoprothrombinemia**:
    *   Used in patients with known malabsorption, prolonged antibiotic therapy, or obstructive jaundice prior to surgical procedures.

#### Adverse Effects & Precautions
*   **Intravenous Administration**: IV injection of Vitamin K1 carries a significant risk of severe, sometimes fatal, anaphylactoid reactions (hypotension, bronchospasm, shock). It should only be given intravenously in true emergencies and infused very slowly.
*   **Warfarin Resistance**: Administration of large doses of Vitamin K to reverse warfarin toxicity can make the patient temporarily refractory to re-initiation of oral anticoagulant therapy for several days.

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
