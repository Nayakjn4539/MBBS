---
status: pending
tags: []
  [
    Antimicrobials,
    Fluoroquinolones,
    Rifampin,
    Metronidazole,
    Pharmacology,
    AntibioticResistance,
  ]
subject: Microbiology
topic: Antimicrobials
up: 96
---

# Antimicrobial action - Nucleic Acid Synthesis inhibition

### **Antimicrobial Agents: Nucleic Acid Synthesis Inhibitors**

**1. DNA Synthesis Inhibitors ([[Fluroquinolones|Fluoroquinolones]])**

- **Mechanism of Action**:
  - Uniquely inhibit the replication of bacterial DNA.
  - Interfere with the action of DNA gyrase (also known as Topoisomerase II) during bacterial growth.
  - Binding of the quinolone to both the enzyme and the [[DNA]] forms a ternary complex.
  - This complex inhibits the DNA rejoining step, inducing cleavage of the DNA and leading to [[cell death]].
  - Nature of action: _Bactericidal_.
- **Drug Classification**:
  - _1st Generation_: Nalidixic acid.
  - _2nd Generation_: [[Norfloxacin]], [[Ciprofloxacin]], [[Ofloxacin]].
  - _Newer Generations_: [[Levofloxacin]], [[Lomefloxacin]], [[Moxifloxacin]], [[Sparfloxacin]].
- **Spectrum of Activity**:
  - _Gram-negative bacteria_: Enterobacteriaceae (e.g., _[[Escherichia coli]]_, _[[Klebsiella]]_, _[[Enteric Fever|Salmonella]]_, _[[Shigella]]_, _Proteus_), _Neisseria_, _Haemophilus_, _Campylobacter_, _[[Vibrio cholerae]]_, _[[Pseudomonas aeruginosa]]_.
  - _Gram-positive bacteria_: _[[Staphylococcus aureus]]_.
- **Mechanism of Resistance**:
  - Alteration of target site due to mutations in DNA gyrase genes (gyrA and `gyrB genes).

> [!warning] Diagram Alert
> Flowchart showing Fluoroquinolone binding to DNA gyrase-DNA complex leading to DNA cleavage and subsequent cell death

**2. RNA Synthesis Inhibitors (Rifamycins)**

- **Mechanism of Action**:
  - Directly inhibit [[Inhibitors of RNA Synthesis|RNA synthesis]] by binding to and inhibiting RNA polymerase.
- **Drugs**:
  - [[Rifampin]] (also known as [[Rifampicin]]).
- **Spectrum of Activity**:
  - Primarily used for [[Tuberculosis]] and Latent TB (_[[Mycobacterium tuberculosis]]_).
  - Also active against _Staphylococcus_ species.
- **Mechanism of Resistance**:
  - Alteration of target site due to mutations in the RNA polymerase subunit B (`rpoB gene).

**3. Agents Causing Direct [[DNA repair Mechanisms|DNA Damage]]**

- **Mechanism of Action**:
  - Enters the cell and intracellularly generates metabolic by-products that directly damage the DNA structure.
- **Drugs**:
  - [[Metronidazole]].
- **Spectrum of Activity**:
  - Highly effective against Anaerobic organisms.

### **Summary Tables**

**Table 1: Overview of Nucleic Acid Synthesis Inhibitors**

| **Drug Class/Name**  | **Primary Target**                  | **Action Type** | **Major Clinical Spectrum**                                                                                                    |
| :------------------- | :---------------------------------- | :-------------- | :----------------------------------------------------------------------------------------------------------------------------- |
| **Fluoroquinolones** | DNA gyrase (Topoisomerase II)       | Bactericidal    | [[Bacterial Classification#Gram-Negative Bacilli\|Gram-negative bacilli]], _Neisseria_, _Haemophilus_, _Staphylococcus aureus_ |
| **Rifampin**         | RNA polymerase                      | Bactericidal    | _Mycobacterium tuberculosis_, _Staphylococcus_                                                                                 |
| **Metronidazole**    | DNA (direct damage via metabolites) | Bactericidal    | Anaerobic organisms                                                                                                            |

**Table 2: Genetic Basis of [[Enterococcal infections#Antimicrobial Resistance|Antimicrobial Resistance]]**

| **Drug**             | **Mutated Gene**  | **Altered Target Structure** |
| :------------------- | :---------------- | :--------------------------- |
| **Fluoroquinolones** | `gyrA` and `gyrB` | DNA gyrase                   |
| **Rifampin**         | `rpoB gene`       | RNA polymerase subunit B     |

**Mnemonic for Targets of Nucleic Acid Inhibitors:**

- **F**luoroquinolones **F**ixate on **G**yrase
- **R**ifampin **R**uins **R**NA polymerase
- **M**etronidazole **M**angles DNA directly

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
