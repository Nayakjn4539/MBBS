---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 924
---

# Cotrimoxazole

### Introduction & Composition

Cotrimoxazole is a fixed-dose combination antimicrobial agent composed of a sulfonamide antibiotic, [[sulfamethoxazole]] (SMX), and a diaminopyrimidine derivative, [[trimethoprim]] (TMP). The drugs are combined in a **1:5 ratio** (trimethoprim to sulfamethoxazole). 

While each agent is generally bacteriostatic on its own, their combination produces a powerful **synergistic effect** that is frequently bactericidal against susceptible organisms.

### Mechanism of Action

Both components of cotrimoxazole work together to disrupt the bacterial folate synthesis pathway at two different, sequential steps, thereby halting the synthesis of bacterial DNA, RNA, and [[Protein|proteins]]. 

*   **Sulfamethoxazole**: Acts as a structural analogue of para-aminobenzoic acid (PABA). It competitively inhibits the enzyme bacterial dihydropteroate synthase, preventing the incorporation of PABA into dihydropteroic acid (a precursor to [[Folic Acid|folic acid]]).
*   **Trimethoprim**: Competitively inhibits the enzyme bacterial dihydrofolate reductase (DHFR), preventing the reduction of dihydrofolic acid to the metabolically active tetrahydrofolic acid.

> [!warning] Diagram Alert
> flowchart showing the sequential blockade of the folate synthesis pathway by sulfamethoxazole and trimethoprim

### Pharmacokinetics

*   **Absorption**: Both components are well absorbed after oral administration.
*   **Distribution**: Widely distributed throughout the tissues and body fluids. It reaches high concentrations in the [[Anantomical development of lungs|lungs]] and kidneys. Trimethoprim is a weak base, allowing it to penetrate well into the [[cerebrospinal fluid]] (Organization Of Nervous System) and the prostate gland via ion trapping.
*   **Excretion**: When given together, about half the dose of each drug is excreted within 24 hours. The drugs are primarily eliminated by the kidneys. The renal elimination of trimethoprim increases as the urinary pH decreases.

### Antimicrobial Spectrum and Clinical Uses

Cotrimoxazole has a broad spectrum of activity against various gram-positive bacteria, gram-negative bacteria, protozoa, and fungi. 

*Mnemonic to remember the major uses of Cotrimoxazole:* **Coutery PINS**
*   **C** - **[[Cystitis]]** and general Urinary tract infections (UTIs). Used for prophylaxis during catheterization or instrumentation of the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]], and given long-term to prevent recurrent UTIs associated with structural abnormalities (mostly targeting [[Escherichia coli]]).
*   **C** - **[[Cyclospora]]** infections.
*   **P** - **Pneumocystis jirovecii pneumonia** (formerly *Pneumocystis carinii*). It is the drug of choice for both prophylaxis and treatment in immunosuppressed patients (e.g., [[HIV  AIDS|HIV]]/[[AIDS]] patients or transplant recipients). *Note: When using high-dose cotrimoxazole for pneumocystosis, folinic acid should be co-administered.*
*   **I** - **[[Isospora]]** infections.
*   **N** - **[[Nocardiosis]]** (caused by Nocardia spp.).
*   **S** - **Stenotrophomonas maltophilia** (often used in combination with [[ticarcillin]]).
*   **S** - **Sarcocystis**.

**Other Notable Clinical Uses**:
*   **Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]])**: Effective against community-acquired MRSA infections (e.g., skin and soft tissue infections).
*   **[[Toxoplasmosis]]**: Caused by [[Toxoplasma gondii]].
*   **[[Chancroid]]**: Used as an alternative treatment.

### Adverse Effects & Contraindications

While generally well-tolerated, cotrimoxazole can cause side effects related to both of its components:

*   **Gastrointestinal disturbances**: Nausea, vomiting, and diarrhea.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]**: Ranging from mild skin rashes and [[urticaria]] to severe, life-threatening conditions like [[Stevens-Johnson syndrome]].
*   **Bone marrow suppression**: Inhibition of human folate metabolism can lead to [[megaloblastic anemia]], [[leukopenia]], and [[Drug Induced Thrombocytopenia|thrombocytopenia]]. This is particularly prominent with high doses but can be managed by administering folinic acid (which bypasses the DHFR blockade in human cells).
*   **Hemolysis**: Can precipitate hemolytic anemia in patients with [[glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency).
*   **Hepatotoxicity**: Can cause hepatic encephalopathy or liver damage. 
*   **Crystalluria**: Associated with the sulfonamide component, emphasizing the need for adequate hydration during therapy.

**Use in Pregnancy:**
Caution is advised during pregnancy as the drug interferes with folic acid metabolism, which is essential for normal fetal development (may increase the risk of [[neural tube defects]]). It is generally avoided or used only when the benefits strictly outweigh the risks.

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
