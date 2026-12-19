---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 257
---

# Sulfonylureas

### Classification

Sulfonylureas (SUs) are a major class of oral insulin secretagogues used exclusively for the management of diabetes. They are categorized based on their generation and relative potency:

*   **First-Generation Sulfonylureas:** These possess lower potency and are rarely used in modern clinical practice due to a higher risk of adverse effects.
    *   Tolbutamide
    *   Chlorpropamide
    *   Tolazamide
*   **Second-Generation Sulfonylureas:** These are much more potent, have a better safety profile, and are the most commonly prescribed agents in this class.
    *   Glibenclamide (also known as Glyburide)
    *   Glipizide
    *   Gliclazide
    *   Glimepiride

### Mechanism of Action

Sulfonylureas lower blood glucose levels by directly stimulating the release of endogenous insulin. 
*   They specifically bind to the sulfonylurea receptor 1 (SUR1), which is a subunit of the ATP-sensitive potassium channels (KATP channels) located on the plasma membrane of pancreatic beta cells.
*   This binding inhibits the channel's activity, restricting the outward flow of potassium ions (K+).
*   The intracellular accumulation of K+ leads to localized membrane depolarization.
*   Depolarization triggers the opening of voltage-gated [[Methods of Transport Across cell Membrane|calcium channels]], leading to an influx of calcium ions (Ca2+) into the cell.
*   The elevated intracellular calcium concentration promotes the fusion of insulin granules with the cell membrane, resulting in the exocytotic release of [[insulin]] into the circulation.

*Note: For sulfonylureas to be effective, the patient must have at least 30% functioning pancreatic beta cells. They do not increase insulin synthesis, only its release*.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of sulfonylureas on pancreatic beta cells starting from SUR1 receptor binding, leading to K+ channel blockade, membrane depolarization, Ca2+ influx, and finally insulin exocytosis

### Pharmacokinetics

*   **Absorption:** Effectively absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. However, the presence of food and extreme [[Diabetes Mellitus|hyperglycemia]] can reduce their absorption rate.
*   **Distribution:** They are highly bound to [[plasma proteins]] (90%-99%), primarily to [[albumin]]. Most SUs have a relatively small [[volume of distribution]] (~0.2 L/kg).
*   **Metabolism and Excretion:** The liver metabolizes all sulfonylureas, and the resulting metabolites are primarily excreted in the urine. 
*   **Duration of Action:** Although their plasma half-lives may be relatively short (e.g., 3-5 hours), their hypoglycemic effects can persist for 12 to 24 hours, often allowing for once-daily dosing. 

### Adverse Effects

*   **[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]:** This is the most common and potentially severe complication. It occurs because SUs provoke insulin release regardless of ambient glucose concentrations. The risk is higher with long-acting agents like chlorpropamide and glibenclamide, especially in elderly patients or those skipping meals.
*   **Weight Gain:** A very common side effect resulting from increased insulin levels (anabolic hormone) and subsequent water retention and appetite stimulation.
*   **Gastrointestinal Disturbances:** Mild nausea, vomiting, flatulence, and abdominal cramps.
*   **Hypersensitivity Reactions:** Skin rashes, pruritus, and rarely photosensitivity.
*   **Disulfiram-like reaction:** Intense facial flushing can occur when alcohol is consumed concurrently, predominantly seen with chlorpropamide.

### Drug Interactions

Because sulfonylureas are highly protein-bound and metabolized by hepatic enzymes, they are susceptible to numerous drug interactions that can dangerously enhance their hypoglycemic effect.

| Mechanism of Interaction | Interacting Drugs | Consequence |
|---|---|---|
| **Displacement from protein binding** | Phenylbutazone, Sulfinpyrazone, [[Aspirin (Acetyl Salicylic Acid)\|Salicylates]], [[Sulfonamides]] | Increases free drug concentration, markedly enhancing the risk of hypoglycemia. |
| **Inhibition of metabolism/excretion** | [[Cimetidine]], [[Ketoconazole]], Sulfonamides, Warfarin, [[Chloramphenicol]], acute alcohol intake | Decreases drug clearance, prolonging action and increasing hypoglycemia risk. |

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
