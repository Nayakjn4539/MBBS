---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 744
---

# Nicotinic Acid as Hypolipidaemic

### Nicotinic Acid ([[Vitamin B3|Niacin]]) as a Hypolipidaemic Agent

*   **Nicotinic acid** (also known as **Vitamin B3**) is a water-soluble vitamin that acts as a potent hypolipidaemic agent when given in high pharmacological (gram) quantities.
*   It is converted in the body to **nicotinamide**, which incorporates into the essential cellular cofactor **nicotinamide adenine dinucleotide** (**NAD+**). 
*   *Note:* Administration of nicotinamide alone does *not* decrease plasma lipid levels; only the acid form possesses lipid-lowering efficacy.

> [!warning] Diagram Alert
> mechanism of action of nicotinic acid on adipocytes and hepatocytes highlighting FFA reduction and HDL increase

### Mechanism of Action
The lipid-lowering effects of nicotinic acid are mediated via multiple sites of action:
*   **In Adipose Tissue**: It binds to a specific **G protein-coupled niacin receptor** (**HM74A receptor**) located on adipocyte membranes. Activation of this receptor inhibits [[lipolysis]] (via inhibition of [[hormone-sensitive lipase]]), leading to a decreased release of **[[free fatty acids]]** (**[[Retinal Imaging|FFA]]**) into the bloodstream.
*   **In the Liver**:
    *   The reduced influx of FFA directly limits hepatic synthesis of **[[triglycerides]]** (**TG**).
    *   It inhibits **hepatocyte diacylglycerol acyltransferase-2**, a key rate-limiting enzyme required for triglyceride synthesis.
    *   This dual blockade results in decreased production and secretion of **very-low-density lipoprotein** (**[[Very low density Lipoprotein|VLDL]]**) and, consequently, its downstream product **[[Low-Density Lipoproteins\|low-density lipoprotein]]** (**[[Low Density Lipoprotein|LDL-C]]**).
    *   Furthermore, it decreases the hepatic catabolism of **apolipoprotein A-I** (**apo A-I**), thereby significantly increasing the half-life and circulating concentration of **high-density lipoprotein cholesterol** (**[[High Density Lipoprotein|HDL-C]]**).

### Effects on [[Lipid Metabolism And Transport|Lipid Profile]]
Nicotinic acid favorably alters the entire lipid panel:

| Lipoprotein Parameter | Effect | Clinical Significance |
| :--- | :--- | :--- |
| **HDL-C** | **Increased** (Most effective agent) | Promotes reverse cholesterol transport and offers cardioprotection. |
| **Triglycerides** | **Decreased** (by 20% to 50%) | Reduces the risk of acute pancreatitis in severe hypertriglyceridemia. |
| **LDL-C** | **Decreased** (by 10% to 20%) | Lowers atherogenic potential and vascular risk. |
| **Lipoprotein (a) / Lp(a)** | **Decreased** | One of the few available drugs capable of lowering this specific independent cardiovascular risk factor. |

### Pharmacokinetics
*   **Absorption**: Readily and completely absorbed after oral administration.
*   **Metabolism**: Extensively metabolized in the liver to nicotinamide and its derivatives.
*   **Excretion**: The parent drug and its active/inactive metabolites are eliminated via [[Excretion of Drugs#Renal Excretion|renal excretion]] in the urine.

### Therapeutic Uses
*   **Mixed Hyperlipidemias**: Particularly useful in patients presenting with both [[hypertriglyceridemia]] and low HDL-C levels.
*   **Severe Hypertriglyceridemia (Type IV and V)**: The primary indication is to lower high triglyceride levels (>500 mg/dL) to prevent attacks of [[acute pancreatitis]].
*   **Familial Hyperlipidemias**: Used effectively, often as part of combination therapy, in severe genetic dyslipidemias.

### Adverse Effects
*Mnemonic to remember Niacin side effects: **FLUSH***
*   **F** - **Flushing & Facial Erythema**: Cutaneous flushing, burning, and intense itching (pruritus) are extremely common. This is a prostaglandin-mediated reaction triggered by the release of **prostaglandin D2** and **prostaglandin E2** from subcutaneous Langerhans cells.
    *   *Management*: Tolerance usually develops in a few days. The flush can be preemptively minimized by taking a daily dose of **[[aspirin]]** (300 mg) 30 minutes before the niacin dose, or by taking the medication strictly with meals.
*   **L** - **Liver Toxicity**: Serious [[Alcohol Toxicity|hepatotoxicity]] is the most dangerous risk, presenting with elevated serum transaminases and [[jaundice]]. Regular [[liver function tests]] are mandatory.
*   **U** - **[[Uric Acid Synthesis Inhibitors|Uric Acid]] Elevation & Ulcers**: Can precipitate [[Gout and Hyperuricemia\|hyperuricemia]] (causing gout attacks) and activate or worsen [[peptic ulcer disease]].
*   **S** - **Sugars High**: Induces [[Metabolic Syndrome|insulin resistance]] leading to [[Diabetes Mellitus|hyperglycemia]]. It must be used with extreme caution in patients with diabetes mellitus, requiring strict weekly blood glucose monitoring until stable.
*   **H** - **Hyperpigmentation & GI Upset**: Chronic use can cause dry skin, [[acanthosis nigricans]] (hyperpigmentation), and severe dyspepsia (nausea, diarrhea, abdominal pain).

### Contraindications
*   **Pregnancy** and **Children**.
*   Active **Peptic ulcer disease**.
*   History of **Gout**.
*   Pre-existing **Hepatic dysfunction**.

### Important Drug Interactions
*   **[[HMG-CoA Reductase Inhibitors|Statins]]**: Concurrent use of nicotinic acid with HMG-CoA reductase inhibitors (statins) significantly increases the risk of severe [[Muscular Dystrophy\|myopathy]] and [[rhabdomyolysis]].
*   **Antihypertensive agents**: Co-administration can potentiate vasodilation, leading to severe [[postural hypotension]].

### Dosage and Administration
*   **Immediate-Release (IR)**: Start low with 100 mg thrice daily (TDS) or 250 mg every evening. Gradually titrate upwards over weeks to 1.5 - 3 g/day (maximum up to 6 g/day in severe cases) in divided doses.
*   **Extended-Release (ER)**: Usually initiated at 500 mg at bedtime, titrating slowly every 4 weeks to a maximum of 2,000 mg/day. Doses higher than 2 g/day are poorly tolerated and drastically increase the incidence of hepatotoxicity.
*   *Advice*: Always take with or just after meals to delay absorption, which helps mitigate both GI irritation and the intensity of flushing.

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
