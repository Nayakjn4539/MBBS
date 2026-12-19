---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 750
---

# Moderate Intensity Statin Therapy

Moderate intensity statin therapy is a cornerstone pharmacological intervention in the management of [[Hyperlipidemia\|dyslipidemia]]. Its primary goal is to reduce serum low-density lipoprotein cholesterol ([[Low Density Lipoprotein|LDL-C]]) levels by approximately 30% to <50%, thereby decreasing the risk of atherosclerotic cardiovascular disease (ASCVD).

> [!warning] Diagram Alert
> Flowchart demonstrating the ASCVD risk assessment and subsequent allocation of patients into moderate versus high intensity statin therapy pathways

#### Pharmacological Agents and Dosages
Specific [[HMG-CoA reductase inhibitors]] (statins) at defined doses are classified as moderate intensity. Choosing the right agent depends on patient-specific factors, including potential drug-drug interactions and [[Renal Function Tests|renal function]].

| Drug | Daily Dosage Range |
| :--- | :--- |
| [[Rosuvastatin]] | 5-10 mg |
| [[Atorvastatin]] | 10-20 mg |
| [[Simvastatin]] | 20-40 mg |
| [[Pravastatin]] | 40-80 mg |
| [[Lovastatin]] | 40 mg |
| [[Pitavastatin]] | 2-4 mg |

#### Indications for Moderate Intensity Therapy
Based on established guidelines (e.g., ACC/AHA guidelines), moderate intensity statin therapy is indicated for specific patient populations to balance ASCVD risk reduction with the potential for adverse effects:

*   **Primary Prevention (Age 40-75 years):** Patients without clinical ASCVD or [[diabetes mellitus]], with an LDL-C of 70-189 mg/dL, and an estimated 10-year ASCVD risk typically between 5% and <7.5%.
*   **Diabetic Patients (Age 40-75 years):** Patients with diabetes mellitus but without additional ASCVD risk factors typically start on a moderate dose. 
*   **Elderly Patients (Age >75 years):** Recommended for both primary and secondary prevention when patients are at higher risk of adverse drug reactions or polypharmacy interactions from high-intensity regimens.
*   **Young Adults (Age <40 years):** Considered in those with specific ASCVD risk factors where [[high intensity statin therapy]] is not yet warranted.
*   **Statin Intolerance:** Used as a step-down approach for patients who develop [[Muscular Dystrophy\|myopathy]] or [[Alcohol Toxicity|hepatotoxicity]] on high-intensity regimens.

#### Mechanism of Action
*   **Enzyme Inhibition:** Reversibly and competitively inhibit [[HMG-CoA reductase]], the rate-limiting enzyme converting HMG-CoA to [[Mevalonate Pathway\|mevalonate]] in the hepatic cholesterol synthesis pathway.
*   **Receptor Upregulation:** The resulting decrease in intracellular [[cholesterol]] triggers the upregulation of hepatic LDL receptors.
*   **Clearance:** Increased receptor density enhances the clearance of circulating LDL-C and very-low-density lipoprotein ([[Very low density Lipoprotein|VLDL]]) from the blood.

#### Adverse Effects and Monitoring
While generally well-tolerated, careful monitoring is required due to potentially significant toxicities.

*   **Musculoskeletal:** Myalgias, myopathy, and rarely, life-threatening [[rhabdomyolysis]]. The risk is dose-dependent and is exacerbated by renal insufficiency or co-administration with CYP3A4 inhibitors (e.g., [[clarithromycin]], macrolides, grapefruit juice) or other lipid-lowering drugs like [[gemfibrozil]].
*   **Hepatic:** Hepatotoxicity characterized by elevated hepatic transaminases. Baseline [[liver function tests]] (LFTs) and creatine phosphokinase (CPK) levels are mandatory before initiation.
*   **Metabolic:** Increased [[Metabolic Syndrome|insulin resistance]] leading to hyperglycemia and a slightly elevated risk of new-onset diabetes mellitus.
*   **Contraindications:** Absolutely contraindicated in pregnancy (teratogenic) and active [[Chronic Liver Disease|liver disease]].

> **Mnemonic for Statin Adverse Effects:**
> **HMG**
> **H** - Hepatotoxicity
> **M** - Myopathy / Myalgias
> **G** - Glucose elevation (Hyperglycemia)

#### Clinical Pearls
*   **Dosing Timing:** Statins with shorter half-lives (like simvastatin and lovastatin) should be taken in the evening to match the body's peak nocturnal [[cholesterol synthesis]]. Longer-acting statins (atorvastatin, rosuvastatin) can be dosed at any time of the day.
*   **Renal Impairment:** Patients with a history of renal insufficiency have a higher incidence of developing myalgias and rhabdomyolysis due to drug accumulation. Dosage adjustments are required for renally eliminated statins.
*   **Add-on Therapy:** If the target LDL-C reduction is not achieved with moderate intensity statin therapy, lifestyle modifications should be reinforced. If still uncontrolled, consider escalating to high-intensity therapy or adding non-statin agents like [[ezetimibe]], bempedoic acid, or PCSK9 inhibitors (e.g., evolocumab, alirocumab).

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
