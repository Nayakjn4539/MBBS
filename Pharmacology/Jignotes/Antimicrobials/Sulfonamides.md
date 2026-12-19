---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 906
---

# Sulfonamides

### Overview and Chemistry
Sulfonamides (sulfa drugs) are the first effective systemic chemotherapeutic agents deployed for the prevention and cure of bacterial infections. 
*   **Structure:** They are derivatives of para-aminobenzenesulfonamide (sulfanilamide) and act as structural congeners of para-aminobenzoic acid (PABA). 
*   **Essential Features:** A sulfur atom must be linked directly to the benzene ring. A free amino group at the para position (N4) is essential for antibacterial activity, whereas substitutions at the amide NH2 group (N1) yield highly potent compounds and alter pharmacokinetic properties. 

### Mechanism of Action
Sulfonamides are primarily **bacteriostatic** agents. 
*   Bacteria are generally impermeable to folate derivatives and must synthesize [[Folic Acid|folic acid]] de novo to support purine synthesis and [[DNA replication]].
*   Sulfonamides act as competitive inhibitors of the bacterial enzyme dihydropteroate synthase.
*   They prevent the incorporation of p-aminobenzoic acid (PABA) into dihydropteroic acid, which is the immediate precursor of folic acid.
*   **Selective Toxicity:** Mammalian cells are unaffected because they lack the enzymes for folate synthesis and rely entirely on preformed dietary folate.

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of tetrahydrofolate synthesis by sulfonamides and trimethoprim in microorganisms

### Antimicrobial Spectrum
Originally broad-spectrum, their clinical utility has diminished due to the emergence of widespread bacterial resistance. 
*   **Susceptible Organisms:** *Streptococcus pyogenes*, *Haemophilus influenzae*, *Haemophilus ducreyi*, *Nocardia species*, and *Klebsiella granulomatis*.
*   **Atypical and Protozoal Coverage:** Effective against *Chlamydia trachomatis* (causing [[trachoma]] and [[lymphogranuloma venereum]]), *Actinomyces*, and the protozoan *Toxoplasma gondii*.
*   **Resistant Organisms:** Most strains of *Neisseria meningitidis*, *Shigella*, and urinary isolates of *Escherichia coli* are now highly resistant. 

### Mechanisms of Resistance
Resistance to sulfonamides is often plasmid-mediated and can occur through several distinct mechanisms:
1.  **Target Modification:** Decreased affinity of dihydropteroate synthase (folate synthetase) for the drug.
2.  **Efflux Pumps:** Active transport of the drug out of the bacterial cell.
3.  **Metabolic Bypass:** Development of an alternate metabolic pathway for folate synthesis.
4.  **Overproduction of PABA:** Bacteria may produce large quantities of PABA to outcompete the drug. 
*Cross-resistance* is complete among all sulfonamides.

### Pharmacokinetics (ADME)

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Most systemic sulfonamides are rapidly and completely absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. |
| **Distribution** | Widely distributed throughout all body tissues and fluids. They readily cross the [[Blood-Brain Barrier\|blood-brain barrier]] and placenta, and easily pass into inflammatory exudates. |
| **Metabolism** | Undergo extensive hepatic metabolism, primarily by **acetylation** (via N-acetyltransferase) and glucuronidation. The acetylated metabolites lack antibacterial activity but retain toxic potential. |
| **Excretion** | Eliminated primarily by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]]. Since acetylated metabolites are poorly soluble in acidic environments, they can precipitate in the urine. |

### Adverse Effects
Sulfonamides have a significant toxicity profile that requires careful patient monitoring.

**Mnemonic to remember Sulfonamide Adverse Effects:**
**Folic Acid makes REC**
*   **F**etal kernicterus: Displaces [[bilirubin]] from plasma proteins, penetrating the immature blood-brain barrier in neonates.
*   **A**cute intermittent porphyria (precipitates attacks).
*   **R**ash and Hypersensitivity: Ranges from mild eruptions to life-threatening [[Stevens-Johnson syndrome]] (SJS) and [[toxic epidermal necrolysis]]. 
*   **E**osinophilia and Erythrocyte destruction: Causes hemolytic anemia in patients with [[glucose-6-phosphate dehydrogenase deficiency]] (G6PD).
*   **C**rystalluria: Precipitation of metabolites in acidic urine leads to [[acute renal failure]] and [[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]]. *Management includes adequate hydration and alkalinization of urine*.

**Mnemonic for drugs causing G6PD deficiency hemolysis:** 
**Dr. MANISH**
*   **D**apsone
*   **M**ethylene blue
*   **A**ntimalarials (Primaquine, Chloroquine, Quinine)
*   **N**alidixic acid / Nitrofurantoin
*   **I**soniazid
*   **S**ulfonamides
*   **H**igh-dose Aspirin (often grouped contextually)

### Clinical Uses and Preparations

| Drug / Combination | Primary Clinical Application |
| :--- | :--- |
| **[[Cotrimoxazole]]** ([[Sulfamethoxazole]] + [[Trimethoprim]]) | Exhibits synergistic, bactericidal activity by sequentially blocking folate synthesis. Used for [[Treatment of Urinary Tract Infections\|urinary tract infections]], respiratory tract infections, and is the drug of choice for Pneumocystis jirovecii pneumonia (PCP) prophylaxis and treatment. |
| **[[Sulfadiazine]]** | Combined with [[pyrimethamine]], it is the preferred, first-line therapy for [[toxoplasmosis]]. |
| **[[Silver sulfadiazine]]** | Used topically for the prevention and treatment of infections in partial-thickness burn wounds. It binds to bacterial DNA and inhibits replication. |
| **Mafenide** | Applied topically as an adjunctive therapy for burn wounds. Can diffuse through devascularized tissue and eschar. *Note: Inhibits carbonic anhydrase and may cause metabolic acidosis*. |
| **[[Sulfasalazine]]** | Used in the management of [[inflammatory bowel disease]] (e.g., [[ulcerative colitis]]). It is cleaved by gut bacteria into sulfapyridine and the active anti-inflammatory agent 5-aminosalicylic acid. |

### Drug Interactions
*   **Displacement Reactions:** Sulfonamides are highly bound to [[plasma proteins]]. They can displace other highly protein-bound drugs such as [[Warfarin Sodium|warfarin]], [[phenytoin]], and [[sulfonylureas]], thereby increasing their free plasma concentrations and risk of toxicity. 
*   **Local Anesthetics:** Esters like procaine are metabolized to PABA, which directly antagonizes the antibacterial action of sulfonamides.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
