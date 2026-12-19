---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 905
---

# Antibacterials that Interfere with Intermediary metabolism

### Antibacterials Interfering with Intermediary Metabolism: [[Folate Antagonists]]

Antimicrobial drugs that target intermediary metabolism primarily interfere with the synthesis of [[Folic Acid|folic acid]] (folate). Folic acid is an essential coenzyme required for the synthesis of purines, pyrimidines, and specific [[amino acids]], which are in turn necessary for [[DNA Replication\|DNA synthesis]], [[Inhibitors of RNA Synthesis\|RNA synthesis]], and cell replication. 

The basis for the selective toxicity of these drugs lies in the biochemical differences between human host cells and bacteria. Humans utilize preformed dietary [[Folate|folate]] and have transport mechanisms to uptake it into cells. In contrast, many bacteria are impermeable to external folate derivatives and must synthesize folic acid *de novo* from para-aminobenzoic acid (PABA).

> [!warning] Diagram Alert
> flowchart showing the bacterial folate synthesis pathway, highlighting the conversion of PABA to dihydropteroic acid blocked by sulfonamides, and the conversion of dihydrofolic acid to tetrahydrofolic acid blocked by trimethoprim

#### 1. [[Sulfonamides]]
Sulfonamides (sulfa drugs) were the first effective systemic antibacterial agents. They are synthetic derivatives of para-aminobenzenesulfonamide and act as competitive antagonists in the bacterial metabolic pathway.

*   **Mechanism of Action:** Sulfonamides are structural analogues of para-aminobenzoic acid (PABA). They competitively inhibit the enzyme dihydropteroate synthase, which normally catalyzes the union of PABA with a pteridine residue to form dihydropteroic acid. By taking the place of PABA, they halt the *de novo* synthesis of folate.
*   **Type of Activity:** Primarily bacteriostatic.
*   **Spectrum of Activity:** Broad-spectrum, affecting both Gram-positive and Gram-negative organisms, as well as *[[Chlamydia Trachomatis|Chlamydia]]*, *Toxoplasma*, and *[[Nocardia]]*.
*   **Resistance Mechanisms:** 
    *   Decreased bacterial permeability to the drug.
    *   Overproduction of PABA to outcompete the drug.
    *   Production of an altered dihydropteroate synthase enzyme with low affinity for sulfonamides.
*   **Pharmacokinetics:** Widely distributed in the body, including the [[cerebrospinal fluid]] (CSF). Extensively metabolized in the liver via acetylation to inactive, but potentially toxic, metabolites. Excreted primarily by the kidneys.

**Adverse Effects of Sulfonamides**
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Can range from mild skin rashes and pruritus to life-threatening conditions like [[Stevens-Johnson syndrome]].
*   **Renal toxicity:** Precipitation of the drug or its acetylated metabolites in acidic urine can lead to crystalluria and [[hematuria]]. *Management involves adequate hydration and alkalinization of urine.*
*   **Hematologic toxicity:** Can cause acute hemolytic anemia in patients with [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]]. Also associated with [[agranulocytosis]] and [[aplastic anemia]].
*   **Neonatal toxicity:** Displaces [[bilirubin]] from plasma proteins, leading to [[Pre-Hepatic Jaundice|kernicterus]] in newborns. Contraindicated in late pregnancy and newborns.

> **Mnemonic for Sulfonamide Adverse Effects:**
> **"Folic Acid makes REC"** (or just remember **SULFA**)
> *   **S**tevens-Johnson syndrome / **S**kin rashes
> *   **U**rine precipitation (crystalluria)
> *   **L**eukopenia / hemolyic anemia (in G6PD deficiency)
> *   **F**etal kernicterus (crosses placenta)
> *   **A**llergies / Anaphylaxis

#### 2. [[Trimethoprim]]
Trimethoprim is a synthetic [[pyrimidine]] derivative that acts as a potent competitive inhibitor of a later step in the folate synthesis pathway.

*   **Mechanism of Action:** Competitively inhibits the enzyme dihydrofolate reductase (DHFR), preventing the reduction of dihydrofolic acid to the biologically active tetrahydrofolic acid.
*   **Selective Toxicity:** It possesses a several thousand-fold greater affinity for the bacterial DHFR enzyme compared to the mammalian equivalent.
*   **Adverse Effects:** Long-term use can cause folate deficiency leading to [[megaloblastic anemia]], [[leukopenia]], and granulocytopenia. These effects can be reversed by administering folinic acid (leucovorin).

#### 3. [[Cotrimoxazole]] (Sulfamethoxazole + Trimethoprim)
The combination of [[sulfamethoxazole]] and trimethoprim creates a synergistic effect by instituting a sequential blockade in the exact same metabolic pathway.

*   **Pharmacodynamic Synergy:** While each drug alone is bacteriostatic, their combination is often bactericidal. They are combined in a fixed ratio (typically 5:1 of sulfamethoxazole to trimethoprim) to achieve optimal peak plasma concentrations matching their inhibitory ratios (roughly 20:1 in the blood).
*   **Clinical Uses:**
    *   Urinary tract infections (UTIs)
    *   Respiratory tract infections (e.g., exacerbations of chronic bronchitis)
    *   Treatment and prophylaxis of **Pneumocystis jirovecii pneumonia** (PJP), especially in [[HIV  AIDS|HIV/AIDS]] patients and immunocompromised hosts.
    *   Uncomplicated skin and soft tissue infections caused by methicillin-resistant Staphylococcus aureus (MRSA).
    *   Gastrointestinal infections like [[Shigellosis]] or traveler's diarrhea (though fluoroquinolones are now more commonly used).

### Summary Table of Intermediary Metabolism Inhibitors

| Drug / Class | Enzyme Inhibited | Cellular Impact | Clinical Application |
| :--- | :--- | :--- | :--- |
| **Sulfonamides** (e.g., Sulfamethoxazole, [[Sulfadiazine]]) | Dihydropteroate synthase | Prevents formation of dihydropteroic acid from PABA. | Urinary tract infections, [[Nocardiosis]], [[Toxoplasmosis]] (with [[pyrimethamine]]). |
| **Trimethoprim** | Dihydrofolate reductase | Prevents reduction of dihydrofolic acid into active tetrahydrofolic acid. | Often combined with sulfonamides; standalone use for uncomplicated UTIs. |
| **Cotrimoxazole** | Both of the above (Sequential blockade) | Synergistic block of nucleotide synthesis, causing bactericidal death. | Pneumocystis jirovecii pneumonia, [[Staphylococcal infections\|MRSA]] infections, Shigellosis. |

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
