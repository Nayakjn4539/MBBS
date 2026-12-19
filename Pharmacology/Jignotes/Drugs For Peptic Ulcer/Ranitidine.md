---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 754
---

# Ranitidine

**Classification**: H2-histamine receptor blocker (also known as H2 receptor antagonist) 

> [!warning] Diagram Alert
> Mechanism of action of H2 receptor antagonists on the gastric parietal cell showing histamine blockade and decreased cAMP

#### Mechanism of Action
*   **Target**: Reversibly and competitively competes with [[histamine]] for binding to H2 receptors located on the basolateral membrane of [[parietal cells]] in the stomach.
*   **Effect on Acid Secretion**: This blockade leads to a dose-dependent inhibition of gastric acid secretion. 
*   **Phases Suppressed**: It effectively suppresses both fasting (basal) and food-stimulated acid secretion. It is particularly effective at suppressing **nocturnal acid secretion** (by about 70%).
*   **Overall Potency**: It is several times more potent than [[cimetidine]], but less potent than [[proton pump inhibitors]] (PPIs).

#### Pharmacokinetics
*   **Absorption**: Well absorbed after oral administration but has variable bioavailability (typically 50%) due to first-pass hepatic metabolism. 
*   **Distribution**: Distributes widely throughout the body, including crossing the placenta and being secreted into [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. Its penetration into the Blood-Brain Barrier is poor due to its hydrophilic nature, minimizing [[central nervous system]] side effects.
*   **Duration of Action**: Plasma half-life is approximately 2 to 3 hours, but its duration of action lasts up to 12 hours, allowing for twice-daily dosing or a single bedtime dose.
*   **Elimination**: Excreted mainly unchanged in the urine via the kidneys. 
*   *Note*: Dosage adjustments are required in patients with renal dysfunction.

#### Therapeutic Uses
*   **[[Peptic Ulcer Disease]] (PUD)**: Used for the promotion of healing in gastric ulcers and [[duodenal ulcers]], and for the prophylaxis of recurrent peptic ulcers.
*   **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD)**: Effective for mild, uncomplicated GERD or stage-1 GERD.
*   **Stress Ulcers**: Administered intravenously to prevent the occurrence of stress-related mucosal damage and bleeding in critically ill patients.
*   **[[Aspiration Pneumonia]] Prophylaxis**: Given preoperatively to reduce the risk of aspirating highly acidic gastric contents during general anesthesia and surgery.

#### Adverse Effects
Generally, ranitidine is very well tolerated with a low incidence of side effects (occurring in <3% of patients).
*   **Common/Minor**: Headache, nausea, [[Epidemiology & control of acute diarrheal disease|diarrhea]], [[constipation]], dizziness, fatigue, and skin rash.
*   **CNS Effects**: Confusion, delirium, and hallucinations are rare and typically only occur with intravenous administration or in elderly patients.
*   **Rare Effects**: May rarely cause blood dyscrasias (e.g., [[Drug Induced Thrombocytopenia|thrombocytopenia]]) and [[vitamin B12 deficiency]] with long-term use.
*   *Contrast with Cimetidine*: Unlike cimetidine, ranitidine does **not** cause antiandrogenic effects (such as [[gynecomastia]] and impotence).

*Note*: Due to recent issues with NDMA contamination, many preparations of ranitidine have faced regulatory recalls globally. 

#### Drug Interactions
Unlike cimetidine, ranitidine does **not** significantly inhibit cytochrome P-450 enzymes in the liver. Therefore, it is largely free from dangerous pharmacokinetic interactions and does not significantly alter the metabolism of other drugs (e.g., [[Warfarin Sodium|warfarin]], theophylline, [[phenytoin]]).

#### Comparison Table: Ranitidine vs. Cimetidine

| Feature | Ranitidine | Cimetidine |
| :--- | :--- | :--- |
| **Potency** | High (5-10 times more potent) | Low |
| **Dosing Frequency** | Less frequent (twice daily or at bedtime) | More frequent |
| **Cytochrome P450 Inhibition** | Insignificant | Significant (high risk of drug interactions) |
| **Antiandrogenic Effects** | Absent | Present (gynecomastia, impotence) |
| **CNS Side Effects** | Rare (poor BBB penetration) | More common |

#### Dosage and Administration
*   **Oral formulations**: 150 mg twice daily, or 300 mg once daily at bedtime (for ulcer healing). Maintenance doses are typically 150 mg at bedtime.
*   **Intravenous formulations**: Intermittent bolus of 50 mg every 6-8 hours or via continuous infusion (e.g., 6.25-12.5 mg/h) in critically ill patients.

**Mnemonic to Remember Ranitidine Advantages over Cimetidine:**
**RAN**itidine **RAN**s away from Side Effects:
*   **R** - Reduced frequency of dosing (longer acting)
*   **A** - Antiandrogenic effects absent (no gynecomastia)
*   **N** - No [[cytochrome P450]] inhibition (no major drug interactions)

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
