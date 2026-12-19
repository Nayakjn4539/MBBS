---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 920
---

# Sulfamethopyrazone

### [[Sulfonamides]]: [[Sulfamethopyrazine]] and [[Sulfamethoxazole]]

*(Note: "Sulfamethopyrazone" is typically a typographical error. The notes below cover the relevant pharmacology for **Sulfamethopyrazine** (a long-acting sulfonamide) and **Sulfamethoxazole** (an intermediate-acting sulfonamide), within the context of the Sulfonamides and [[Cotrimoxazole]] class).*

#### 1. Overview and Chemistry
*   **Nature:** Sulfonamides are synthetic antimicrobial agents that are structural analogues and competitive antagonists of **para-aminobenzoic acid (PABA)**.
*   **Classification by Duration:**
    *   *Intermediate-acting:* **Sulfamethoxazole** (typically combined with [[trimethoprim]]).
    *   *Long-acting:* **Sulfamethopyrazine** and **[[Sulfadoxine]]** (typically combined with [[pyrimethamine]] for antimalarial therapy).

#### 2. Mechanism of Action
*   **Target Enzyme:** Folate synthase (also known as dihydropteroate synthase).
*   **Process:** Many bacteria must synthesize their own [[Folic Acid|folic acid]] from PABA to survive, as they cannot absorb preformed folic acid from the host. Sulfonamides competitively inhibit the union of PABA with the pteridine residue, halting the formation of **dihydropteroic acid** and subsequently **dihydrofolic acid**.
*   **Effect:** The blockade of folate synthesis deprives the bacteria of essential nucleotides for DNA/RNA synthesis. 
*   **Type of Action:** Primarily **bacteriostatic** when used alone. 
*   **Synergism:** When a sulfonamide (like sulfamethoxazole or sulfamethopyrazine) is combined with a dihydrofolate reductase inhibitor (like trimethoprim or pyrimethamine), it produces a **bactericidal** effect through sequential blockade of the folate metabolic pathway.

> [!warning] Diagram Alert
> Flowchart showing the sequential blockade of bacterial folate synthesis by sulfonamides (blocking folate synthase) and DHFR inhibitors (blocking dihydrofolate reductase)

#### 3. Antimicrobial and Antiprotozoal Spectrum
*   **Bacterial:** *Streptococcus pyogenes*, *Haemophilus influenzae*, *Vibrio cholerae*, and *Nocardia* species.
*   **Atypical Organisms:** *Chlamydia* (trachoma, lymphogranuloma venereum).
*   **Parasitic/Protozoal:** Active against *Toxoplasma gondii* and *[[Plasmodium]]* species (the causative agents of [[malaria]]).

#### 4. Specific Clinical Applications
##### A. Sulfamethopyrazine (and Sulfadoxine)
*   **Pharmacology:** Highly plasma protein-bound, long-acting sulfonamide.
*   **Primary Use:** Used in fixed-dose combination with **pyrimethamine** as an effective **blood schizonticide** for the treatment of **malaria**. 
*   **Target:** Highly effective against chloroquine-resistant *Plasmodium falciparum*. 

##### B. Sulfamethoxazole
*   **Pharmacology:** Intermediate duration of action. Matches the half-life of trimethoprim (~10 hours), making them ideal partners.
*   **Primary Use:** Co-formulated with trimethoprim in a 5:1 ratio to form **Cotrimoxazole**.
*   **Indications:** Urinary tract infections (UTIs), respiratory tract infections, typhoid fever, and prevention/treatment of *[[HIV  AIDS|Pneumocystis jirovecii]]* pneumonia in immunocompromised patients (e.g., HIV/AIDS).

#### 5. Pharmacokinetics (ADME)
*   **Absorption:** Well absorbed from the gastrointestinal tract. 
*   **Distribution:** Widely distributed throughout body tissues, enters inflammatory exudates, and crosses both the placental and blood-brain barriers.
*   **Metabolism:** Primarily metabolized in the liver via **acetylation** (specifically by N4-acetylation). The acetylated metabolites lack antimicrobial activity but retain toxicity.
*   **Excretion:** Eliminated through the kidney via glomerular filtration. Acetylated metabolites are poorly soluble in acidic urine and can precipitate out.

#### 6. Adverse Effects and Toxicity
*   **Renal Toxicity:** Precipitation of acetylated metabolites in acidic urine leads to **crystalluria**, hematuria, and acute renal failure. *(Management: Maintain adequate hydration and alkalinize the urine with [[sodium bicarbonate]])*.
*   **Hypersensitivity Reactions:** Skin rashes, fever, and severe exfoliative dermatitis including **[[Stevens-Johnson syndrome]]** and **[[toxic epidermal necrolysis]]**.
*   **Hematologic Toxicity:** Can trigger acute hemolytic anemia in patients with **G-6-PD deficiency**. Bone marrow depression (agranulocytosis, aplastic anemia) is rare but possible.
*   **Neonatal Toxicity:** Highly protein-bound sulfonamides displace bilirubin from plasma albumin. In neonates, free bilirubin crosses the immature blood-brain barrier, leading to **[[Pre-Hepatic Jaundice|kernicterus]]** (toxic encephalopathy). Strongly contraindicated in late pregnancy and newborns.

#### 7. Drug Interactions
*   **Enzyme Inhibition & Displacement:** Sulfonamides can displace other highly protein-bound drugs (like [[Warfarin Sodium|warfarin]], oral hypoglycemics/[[sulfonylureas]], and [[phenytoin]]) from albumin, increasing their free plasma concentration and toxicity.

> **Mnemonic for Sulfonamide Side Effects:**
> **SULFA**
> **S** - **S**tevens-Johnson syndrome / **S**kin rashes
> **U** - **U**rine precipitation (**crystalluria**)
> **L** - **L**ack of G-6-PD causes hemolysis
> **F** - **F**olate deficiency / **F**etal **kernicterus**
> **A** - **A**nemia (Hemolytic / Aplastic)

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
