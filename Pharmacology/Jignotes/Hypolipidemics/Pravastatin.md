---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 731
---

# Pravastatin

### Mechanism of Action

Pravastatin belongs to the pharmacological class of [[HMG-CoA reductase inhibitors]], widely referred to as statins. It exerts its lipid-lowering effects by competitively inhibiting the enzyme 3-hydroxy-3-methylglutaryl coenzyme A reductase. This enzyme is responsible for the rate-limiting step in the biosynthesis of [[cholesterol]] within the liver. By inhibiting this pathway, pravastatin decreases hepatic cholesterol synthesis, leading to the upregulation of LDL receptors on the hepatocyte cell membrane and a subsequent reduction in circulating [[Low-Density Lipoproteins\|low-density lipoprotein]] ([[Low Density Lipoprotein|LDL-C]]) levels.

> [!warning] Diagram Alert
> Flowchart demonstrating the cholesterol synthesis pathway, highlighting the conversion of HMG-CoA to mevalonic acid and showing the exact site of competitive inhibition by pravastatin

### Pharmacokinetics (High-Yield)

A major distinguishing feature of pravastatin compared to other statins is its metabolic pathway. While most statins (e.g., atorvastatin, simvastatin) undergo extensive metabolism via the cytochrome P450 system (specifically CYP3A4 or CYP2C9), pravastatin is _not_ significantly metabolized by these enzymes. Instead, it is excreted unchanged. This makes pravastatin a much safer therapeutic option for patients taking multiple medications, as it largely avoids metabolic drug-drug interactions associated with CYP450 inhibitors or inducers.

**Table: Key Pharmacokinetic Parameters of Pravastatin**

| Pharmacokinetic Parameter  | Value                     |
| :------------------------- | :------------------------ |
| **Oral Bioavailability**   | 17%                   |
| **Plasma Protein Binding** | 50%                   |
| **Urinary Excretion**      | 20%                   |
| **Volume of Distribution** | 0.46 Â± 0.1 L/kg       |
| **Elimination Half-life**  | Approximately 2 hours |
| **Clearance**              | 14 Â± 4 mL/min/kg      |

### Clinical Indications and Dosing

Pravastatin is utilized primarily for the regulation of lipid levels to prevent cardiovascular events.

- **Primary Prevention:** Recommended for reducing the risk of atherosclerotic cardiovascular disease (ASCVD) in individuals with elevated LDL-C or other significant risk factors.
- **Secondary Prevention:** Initiated in patients with a history of [[Myocardial Infarction)|myocardial infarction]], angina, or [[Stroke and Rheumatic Heart Disease|stroke]] to prevent recurrence.
- **Dosing Intensity:** Pravastatin is typically prescribed as a low-intensity therapy at doses of 10-20 mg/day or a moderate-intensity therapy at doses of 40-80 mg/day, depending on the patient's calculated ASCVD risk score.

### Adverse Effects

While generally well-tolerated, pravastatin carries the risk of several specific adverse effects:

1.  **Musculoskeletal Toxicity:** Patients may develop myalgias, [[Muscular Dystrophy|myopathy]], and in severe cases, life-threatening [[rhabdomyolysis]]. The incidence of drug accumulation and subsequent myopathy is notably higher in patients with a history of renal insufficiency.
2.  **Hepatic Toxicity:** Hepatotoxicity is a known but rare complication, occurring in approximately one case per million person-years of use. Clinicians must measure baseline liver enzymes (such as alanine aminotransferase) prior to initiating therapy.
3.  **Metabolic Effects:** Statin therapy has been associated with the development of [[Diabetes Mellitus|hyperglycemia]] and an increased incidence of new-onset diabetes mellitus.

### Contraindications

- **Pregnancy:** Pravastatin is strictly contraindicated during pregnancy due to the critical role of cholesterol in fetal development.
- **Hepatic Dysfunction:** Its use is contraindicated in patients with active [[Chronic Liver Disease|liver disease]].

### Mnemonic

To easily remember the unique metabolic advantage of this specific drug compared to other statins, use the mnemonic **"Pravastatin Passes Pure"**:

- **P**ravastatin
- **P**asses (Eliminated from the body)
- **P**ure (Excreted unchanged, bypassing the cytochrome P450 system).

---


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
