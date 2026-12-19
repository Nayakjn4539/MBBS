---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 895
---

# Chloramphenicol

### Chloramphenicol: An Overview

Chloramphenicol is a potent broad-spectrum antibiotic whose clinical use is heavily restricted to life-threatening infections for which no safe alternatives exist, owing to its significant potential for severe toxicity. 

> [!warning] Diagram Alert
> flowchart showing chloramphenicol mechanism of action illustrating its reversible binding to the 50S ribosomal subunit, inhibition of the peptidyl transferase enzyme, prevention of peptide bond formation, and cross-toxicity affecting mammalian 70S mitochondrial ribosomes

### Mechanism of Action
*   **Target Site:** Chloramphenicol binds reversibly to the bacterial 50S ribosomal subunit.
*   **Enzyme Inhibition:** It directly inhibits protein synthesis at the peptidyl transferase reaction, which successfully prevents the formation of a [[Peptide bond formation|peptide bond]] in the growing amino acid chain.
*   **Host Toxicity Mechanism:** Because mammalian mitochondrial ribosomes (70S) share structural similarities with bacterial ribosomes, high circulating concentrations of chloramphenicol can inadvertently inhibit mammalian mitochondrial protein synthesis. This directly impairs [[iron]] incorporation into [[heme]], producing severe bone marrow toxicity and erythroid suppression.

### Antimicrobial Spectrum
Chloramphenicol is primarily a bacteriostatic agent, though it can exert bactericidal activity depending on the specific organism and drug concentration.

| Type of Activity | Susceptible Organisms |
| :--- | :--- |
| **Bactericidal** | *[[Haemophilus influenzae]]*, *[[Neisseria meningitidis]]*, and *Streptococcus pneumoniae*. |
| **Bacteriostatic** | A wide variety of organisms including chlamydiae, [[rickettsiae]], spirochetes, and anaerobic bacteria. It is also active against *[[Mycoplasma Pneumoniae\|Mycoplasma]]* and enterococci (including multidrug-resistant *Enterococcus faecium*). |
| **Resistant** | *[[Pseudomonas aeruginosa]]* is intrinsically resistant to even high concentrations of the drug. |

### Resistance Mechanisms
Pathogens can develop resistance to chloramphenicol through multiple pathways:
1.  **Enzymatic Inactivation:** The primary mechanism of resistance is the production of inactivating enzymes, specifically chloramphenicol acetyltransferase, which is plasmid-mediated.
2.  **Decreased Permeability:** Altered membrane properties can decrease the ability of the drug to penetrate the target organism.
3.  **Target Site Alteration:** Structural alterations to the ribosomal binding site prevent the drug from attaching to the 50S ribosomal subunit.

### Pharmacokinetics

| Parameter | Characteristics |
| :--- | :--- |
| **Administration** | Given via the oral or intravenous routes. Following oral administration, it is rapidly and completely absorbed, reaching maximum plasma concentrations within 2 hours. |
| **Distribution** | Widely distributed throughout body tissues and fluids, achieving therapeutic concentrations in the [[cerebrospinal fluid]] (CSF). Excreted into saliva and [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]]. |
| **Metabolism** | Undergoes extensive hepatic metabolism to an inactive glucuronide conjugate. Dose reductions are strictly necessary in patients with liver dysfunction or cirrhosis. |
| **Excretion** | Secreted by the renal tubule and eliminated primarily in the urine. Only about 10% is excreted unchanged in the urine. |

### Clinical Uses
Because of its toxicity, chloramphenicol is reserved for severe, life-threatening infections.
*   **Pyogenic meningitis:** Used as a second-line agent for meningitis caused by *H. influenzae* and *N. meningitidis* (due to excellent cerebrospinal fluid penetration).
*   **Anaerobic infections:** Highly effective against *Bacteroides fragilis* and other anaerobes; used in cases of wound infections, intra-abdominal infections, pelvic abscess, and [[brain abscess]].
*   **Rickettsial Infections:** Used as a primary alternative to [[doxycycline]] for typhus fever, [[Q fever]], and [[Rocky Mountain spotted fever]]. 

### Adverse Effects & Toxicity
The use of chloramphenicol is limited by its severe toxicity profile, particularly concerning the hematopoietic system:

*   **Bone Marrow Depression:** Manifests in two distinct clinical forms:
    1.  *Dose-dependent toxicity:* Reversible [[Definition and Classification of Anemia|anaemia]], [[leukopenia]], and [[Drug Induced Thrombocytopenia\|thrombocytopenia]] resulting from the inhibition of mitochondrial protein synthesis in erythroid precursors. This regularly occurs at plasma concentrations ≥ 25 µg/mL or with prolonged therapy.
    2.  *Idiosyncratic response:* Severe, unpredictable, and potentially fatal aplastic anaemia leading to pancytopenia. It is independent of the dose, rare (occurring in about 1 in 30,000 patients), and occurs in genetically predisposed individuals, often developing without prior dose-related marrow suppression.
*   **Grey Baby Syndrome:** A potentially fatal condition occurring in newborns (carrying a 40% mortality rate). Neonates have immature hepatic enzymes, leading to inadequate inactivation (lack of glucuronidation) and impaired excretion of the drug. 
    *   *Symptoms:* [[Vomiting]], [[diarrhoea]], flaccidity, low body temperature, and an ashen-grey skin colour.
*   **Gastrointestinal Disturbances:** Nausea, vomiting, and diarrhoea can occur, often secondary to the alteration of normal intestinal microbial flora.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Skin rashes, [[urticaria]], and drug fever can occasionally occur.

> **Mnemonic for Chloramphenicol Adverse Effects:** 
> Remember "**G-B-A-D**" to recall its most dangerous toxicities:
> **G** – **G**rey Baby Syndrome
> **B** – **B**one marrow depression (dose-dependent)
> **A** – **A**plastic anaemia (idiosyncratic, often fatal)
> **D** – **D**iarrhoea and GI disturbances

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
