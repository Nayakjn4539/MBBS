---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 169
---

# Aspirin

### [[Aspirin#Aspirin|Aspirin]] (Acetylsalicylic Acid)

Aspirin is a prototype drug belonging to the class of NSAIDs (NSAIDs). It possesses potent analgesic, antipyretic, and anti-inflammatory properties, alongside unique antithrombotic actions due to its irreversible effect on platelets.

#### Mechanism of Action
*   **Enzyme Inhibition:** Aspirin irreversibly inhibits the cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]) enzyme via acetylation. 
*   **Prostaglandin Suppression:** This inhibition prevents the conversion of [[arachidonic acid]] into various [[prostaglandins]], which are central mediators of inflammation, pain, and fever.
*   **Antiplatelet Action:** Irreversibly inhibits thromboxane synthase and blocks the formation of thromboxane A2 (TxA2) in platelets, preventing [[Platelets|platelet aggregation]] for the lifetime of the platelet (7-10 days).

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of aspirin inhibiting the cyclooxygenase enzyme, blocking the conversion of arachidonic acid to prostaglandins and thromboxane A2

#### Dose-Dependent Pharmacological Actions
The clinical utility of Aspirin is highly dependent on the administered dose:

| Dose Range | Primary Pharmacological Action | Clinical Indication |
| :--- | :--- | :--- |
| **Low Dose** (50 - 325 mg OD) | Antiplatelet / Antithrombotic | Prevention of [[Myocardial Infarction)\|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease\|stroke]] |
| **Moderate Dose** (325 - 650 mg SOS) | Analgesic & Antipyretic | Mild to moderate pain, fever |
| **High Dose** (3 - 4 g/day) | Anti-inflammatory |[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], [[rheumatic fever]] |

#### Therapeutic Uses
*   **Cardiovascular Protection:** Prophylaxis and treatment of stroke and myocardial infarction (MI).
*   **Post-Surgical Thrombosis Prevention:** Used after vascular surgeries such as percutaneous coronary intervention, carotid endarterectomy, or [[coronary artery bypass surgery]] to prevent thrombosis.
*   **Musculoskeletal Disorders:** Management of rheumatoid disease and rheumatic fever.
*   **Niacin Tolerability:** Administered to prevent intense facial flushing caused by high doses of [[Vitamin B3|niacin]] (nicotinic acid) by blocking the release of cutaneous PGD2.

#### Adverse Effects
**Mnemonic to remember Adverse Effects: "ASPIRIN"**
*   **A** - [[Asthma]] precipitation (via shunting arachidonic acid to the [[lipoxygenase pathway]], producing leukotrienes).
*   **S** - Salicylism & Stomach upset (GI distress, [[peptic ulcer disease]], gastrointestinal bleeding).
*   **P** - Platelet dysfunction (prolonged bleeding time).
*   **I** - Intoxication (Salicylate intoxication) & Iron deficiency anemia (with long-term high doses).
*   **R** - Reye's syndrome in children with viral diseases.
*   **I** - Intrauterine premature closure of the ductus arteriosus.
*   **N** - Neurological/Neuro-ototoxicity (high-tone deafness, [[tinnitus]], [[vertigo]]).

*Additional Effects:*
*   **Endocrine:** Displaces [[thyroxine]] and [[triiodothyronine]] from transthyretin and [[thyroxine-binding globulin]], altering thyroid profiles.
*   **Hematologic:** May cause mild hemolysis in individuals with [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]].

#### Contraindications
*   **Children and Adolescents:** Strictly contraindicated in children with viral illnesses (like influenza or chickenpox) due to the high risk of fatal Reye's syndrome (characterized by hepatic encephalopathy).
*   **Pregnancy:** Avoided during the third trimester as it can cause premature closure of the ductus arteriosus, prolonged gestation, complicated deliveries, and increased perinatal mortality or hemorrhage.
*   **Bleeding Disorders:** Contraindicated in patients with severe hepatic damage, hypoprothrombinemia, [[Vitamin K#Vitamin K Deficiency|vitamin K deficiency]], or [[hemophilia]] due to increased hemorrhage risk.
*   **Preoperative Period:** Generally should be stopped at least 1 week before elective non-cardiac surgeries.

#### Salicylate Intoxication (Poisoning)
Aspirin overdose is a medical emergency, particularly in children. The lethal dose of sodium salicylate is roughly 10-30 g in adults.

**Clinical Features:**
1.  **Mild Chronic Intoxication (Salicylism):** Features include headache, dizziness, tinnitus, hearing difficulty, mental confusion, lassitude, hyperventilation, and nausea.
2.  **Severe Acute Intoxication:**
    *   **CNS:** Stimulation (including convulsions/delirium) followed by severe depression, stupor, and [[coma]].
    *   **Metabolic:** Uncoupling of [[Oxidative Phosphorylation|oxidative phosphorylation]] leading to massive heat production (hyperpyrexia) and altered metabolism.
    *   **Acid-Base Disturbances:** Initially stimulates the medullary respiratory center causing intense hyperpnea and [[respiratory alkalosis]]. As toxicity progresses, central respiratory depression and accumulation of acidic metabolites lead to severe [[respiratory acidosis]] and metabolic acidosis.

**Management of Toxicity:**
*   Maintenance of airway, breathing, and circulation (ABC).
*   **Gastric Lavage / Activated Charcoal:** To prevent further absorption if the patient presents early.
*   **Correction of Acid-Base Imbalance:** Intravenous [[sodium bicarbonate]] infusion.
*   **Alkalinization of urine:** Administration of sodium bicarbonate alkalinizes the urine, trapping the acidic salicylate ions and significantly increasing renal excretion.
*   **Hemodialysis:** Indicated in severe poisoning cases, especially if accompanied by [[Hemodynamic Pulmonary Edema|pulmonary edema]] or renal failure.
*   Management of [[hyperthermia]] with tepid sponging and fluid resuscitation.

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
