---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 728
---

# HMG-CoA Reductase Inhibitors

### HMG-CoA Reductase Inhibitors ([[HMG-CoA Reductase Inhibitors|Statins]])

**Drugs in this class:** [[Atorvastatin]], Fluvastatin, [[Lovastatin]], [[Pravastatin]], [[Rosuvastatin]], [[Simvastatin]], and [[Pitavastatin]].
**Potency Hierarchy:** Pitavastatin > Rosuvastatin > Atorvastatin.

#### Mechanism of Action
*   **Primary Action:** These drugs competitively inhibit the enzyme 3-hydroxy-3-methylglutaryl coenzyme A reductase ([[HMG-CoA reductase]]). This enzyme is responsible for the rate-limiting step in de novo [[cholesterol synthesis]].
*   **Secondary Effect:** The resulting decrease in intracellular [[cholesterol]] levels triggers a compensatory upregulation of LDL receptors on the surface of hepatocytes.
*   **Final Outcome:** Increased hepatic uptake and clearance of circulating [[Low Density Lipoprotein|LDL-C]] (low-density lipoprotein cholesterol) from the blood. They are considered the most effective agents for reducing LDL-C levels to meet cholesterol-lowering therapy goals.

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of the HMG-CoA to mevalonate conversion pathway, leading to decreased intracellular cholesterol, subsequent upregulation of hepatic LDL receptors, and increased clearance of plasma LDL-C

#### Pharmacokinetics (ADME)
*   **Absorption & Distribution:** Most are administered via the oral route and undergo extensive first-pass metabolism by the liver. Hepatic uptake from the blood is critically mediated by the organic anion-transporting polypeptide 1B1 (OATP1B1).
*   **Metabolism:** The majority of statins undergo Phase I metabolism via the hepatic [[cytochrome P450]] (CYP450) system:
    *   **CYP3A4 substrates:** Lovastatin, Simvastatin, and Atorvastatin.
    *   **CYP2C9 substrates:** Fluvastatin and Rosuvastatin. 
    *   **Non-CYP substrate:** Pravastatin is a notable exception; it is excreted largely unchanged and is not significantly metabolized by the CYP450 system, making it safer for patients on multiple medications.

#### Clinical Indications
*   **Cardiovascular Protection:** Primary and secondary prophylaxis of atherosclerotic cardiovascular disease (ASCVD) to reduce the risk of [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]].
*   **Hyperlipidemia:** Treatment of [[familial hypercholesterolemia]] and other conditions characterized by elevated LDL-C.
*   **Comorbidities:** Strongly indicated for patients with [[diabetes mellitus]] who fall into high-risk statin benefit groups regardless of baseline lipid levels.

#### Adverse Effects
*   **Musculoskeletal:** Myalgia, [[Muscular Dystrophy|myopathy]], and potentially life-threatening [[rhabdomyolysis]]. The risk is particularly elevated in patients with a history of renal insufficiency due to potential drug accumulation. Baseline creatine phosphokinase (CPK) should be monitored.
*   **Hepatic:** Hepatotoxicity marked by elevated transaminases; baseline [[liver function tests]] (LFTs) should be evaluated before initiation.
*   **Endocrine:** May cause hyperglycemia and increase [[Metabolic Syndrome|insulin resistance]], which has the potential to precipitate diabetes mellitus.

> **Mnemonic for Statin Side Effects: "HMG"**
> *   **H**epatotoxicity
> *   **M**yopathy / Myalgia
> *   **G**lucose elevation (Hyperglycemia)

#### Contraindications and Drug Interactions
*   **Absolute Contraindications:** Active [[Chronic Liver Disease|liver disease]], pregnancy (due to teratogenic risks and the necessity of cholesterol for fetal development), and use in children under 8 years of age.
*   **Fibrates:** Co-administration with fibrates, particularly [[gemfibrozil]], should be avoided. Gemfibrozil blocks the OATP1B1 transporter, significantly increasing plasma statin levels and drastically elevating the risk of myopathy and rhabdomyolysis.
*   **CYP450 Inhibitors:** Co-administration with strong CYP3A4 inhibitors (e.g., macrolides like [[clarithromycin]] and [[erythromycin]], anti-fungals, and grapefruit juice) decreases statin clearance, leading to toxicity and [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].

#### Therapeutic Strategy & Combinations

| Strategy Level | Recommended Drug(s) & Dosing | Clinical Context |
| :--- | :--- | :--- |
| **High-Intensity Therapy** | Rosuvastatin (20-40 mg) or Atorvastatin (40-80 mg) | Patients with established ASCVD, familial hypercholesterolemia, or extremely high cardiovascular risk profiles. |
| **Moderate-Intensity Therapy** | Lower doses of High-Intensity agents, or Simvastatin, Pravastatin | Patients with intermediate ASCVD risk or those who cannot tolerate high-intensity dosing. |
| **Adjunct / Add-On Therapy** | [[Ezetimibe]] or PCSK9 inhibitors (e.g., Evolocumab, Alirocumab, [[Inclisiran]]) | Utilized when LDL-C targets are not met despite maximally tolerated statin therapy. |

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
