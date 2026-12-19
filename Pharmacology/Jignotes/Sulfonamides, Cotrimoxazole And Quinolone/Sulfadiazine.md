---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 917
---

# Sulfadiazine

**Sulfadiazine** is a systemically acting member of the **[[Sulfonamides]]** class of antimicrobial agents. It is primarily classified as an **inhibitor of folate synthesis** and is highly effective against specific protozoal and bacterial infections. 

#### Mechanism of Action
*   **Target Enzyme Inhibition:** Sulfadiazine acts as a competitive inhibitor of the bacterial and protozoal enzyme **dihydropteroate synthase**.
*   **Structural Analogue:** It is a structural congener of **p-Aminobenzoic acid** (**PABA**). It successfully competes with PABA, preventing its incorporation into dihydropteroic acid, which is the immediate precursor to [[Folic Acid|folic acid]].
*   **Cellular Consequence:** By blocking the synthesis of tetrahydrofolic acid, it halts microbial purine, amino acid, and DNA synthesis. 
*   **Nature of Action:** It is predominantly **bacteriostatic** and relies on the host's cellular and humoral defense mechanisms to completely eradicate the infection.

> [!warning] Diagram Alert
> mechanism of action of sulfonamides inhibiting folic acid synthesis

#### Clinical Uses and Antibacterial/Antiprotozoal Spectrum
Sulfadiazine exhibits *in vitro* activity against both gram-positive and gram-negative organisms, but its most prominent and specialized clinical application is antiprotozoal.

*   **[[Toxoplasmosis]]:** The combination of oral Sulfadiazine with **[[Pyrimethamine]]** (an inhibitor of folate reduction) is the preferred drug of choice and gold standard treatment for Toxoplasmosis. This synergistic combination exhibits highly potent activity against ***[[Toxoplasma gondii]]***.
*   **Other Organisms:** It may also be utilized in combination regimens targeting ***[[HIV  AIDS|Pneumocystis jirovecii]]***.

| Drug Combination | Mechanism | Primary Clinical Indication | Target Organism |
| :--- | :--- | :--- | :--- |
| **Sulfadiazine** + **Pyrimethamine** | Synergistic block of sequential steps in microbial **folate synthesis** pathway | **Toxoplasmosis** | ***Toxoplasma gondii*** |

#### Pharmacokinetics
*   **Absorption:** It is rapidly and well absorbed from the gastrointestinal tract following oral administration.
*   **Distribution:** Sulfadiazine is widely distributed throughout the body tissues and fluids. It readily crosses the **Blood-Brain Barrier** and the **placental barrier**, and can easily pass into **inflammatory exudates**.
*   **Metabolism:** It is predominantly metabolized in the **liver**. The major metabolic pathway is acetylation, producing an acetylated derivative that is devoid of antibacterial activity but retains toxicity.
*   **Excretion:** Eliminated primarily through the **[[kidney]]** into the urine. 

#### Adverse Effects
As a member of the Sulfonamides, Sulfadiazine shares the class-specific adverse drug reactions:
*   **Renal Toxicity:** Precipitation of the acetylated metabolites in acidic urine can lead to **crystalluria** and **[[acute renal failure]]**. Ensuring adequate hydration and alkalinization of urine can mitigate this. It can also cause **[[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]]**.
*   **Hypersensitivity Reactions:** Rashes and allergic skin eruptions are common. It carries a risk of severe, potentially life-threatening mucocutaneous reactions such as **[[Stevens-Johnson syndrome]]** and **[[toxic epidermal necrolysis]]**. 
*   **Hematological Toxicity:** Can cause **bone marrow depression** (e.g., [[agranulocytosis]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]]) and **hemolytic anemia**, the latter specifically occurring in patients with **[[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]]**.
*   **Gastrointestinal and CNS Effects:** Mild to moderate side effects include nausea, vomiting, headache, and mental depression. 
*   **Other:** May occasionally cause [[Cyanosis in newborn|cyanosis]] secondary to **[[methemoglobinemia]]**. 

*Mnemonic to remember the adverse effects of Sulfonamides:*
**Folic Acid makes REC**
*   **F**etal **[[Pre-Hepatic Jaundice|kernicterus]]** (if given in the third trimester of pregnancy or to neonates)
*   **A**cute intermittent porphyria (precipitated in susceptible individuals)
*   **R**ash and hypersensitivity (**Stevens-Johnson syndrome**)
*   **E**rythrocyte hemolysis (in **G6PD deficiency**) / **E**osinophilia
*   **C**rystalluria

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
