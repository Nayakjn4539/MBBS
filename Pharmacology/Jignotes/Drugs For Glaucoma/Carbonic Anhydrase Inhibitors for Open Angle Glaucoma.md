---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Glaucoma
up: 112
---

# Carbonic Anhydrase Inhibitors for Open Angle Glaucoma

### Classification of Carbonic Anhydrase Inhibitors
[[Carbonic Anhydrase Inhibitors]] (CAIs) are a key class of drugs utilized in the management of [[Open Angle Glaucoma]]. They are broadly divided into topical and systemic formulations. 

| Formulation Route | Drugs | Clinical Notes |
| :--- | :--- | :--- |
| **Topical (Ophthalmic Drops)** | Dorzolamide, Brinzolamide | Preferred for long-term management due to localized action and minimized systemic side effects. |
| **Systemic (Oral/IV)** | [[Acetazolamide]], Methazolamide, Dichlorphenamide | Used when topical agents are insufficient, or preoperatively in Acute Angle-Closure Glaucoma to rapidly lower Intraocular Pressure. |

### Mechanism of Action
The primary goal in treating Open Angle Glaucoma is to lower the Intraocular Pressure (IOP) to prevent Glaucomatous Optic Nerve Damage. 
*   **Target Enzyme:** These drugs act as non-competitive but reversible inhibitors of the enzyme Carbonic Anhydrase.
*   **Target Site:** They exert their action directly at the [[Ciliary Body]] of the eye.
*   **Physiological Effect:** By inhibiting this enzyme, they significantly decrease the production of [[Aqueous Humor]]. 
*   **Clinical Outcome:** Reduced fluid production leads to a proportional drop in Intraocular Pressure.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of carbonic anhydrase inhibitors in the ciliary body reducing aqueous humor production and lowering intraocular pressure

### Pharmacokinetics and Administration
*   **Topical Agents:** Dorzolamide and Brinzolamide are administered directly as Ophthalmic Drops. This route maximizes local concentration while avoiding widespread systemic distribution.
*   **Systemic Agents:** Acetazolamide (the prototype) can be given orally or intravenously. It is a Sulfonamide Derivative. 

### Systemic Adverse Effects 
While topical CAIs are generally well-tolerated (mainly causing local irritation or bitter taste), systemic administration (like oral Acetazolamide) is associated with frequent and potentially severe adverse effects:
1.  **Electrolyte & Acid-Base Imbalances:** 
    *   [[Metabolic Acidosis]] (due to bicarbonate loss in the kidneys).
    *   [[Hypokalemia]] (potassium depletion).
2.  **Neurological Symptoms:** 
    *   Paresthesias (tingling sensations, usually in extremities).
    *   Drowsiness and Fatigue.
3.  **Renal Complications:** 
    *   Promotes the formation of Renal Calculi (kidney stones, specifically calcium phosphate stones) due to the alkalinization of urine and decreased citrate excretion.
4.  **Gastrointestinal Symptoms:** 
    *   Abdominal Discomfort, nausea, and loss of appetite.
5.  **Hypersensitivity Reactions:** 
    *   Because they are Sulfonamide Derivatives, they can cause cross-reactive allergic responses including [[Fever]], Skin Rashes, and rarely, life-threatening Bone Marrow Depression.

> **Mnemonic for Systemic CAI Side Effects: CHAMP**
> *   **C** - **C**alculi (Renal Calculi) / **C**NS effects (Drowsiness)
> *   **H** - **H**ypokalemia / **H**epatic coma risk
> *   **A** - **A**cidosis (Metabolic Acidosis) / **A**llergy ([[Sulfonamides]])
> *   **M** - **M**arrow depression (Bone Marrow Depression)
> *   **P** - **P**aresthesias

### Contraindications and Precautions
*   **Liver Disease:** Strictly contraindicated in patients with [[Primary Biliary Cirrhosis|Liver Cirrhosis]] or Hepatic Disease. CAIs alkalinize the urine, which interferes with the Urinary Elimination of NH3 (ammonia), potentially precipitating Hepatic Encephalopathy or Hepatic Coma.
*   **Respiratory Compromise:** Should be avoided in patients with severe Chronic Obstructive Pulmonary Disease (COPD) as these patients are already prone to respiratory acidosis, and the addition of a drug causing Metabolic Acidosis can be dangerous.
*   **Allergies:** Contraindicated in patients with known Sulfonamide Hypersensitivity.
*   **Electrolyte Depletion States:** Extreme caution is needed if the patient is already hypokalemic or on other potassium-wasting diuretics.

### Other Clinical Uses of CAIs
Though primarily known for glaucoma management, systemic Acetazolamide is also utilized for:
*   Prophylaxis and symptomatic relief of [[Acute Mountain Sickness]] (High altitude sickness).
*   Management of Familial Periodic Paralysis.
*   Correction of [[Metabolic Alkalosis]] (especially when induced by loop or thiazide diuretics).
*   Adjunctive treatment in certain seizure disorders like [[Absence Seizures]].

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
