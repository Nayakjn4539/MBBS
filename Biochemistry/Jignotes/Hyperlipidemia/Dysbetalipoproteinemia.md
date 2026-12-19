---
status: pending
tags: []
subject: Biochemistry
topic: Hyperlipidemia
up: 426
---

# Dysbetalipoproteinemia

### Dysbetalipoproteinemia (Type III Hyperlipoproteinemia)

**Synonyms:** Familial dysbetalipoproteinemia (FDBL), Broad beta disease, Remnant removal disease, Type III Hyperlipoproteinemia.

#### Genetics and Etiology
*   **Inheritance Pattern:** Primarily an autosomal recessive condition.
*   **Biochemical Defect:** It is caused by genetic variations or mutations in the gene coding for [[Apolipoproteins|Apolipoprotein E]] (Apo E). 
*   **Pathogenic Isoform:** The most common molecular defect involves the presence of the Apo E2 isoform (homozygosity for Apo E2/E2). The Apo E2 isoform has a significantly reduced affinity (poor binding) for the hepatic apo E receptors and the [[High Density Lipoprotein\|LDL receptor]], which are responsible for clearing lipid remnants from the circulation.

#### Pathophysiology
1.  **Normal Physiology:** Normally, Apolipoprotein E acts as a primary ligand that binds to hepatic receptors to facilitate the clearance of chylomicron remnants (from dietary lipids) and VLDL remnants (also known as [[Intermediate-Density Lipoproteins\|intermediate-density lipoprotein]] or [[High Density Lipoprotein|IDL]], from endogenous lipids) from the bloodstream.
2.  **Disease Mechanism:** Due to the defective Apo E2 ligand, the liver cannot efficiently endocytose and clear these remnant particles.
3.  **Accumulation:** This impaired clearance leads to the massive accumulation of both chylomicron remnants and VLDL remnants in the plasma. 
4.  **Lipid Elevation:** Because these remnant particles are rich in both [[cholesterol]] and triacylglycerol (TG), the levels of both of these circulating lipids become markedly elevated.

> [!warning] Diagram Alert
> Flowchart showing the normal lipoprotein cascade from VLDL to IDL to LDL, highlighting the metabolic block at the IDL/remnant stage due to defective Apo E binding to hepatic receptors

#### Clinical Features
Patients typically present in adulthood with a combination of unique dermatological and severe cardiovascular manifestations.

*   **Pathognomonic Xanthomas:**
    *   **Tuberoeruptive xanthomas:** These begin as clusters of small, yellowish papules on the elbows, knees, or buttocks and can grow to the size of small grapes.
    *   **Palmar xanthomas (*Xanthomata striata palmaris*):** Orange-yellow discolorations and lipid deposits localized to the creases of the palms and wrists. 
    *   *Clinical Note:* The presence of either of these two types of [[xanthomas]] is virtually pathognomonic for Dysbetalipoproteinemia.
*   **Cardiovascular Manifestations:**
    *   High risk of premature [[atherosclerosis]].
    *   Early onset of coronary artery disease (CAD).
    *   High incidence of peripheral vascular disease (PVD).

> **Mnemonic for Type III Hyperlipoproteinemia:** 
> Remember the **3 E's** for Type **3**:
> 1. **E**rror in Apo **E**
> 2. **E**levated levels of both Cholesterol & Triglycerides
> 3. **E**ruptive & **E**rythematous palmar xanthomas

#### Laboratory Findings and Diagnosis
A combination of lipid profiling and specialized electrophoresis is used to confirm the diagnosis.

| Diagnostic Parameter | Typical Finding in Dysbetalipoproteinemia |
| :--- | :--- |
| **Total Cholesterol** | Markedly elevated (Hypercholesterolemia) |
| **[[Triacylglycerols]]** | Markedly elevated (Hypertriglyceridemia) |
| **Accumulated Lipoproteins** | Chylomicron remnants and IDL (VLDL remnants) |
| **Plasma Appearance** | Often turbid or cloudy due to high triglycerides |
| **Lipoprotein Electrophoresis** | Presence of a characteristic **"broad beta band"** (floating beta band) corresponding to the accumulated IDL overlapping with the beta region. |

> [!warning] Diagram Alert
> Illustration of a lipoprotein electrophoresis gel comparing a normal pattern with the distinctive "broad beta band" merging the pre-beta and beta regions seen in Type III hyperlipoproteinemia

#### Treatment and Management
Management focuses on lowering the lipid burden and minimizing cardiovascular risk factors. 

*   **Lifestyle Modifications:**
    *   **Weight reduction:** Highly effective as the condition is exacerbated by obesity.
    *   **Dietary therapy:** Implementation of a low-carbohydrate, low-cholesterol diet. Saturated fats should be replaced with unsaturated fats.
*   **Pharmacotherapy:**
    *   **Fibrates** (e.g., Clofibrate, [[Gemfibrozil]]): Drugs of choice for lowering triglyceride and remnant levels.
    *   **[[Vitamin B3\|Niacin]] (Nicotinic acid):** Can be used to decrease [[Very low density Lipoprotein|VLDL]] production and lower both TGs and cholesterol.
    *   **[[HMG-CoA Reductase Inhibitors|Statins]]:** Used as adjuncts or alternative therapy to upregulate hepatic LDL receptors and lower cardiovascular risk.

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
