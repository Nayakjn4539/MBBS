---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 918
---

# Sulfamethoxazole

## Overview
- Sulfamethoxazole is a sulfonamide antibiotic that exerts its antibacterial action by inhibiting folate synthesis in bacteria.
- It is most commonly administered in a fixed-dose combination with [[Trimethoprim]] (a dihydrofolate reductase inhibitor), known as [[Cotrimoxazole]], which provides a synergistic, bactericidal effect against a wide range of pathogens.

## Mechanism of Action
- **Target:** Competitively inhibits the bacterial enzyme dihydropteroate synthase.
- **Process:** Sulfamethoxazole is a structural analogue of para-aminobenzoic acid (PABA). It prevents the normal incorporation of PABA into dihydropteroic acid, which is an essential precursor for de novo folate synthesis. 
- **Selectivity:** Mammalian cells are unaffected because they do not synthesize [[Folic Acid|folic acid]] and instead rely on preformed dietary folate.

## Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Almost completely absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] following oral administration (bioavailability ~100%). |
| **Distribution** | Binds to [[plasma proteins]] (~53%). Reaches peak plasma concentration in approximately 4 hours. Widely distributed, crossing the [[Blood-Brain Barrier\|blood-brain barrier]] and placental barrier. |
| **Metabolism** | Metabolized in the liver primarily via **N4-acetylation** to inactive metabolites. |
| **Excretion** | Excreted primarily by the kidneys. Approximately 14% of the dose is excreted as unchanged drug in the urine. Clearance is reduced in patients with [[Acute renal failure\|renal failure]]. |
| **Half-life** | Approximately 10 hours. |

## Antimicrobial Spectrum & Clinical Uses
While [[sulfonamides]] alone are bacteriostatic and have limited efficacy as monotherapy due to increasing bacterial resistance, the combination with Trimethoprim (Cotrimoxazole) is highly effective.
- **Urinary Tract Infections (UTIs)**: Effective against susceptible [[Escherichia coli]] and other urinary pathogens.
- **Pneumocystis jirovecii pneumonia**: The drug of choice for both prophylaxis and treatment in immunocompromised patients (e.g., [[HIV  AIDS|HIV/AIDS]] patients).
- **[[Toxoplasmosis]]**: Can be used in combination with [[pyrimethamine]] for the treatment of [[Toxoplasma gondii]] infections.
- **Skin and Soft Tissue Infections**: Used empirically for community-acquired Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]) infections.
- **Other Infections**: Active against [[Nocardia]] species, [[Chancroid]] ([[Haemophilus ducreyi]]), Stenotrophomonas maltophilia, and Burkholderia cepacia.

## Adverse Effects
- **Hypersensitivity Reactions**: Skin rashes, drug fever, and severe, potentially fatal cutaneous reactions such as **[[Stevens-Johnson syndrome]] (SJS)** and **[[toxic epidermal necrolysis]]**.
- **Renal Toxicity**: Precipitation of acetylated metabolites in acidic urine can cause **crystalluria**, potentially leading to [[acute renal failure]] or [[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]].
- **Hematologic Toxicity**: Can cause bone marrow suppression, [[agranulocytosis]], and **hemolytic anemia** (particularly in patients with **[[glucose-6-phosphate dehydrogenase deficiency]]** or **G6PD deficiency**).
- **Gastrointestinal & CNS**: Nausea, vomiting, headache, and mental depression.
- **Neonatal Toxicity**: Displaces [[bilirubin]] from plasma albumin, leading to **[[Pre-Hepatic Jaundice|kernicterus]]** in newborns. Therefore, it is contraindicated in late pregnancy and neonates.

**Mnemonic for Sulfonamide Adverse Effects: "Folic Acid makes REC"**
- **F**etal kernicterus
- **A**cute intermittent porphyria
- **M**ethemoglobinemia (Cyanosis non-responsive to oxygen)
- **R**ash (Stevens-Johnson syndrome)
- **E**osinophilia / Bone marrow suppression
- **C**rystalluria

## Drug Interactions
- Sulfamethoxazole is highly bound to plasma proteins and can compete for binding sites, displacing other drugs. 
- This displacement can alter the free concentrations of co-administered drugs, increasing the toxicity risk of highly protein-bound medications such as:
  - **Warfarin** (increased risk of bleeding)
  - **[[Phenytoin]]** (increased CNS toxicity)
  - **[[Sulfonylureas]]** (increased risk of hypoglycemia)

## Bacterial Resistance Mechanisms
Widespread resistance limits the use of sulfamethoxazole as a standalone agent. Resistance mechanisms include:
1. Mutations causing decreased affinity of bacterial dihydropteroate synthase for the drug.
2. Increased bacterial production of the natural substrate (PABA).
3. Active efflux of the drug by the bacteria.
4. Development of an alternate metabolic pathway for folate synthesis.

> [!warning] Diagram Alert
> Flowchart depicting the bacterial folate synthesis pathway. It should show PABA and pteridine precursor combining to form dihydropteroic acid via the enzyme dihydropteroate synthase (with an inhibition symbol showing Sulfamethoxazole blocking this step). The next step should show dihydrofolic acid converting to tetrahydrofolic acid via dihydrofolate reductase (with an inhibition symbol showing Trimethoprim blocking this step).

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
