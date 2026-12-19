---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1322
---

# m-TOR Inhibitors

m-TOR inhibitors are a potent class of immunosuppressants and antineoplastic agents that primarily function by disrupting the cell cycle of lymphocytes and other rapidly dividing cells. The major drugs in this class include [[Sirolimus]] (also known as rapamycin), [[Everolimus]], and [[Temsirolimus]].

### Mechanism of Action
The core function of these agents is to prevent cell replication by blocking specific intracellular signaling pathways. 
*   **Target Protein Binding:** They enter the cell and bind to an intracellular immunophilin called FKBP12 (FK506-binding protein).
*   **Enzyme Inhibition:** The resulting complex inhibits the serine/threonine kinase known as mTOR (mammalian target of rapamycin or mechanistic target of rapamycin). 
*   **Signal Transduction Blockade:** Inhibition of mTOR blocks the downstream signal transduction pathway normally activated by **Signal 3** (specifically driven by Interleukin-2 or IL-2).
*   **Cell Cycle Arrest:** By halting this pathway, the cell is prevented from progressing from the G1 phase to the [[Cell Cycle|S phase]] of the cell cycle.
*   **Final Effect:** The ultimate result is a profound blockade of T-cell proliferation and clonal expansion, as well as generalized anti-proliferative effects on other tissues (e.g., endothelial cells, tumor cells).

> [!warning] Diagram Alert
> Flowchart illustrating IL-2 binding to its receptor, downstream activation of mTOR, and subsequent block of G1 to S phase progression in the cell cycle by mTOR inhibitors

### Pharmacokinetics & Drug Monitoring
Proper dosing and monitoring are critical due to their complex pharmacokinetic profiles.
*   **Metabolism:** Extensively metabolized in the liver by the CYP3A4 isoenzyme.
*   **Transporter Substrates:** They are substrates for the efflux pump P-glycoprotein (P-gp).
*   **Drug-Drug Interactions:** Because of their reliance on CYP3A4 and P-gp, they are subject to numerous, severe drug-drug interactions (e.g., with CYP inhibitors like [[ketoconazole]] or inducers like [[rifampin]]).
*   **Monitoring:** They require rigorous therapeutic drug monitoring (TDM) using trough concentrations to optimize therapeutic efficacy and avoid toxicity.

### Clinical Uses
Because of their unique mechanism, m-TOR inhibitors are utilized across several medical specialties:

1. **Organ Transplantation:**
   *   Used for transplant rejection prophylaxis.
   *   Often integrated into multidrug regimens to actively minimize the dose required for calcineurin inhibitors (like [[Cyclosporine]] or [[Tacrolimus]]), thereby sparing the patient from severe nephrotoxicity.
2. **Cardiology:**
   *   Sirolimus-coated stents are employed to prevent the restenosis of blood vessels following angioplasty. The drug's anti-proliferative properties halt the overgrowth of [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
3. **Oncology:**
   *   **Everolimus:** Prescribed for advanced [[renal cell carcinoma]], [[breast cancer]] (hormone receptor-positive/HER2-negative), and pancreatic neuroendocrine tumors.
   *   **Temsirolimus:** Given intravenously for advanced renal cell carcinoma and refractory [[mantle cell lymphoma]].
   *   *Note:* The doses utilized for cancer treatment are significantly higher than those required for immunosuppression.

### Pharmacological Profiles of Specific Agents

| Drug | Key Pharmacological Features | Administration Route |
| :--- | :--- | :--- |
| **Sirolimus** | Longest half-life (allows for once-daily dosing which improves compliance); original prototype drug. | Oral |
| **Everolimus** | Shorter half-life (~40 hours) allows steady-state levels to be reached earlier; more consistent oral bioavailability. | Oral |
| **Temsirolimus** | An ester analogue and prodrug of sirolimus; extensively metabolized into active sirolimus in the body. | Intravenous (IV) |

### Adverse Effects
A defining clinical advantage of m-TOR inhibitors is that, unlike calcineurin inhibitors, they are **not inherently nephrotoxic**. However, they carry a distinct and significant side-effect profile:
*   **Hematologic:** Bone marrow suppression is common, most notably presenting as [[Drug Induced Thrombocytopenia|thrombocytopenia]] and [[leukopenia]].
*   **Metabolic:** Significant rise in serum lipids resulting in [[hyperlipidemia]] (elevated [[triglycerides]] and [[cholesterol]]). They can also induce [[Diabetes Mellitus|hyperglycemia]] and [[Metabolic Syndrome|insulin resistance]].
*   **Tissue Repair:** The anti-proliferative mechanism impairs tissue regeneration, leading to poor [[Wound Healing and Tissue repair|wound healing]] and frequent stomatitis/mucositis (oral ulcers).
*   **Pulmonary:** Non-infectious pneumonitis (lung inflammation).
*   **Hepatic/GI:** Hepatotoxicity (liver damage) and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Other:** [[Hypokalemia]] and potential [[ototoxicity]].

> **Mnemonic for m-TOR inhibitor adverse effects:**
> Think **STOP** the cell cycle:
> **S** – **S**uppression of marrow (thrombocytopenia)
> **T** – **T**riglycerides elevated (hyperlipidemia)
> **O** – **O**ral ulcers / **O**totoxicity
> **P** – **P**neumonitis & **P**oor wound healing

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
