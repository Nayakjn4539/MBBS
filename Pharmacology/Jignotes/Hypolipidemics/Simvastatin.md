---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 730
---

# Simvastatin

**Simvastatin** is a widely prescribed lipid-lowering agent belonging to the class of 3-hydroxy-3-methylglutaryl coenzyme A reductase inhibitors (commonly known as statins). It is primarily utilized to reduce the risk of atherosclerotic cardiovascular disease (ASCVD) and manage various forms of [[Hyperlipidemia|dyslipidemia]]. 

#### Mechanism of Action (Pharmacodynamics)
*   **Prodrug Conversion:** Simvastatin is administered as an inactive lactone prodrug. Upon absorption, it is hydrolyzed in the body to its corresponding, pharmacologically active Î²-hydroxy acid. 
*   **Enzyme Inhibition:** The active metabolite competitively inhibits [[HMG-CoA reductase]], the rate-limiting enzyme responsible for the conversion of HMG-CoA to mevalonic acid in the [[cholesterol synthesis]] pathway.
*   **Lipid Profile Effects:** 
    *   Significantly decreases low-density lipoprotein cholesterol ([[Low Density Lipoprotein|LDL-C]]).
    *   Decreases [[triglycerides]] and very-low-density lipoprotein ([[Very low density Lipoprotein|VLDL]]).
    *   Modestly increases high-density lipoprotein cholesterol ([[High Density Lipoprotein|HDL-C]]).

> [!warning] Diagram Alert
> Flowchart illustrating the hepatic cholesterol synthesis pathway, specifically highlighting the conversion of HMG-CoA to mevalonic acid and the precise site of competitive inhibition by simvastatin

#### Pharmacokinetics (ADME)

| Parameter | Characteristic |
| :--- | :--- |
| **Absorption & Bioavailability** | Oral bioavailability is notably low (â‰¤5%) due to extensive first-pass metabolism. |
| **Distribution** | Highly bound to [[plasma proteins]] (approximately 94%). |
| **Metabolism** | Extensively metabolized in the liver primarily by the CYP3A4 isoenzyme (and to a lesser extent by CYP3A5 and CYP3A7). The active Î²-hydroxy acid can be reversibly converted back to the inactive lactone. |
| **Excretion** | Excreted primarily via [[bile]] and feces. Renal excretion of the unchanged drug is negligible. |
| **Half-life** | Relatively short plasma half-life of 2 to 3 hours. |

#### Clinical Indications
*   **Primary prevention and Secondary prevention:** Used extensively to reduce morbidity and mortality associated with coronary artery disease, [[Myocardial Infarction)|myocardial infarction]], and [[Stroke and Rheumatic Heart Disease|stroke]].
*   **[[Hypercholesterolemia]] and Mixed dyslipidemia:** First-line pharmacological therapy (alongside[[Preconceptional Counselling#Lifestyle Modifications|lifestyle modifications]]]) to lower elevated LDL-C in patients falling into high-risk statin benefit groups.

#### Adverse Effects
While generally well-tolerated, simvastatin can cause significant adverse drug reactions:
*   **Musculoskeletal:** Myalgia (muscle aches) is the most common adverse effect (occurring in ~10% of users). Can progress to severe [[Muscular Dystrophy|myopathy]] and potentially fatal [[rhabdomyolysis]] (muscle breakdown leading to [[Acute renal failure|renal failure]]). Risk is significantly amplified in patients with pre-existing renal insufficiency due to drug accumulation.
*   **Hepatic:** Hepatotoxicity manifesting as a rise in serum transaminases ([[Alanine transaminase|ALT]]/AST). Baseline [[liver function tests]] are required.
*   **Endocrine:** Associated with a slight increased risk of incident [[diabetes mellitus]] (dose-dependent hyperglycemia).
*   **Common/Mild:** Gastrointestinal disturbance (e.g., dyspepsia), headache, skin rashes, and sleep disturbances.

#### Contraindications
*   **Pregnancy:** Absolutely contraindicated due to potential teratogenicity and the essential role of [[cholesterol]] in fetal development.
*   Active [[Chronic Liver Disease|liver disease]] or unexplained persistent elevations of hepatic transaminases.

#### Significant Drug Interactions
Because simvastatin relies heavily on CYP3A4 for clearance, it is highly susceptible to pharmacokinetic interactions that raise its plasma concentration, precipitating myotoxicity.

| Interacting Drug / Substance | Mechanism of Interaction | Clinical Consequence |
| :--- | :--- | :--- |
| **CYP3A4 inhibitors** (e.g., [[clarithromycin]], [[erythromycin]], [[ketoconazole]], [[itraconazole]], [[ritonavir]], [[indinavir]]) | Inhibits hepatic clearance of simvastatin. | Markedly increases plasma statin levels; high risk of rhabdomyolysis. |
| **Grapefruit juice** | Contains furanocoumarins that potently inhibit intestinal and hepatic CYP3A4. | Increased bioavailability and toxicity risk. |
| **Fibrates** (especially **[[gemfibrozil]]**) | Inhibits hepatic uptake of statins via the organic anion transporter (OATP1B1 / OATP2). | Major increase in statin toxicity and myopathy risk. Concurrent use should be avoided. |
| **[[Vitamin B3\|Niacin]]** (nicotinic acid) | Synergistic muscle toxicity. | Increased risk of myopathy when combined with statins. |

#### ðŸ§  Mnemonic for Simvastatin
Remember **STATIN** for key pharmacological traits:
*   **S**ore muscles (myalgia / rhabdomyolysis)
*   **T**eratogenic (Contraindicated in pregnancy)
*   **A**LT / AST elevation (hepatotoxicity)
*   **T**hree A4 (Metabolized heavily by CYP3A4)
*   **I**nteractions galore (macrolides, fibrates, grapefruit juice)
*   **N**eeds conversion (It is a prodrug lactone)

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
