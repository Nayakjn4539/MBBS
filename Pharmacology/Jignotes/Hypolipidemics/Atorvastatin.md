---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 732
---

# Atorvastatin

## Classification
- **Class:** [[Hypolipidemic drugs]] (Antihyperlipidemics)
- **Subclass:** [[HMG-CoA reductase inhibitors]] (commonly known as Statins)

## Mechanism of Action
- Atorvastatin acts by competitively inhibiting the enzyme [[HMG-CoA reductase]] (3-hydroxy-3-methylglutaryl coenzyme A reductase).
- This enzyme is responsible for catalyzing the rate-limiting step in de novo [[cholesterol synthesis]] in the liver (conversion of HMG-CoA to mevalonic acid).
- The decrease in intracellular hepatic cholesterol levels triggers a compensatory upregulation of LDL receptors on the surface of hepatocytes.
- **Net Result:** Increased clearance of [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL) from the systemic circulation.
- **Effects on Lipid Profile:**
  - Markedly decreases [[Low Density Lipoprotein|LDL-C]] (the primary target of therapy).
  - Decreases [[Triglycerides]] (TG) and Very-low-density lipoprotein (VLDL).
  - Modestly increases [[High Density Lipoprotein|HDL-C]] (High-Density Lipoprotein).

> [!warning] Diagram Alert
> Flowchart showing the cholesterol synthesis pathway, the specific step inhibited by HMG-CoA reductase inhibitors, and the subsequent upregulation of LDL receptors on hepatocytes

## Pharmacokinetics
- **Absorption:** Good oral absorption, but absolute oral bioavailability is relatively low (approx. 14%) due to extensive first-pass metabolism in the liver and gut mucosa.
- **Distribution:** Highly bound to plasma proteins ($\ge$ 98%).
- **Hepatic Uptake:** Actively transported into the hepatocytes (its site of action) by the organic anion-transporting polypeptide OATP1B1.
- **Metabolism:** Extensively metabolized in the liver, primarily by the CYP3A4 isoenzyme, yielding active ortho- and parahydroxylated metabolites which contribute significantly to the circulating HMG-CoA reductase inhibitory activity.
- **Half-life ($t_{1/2}$):** The parent drug has a half-life of roughly 14 hours. Due to active metabolites, the lipid-lowering effect persists for 20 to 30 hours, allowing for once-daily dosing at any time of the day (unlike short-acting statins which must be taken at night).
- **Excretion:** Eliminated primarily in the feces via biliary excretion. Renal excretion is minimal (< 2%), so dose adjustment is generally not required in renal insufficiency (though renal impairment is a risk factor for statin-induced muscle toxicity).

## Therapeutic Uses
Atorvastatin is utilized to reduce the risk of atherosclerotic cardiovascular disease (ASCVD) and is a cornerstone in both primary and secondary prevention of cardiovascular events.
- **Primary Prevention:** In patients with high ASCVD risk scores or significant comorbidities like [[diabetes mellitus]] and [[Systemic hypertension|hypertension]].
- **Secondary Prevention:** In patients with a history of [[Myocardial Infarction)|myocardial infarction]], angina, or stroke.
- **Specific Dyslipidemias:** 
  - Primary hypercholesterolemia.
  - Mixed dyslipidemia.
  - [[Familial hypercholesterolemia]] (both heterozygous and homozygous forms).

### Dosing Guidelines 
According to ACC/AHA cholesterol guidelines, atorvastatin is utilized for both moderate and high-intensity statin therapy based on the patient's ASCVD risk profile:

| Statin Intensity | Daily Dose of Atorvastatin | Expected LDL-C Reduction |
| :--- | :--- | :--- |
| **High-Intensity** | 40 mg - 80 mg | $\ge$ 50% |
| **Moderate-Intensity** | 10 mg - 20 mg | 30% to < 50% |

## Adverse Effects
Overall, atorvastatin is well tolerated, but serious adverse effects can occur.
- **Musculoskeletal Toxicity:** Ranks as the most common and concerning adverse effect. Manifests as myalgias (muscle ache/weakness without enzyme elevation), [[Muscular Dystrophy|myopathy]] (muscle symptoms with elevated CPK), and rarely [[rhabdomyolysis]] (severe muscle breakdown leading to myoglobinuria and acute renal failure).
- **Hepatotoxicity:** Rare but possible. Asymptomatic elevation in serum transaminases can occur. Baseline measurement of alanine aminotransferase (ALT) is recommended before initiating therapy.
- **Endocrine Effects:** Associated with a mildly increased risk of developing new-onset [[type 2 diabetes mellitus]] (hyperglycemia), though cardiovascular benefits vastly outweigh this risk.
- **General:** Gastrointestinal disturbances (dyspepsia, nausea, diarrhea), headache, and fatigue.

*Mnemonic to remember Statin Adverse Effects: **HMG-CoA***
- **H**epatotoxicity
- **M**yalgia / Myopathy
- **G**astrointestinal disturbances
- **C**PK elevation (Creatine phosphokinase)
- **o**
- **A**ltered glucose metabolism (hyperglycemia)

## Contraindications
- **Pregnancy and Breastfeeding:** Absolute contraindication. Cholesterol and its derivatives are essential for fetal development and the synthesis of steroids/cell membranes.
- **Active Liver Disease:** Contraindicated in patients with active hepatic disease or unexplained persistent elevations of serum transaminases. 

## Drug Interactions
Because atorvastatin relies on CYP3A4 for metabolism and OATP1B1 for hepatic uptake, drugs that inhibit these pathways can significantly increase atorvastatin plasma concentrations and precipitate myopathy/rhabdomyolysis.
- **CYP3A4 Inhibitors:** Macrolide antibiotics (e.g., [[clarithromycin]], [[erythromycin]]), azole antifungals (e.g., [[ketoconazole]], [[itraconazole]]), HIV protease inhibitors (e.g., [[ritonavir]]), and consuming large quantities of grapefruit juice.
- **OATP1B1 Inhibitors:** [[Cyclosporine]] and [[gemfibrozil]].
- **Lipid-lowering combinations:** Co-administration with fibrates (especially gemfibrozil) or [[Vitamin B3|niacin]] substantially increases the risk of skeletal muscle toxicity.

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
