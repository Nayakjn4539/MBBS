---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 733
---

# Rosuvastatin

**Rosuvastatin** is a highly potent, synthetic HMG-CoA reductase inhibitor (commonly known as a statin) used extensively as a hypolipidemic drug. It is renowned for its high efficacy in lowering [[Low Density Lipoprotein|LDL-C]] levels and has one of the longest half-lives in its class.

> [!warning] Diagram Alert
> Flowchart showing the cholesterol synthesis pathway where Rosuvastatin blocks the conversion of HMG-CoA to Mevalonic acid via HMG-CoA reductase, leading to upregulated LDL receptors on hepatocytes

#### Mechanism of Action
*   **Enzyme Inhibition:** It competitively inhibits the enzyme 3-hydroxy-3-methylglutaryl coenzyme A reductase ([[HMG-CoA reductase]]), which catalyzes the rate-limiting step in cholesterol biosynthesis (conversion of HMG-CoA to mevalonic acid).
*   **Receptor Upregulation:** The resulting decrease in hepatic intracellular [[cholesterol]] triggers a compensatory upregulation of hepatic LDL receptors.
*   **Clearance:** Increased receptor density enhances the clearance of circulating [[Low-Density Lipoproteins\|low-density lipoprotein]] (LDL) and very-low-density lipoprotein ([[Very low density Lipoprotein|VLDL]]) particles from the blood.
*   **Lipid Profile Effects:** Causes a profound reduction in LDL-C and [[triglycerides]], while modestly increasing high-density lipoprotein cholesterol ([[High Density Lipoprotein|HDL-C]]).

#### Pharmacokinetics
*Rosuvastatin* exhibits distinct pharmacokinetic properties that give it a clinical edge over some older statins:

| Parameter | Description |
| :--- | :--- |
| **Oral Bioavailability** | Approximately 20% (range 17-23%). |
| **Protein Binding** | Highly bound to [[plasma proteins]] (~88%). |
| **Half-Life ($t_{1/2}$)** | Extremely long half-life of 20 Â± 6 hours, allowing for once-daily dosing at any time of the day. |
| **Metabolism** | Minimally metabolized by the cytochrome P450 system (unlike [[atorvastatin]] or [[simvastatin]], it is not significantly metabolized by CYP3A4). This limits dangerous [[drug interactions]]. |
| **Excretion** | Eliminated primarily through biliary excretion (in feces) with ~30% excreted via the kidneys. |
| **Transport** | Actively transported into the liver by the organic anion transport protein OATP1B1. |

#### Therapeutic Uses & Dosing
Rosuvastatin is a first-line agent for both primary and secondary prevention of atherosclerotic cardiovascular disease (ASCVD).

*   **Indications:**
    *   Primary hyperlipidemia and mixed [[Hyperlipidemia|dyslipidemia]] (Type IIa and IIb).
    *   Heterozygous familial hypercholesterolemia (HeFH) and homozygous familial hypercholesterolemia (HoFH).
    *   Prevention of [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]] in high-risk patients.
*   **Dosage Intensity Guidelines:**
    *   *Moderate-intensity statin therapy:* **5-10 mg daily** (Expected to lower LDL-C by 30% to <50%).
    *   *High-intensity statin therapy:* **20-40 mg daily** (Expected to lower LDL-C by $\ge$ 50%).
*   *Note:* Dosage must be reduced in patients with severe renal impairment due to accumulation risks.

#### Adverse Effects
Statins are generally well-tolerated, but rosuvastatin carries the risk of class-specific toxicities:
*   **Musculoskeletal:** Myalgia, [[Muscular Dystrophy|myopathy]], and rarely, potentially fatal [[rhabdomyolysis]] (muscle breakdown leading to myoglobinuria and [[acute renal failure]]). Risk increases in patients with renal insufficiency.
*   **Hepatic:** Hepatotoxicity presenting as elevated liver transaminases ([[Alanine transaminase|ALT]]/[[Aspartate transaminase|AST]]). Baseline [[liver function tests]] are recommended.
*   **Metabolic:** Dose-dependent increased risk of hyperglycemia and new-onset [[diabetes mellitus]].
*   **Neurological:** Rarely associated with reversible memory loss or confusion.

#### Contraindications
*   **Pregnancy:** Strictly contraindicated due to the essential role of cholesterol in fetal development (teratogenic risk).
*   **Lactation:** Contraindicated in breastfeeding mothers.
*   **Liver Disease:** Active hepatic disease or unexplained, persistent elevations in liver enzymes.

#### Drug Interactions
*   **[[Gemfibrozil]] (and other fibrates):** Significantly increases the risk of myopathy and rhabdomyolysis. Gemfibrozil inhibits the OATP1B1 transporter, decreasing hepatic uptake and profoundly increasing systemic rosuvastatin levels. Concomitant use is heavily discouraged.
*   **[[Vitamin B3|Niacin]]:** Increases the risk of skeletal muscle toxicity when combined.
*   **P-glycoprotein / Transporter Inhibitors:** Drugs that inhibit BCRP or OATP1B1 can elevate blood concentrations of rosuvastatin.

#### Easy to Remember Mnemonic
To remember the major side effects and contraindications of statins like **Rosuvastatin**, remember the letters **HMG**:
*   **H** - **H**epatotoxicity (check liver enzymes)
*   **M** - **M**yopathy / **M**yalgia (monitor muscle pain)
*   **G** - **G**lucose elevation (risk of diabetes) / **G**irls who are pregnant (Contraindicated!)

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
