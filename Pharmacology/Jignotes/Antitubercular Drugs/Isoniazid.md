---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1022
---

# Isoniazid

### Overview of Isoniazid

Isoniazid (INH) is a highly effective, first-line chemotherapeutic agent classified among the essential Antitubercular Drugs. It is universally utilized as part of the standard multi-drug regimen for the active treatment of [[tuberculosis]] and is heavily relied upon for monotherapy in its chemoprophylaxis.

### Mechanism of Action

Isoniazid is inherently a prodrug that acts selectively to disrupt the synthesis of the mycobacterial cell wall.

- It easily enters the bacillus through passive diffusion.
- Once inside the organism, it is activated by a mycobacterial catalase-peroxidase enzyme known as KatG.
- This enzymatic activation generates a highly reactive isonicotinoyl radical, which then interacts with [[NAD]] and NADP to form covalent adducts.
- The nicotinoyl-NAD isomer strongly inhibits InhA (acyl carrier protein reductase) and KasA (beta-ketoacyl-ACP synthase).
- Inhibiting these enzymes completely arrests the synthesis of mycolic acid, an essential and unique lipid component of the mycobacterial cell wall, leading to subsequent bacterial cell death.
- Additionally, the nicotinoyl-NADP isomer functions as a potent inhibitor of mycobacterial dihydrofolate reductase, interfering directly with nucleic acid synthesis.
- Isoniazid features powerful bactericidal activity, effectively killing both intracellular and extracellular mycobacteria, with its maximum effect seen on rapidly replicating bacteria.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of the prodrug Isoniazid by KatG enzyme into active radicals and the subsequent inhibition of InhA and KasA in the mycolic acid synthesis pathway

### Pharmacokinetics

The pharmacokinetic profile of Isoniazid undergoes a unique genetically regulated metabolism that defines its therapeutic window and toxicity profile.

| Parameter                | Clinical Features                                                                                                                                                                                                                                                                                                                                                    |
| :----------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Absorption**           | Readily and completely absorbed after oral administration, but its absorption is significantly impaired when ingested with food, particularly high-fat meals.                                                                                                                                                                                                    |
| **Distribution**         | It is widely distributed across all body fluids and cells, easily penetrating [[macrophages]] and necrotic caseous material. Drug concentrations within the [[cerebrospinal fluid]] (CSF) are comparable to those in the serum.                                                                                                                              |
| **Metabolism**           | Metabolized predominantly in the liver via N-acetylation and hydrolysis into inactive products.                                                                                                                                                                                                                                                                  |
| **Genetic Polymorphism** | The rate of INH acetylation is genetically regulated. Patients are categorized as either **fast acetylators** (demonstrating a serum half-life of roughly 90 minutes) or **slow acetylators** (with a prolonged half-life of 3 to 4 hours). Slow acetylators are at a higher risk of developing peripheral neuritis due to longer drug retention. |
| **Excretion**            | It is excreted primarily through the kidneys via glomerular filtration and tubular secretion. Slow acetylators will excrete higher amounts of the un-metabolized parent compound.                                                                                                                                                                            |

### Therapeutic Uses

- **Active Tuberculosis:** Isoniazid is utilized extensively in the intensive and continuation phases of TB treatment alongside other core agents like [[Rifampin]], [[Pyrazinamide]], and [[Ethambutol]].
- **Prophylaxis:** It acts as the drug of choice for the chemoprophylaxis of tuberculosis in exposed, susceptible contacts.

### Adverse Effects

Isoniazid triggers adverse effects in about 5% of individuals, largely influenced by dosage levels and genetic metabolism rates.

- **Hepatotoxicity:** This is a major, sometimes fatal complication that manifests as clinical hepatitis, jaundice, and liver necrosis. The incidence is markedly higher in chronic alcoholics, the elderly, and rapid acetylators.
- **Peripheral Neuritis:** A frequent, dose-related toxicity that is commonly observed in slow acetylators, individuals with diabetes, alcoholics, and HIV-positive patients. It occurs because Isoniazid competitively interferes with the utilization of [[Vitamin B6|pyridoxine]] (Vitamin B6) and promotes its renal excretion.
  - _Management:_ Routine co-administration of pyridoxine (10 mg/day for prevention, or 100 mg/day for active treatment) prevents and reverses this neuropathy.
- **CNS Toxicity:** Can lead to memory loss, psychosis, irritability, depression, and severe seizures.
- **Haematological Effects:** May precipitate haemolytic anaemia, particularly in patients with pre-existing G-6-PD deficiency.
- **Miscellaneous:** May cause hypersensitivity skin eruptions, fever, arthritic symptoms, vasculitis, and Drug-induced [[Systemic Lupus Erythematosus]] (SLE).

### Drug Interactions

- Isoniazid is a potent microsomal enzyme inhibitor.
- By inhibiting the hepatic [[cytochrome P450]] enzyme system, it drastically slows down the metabolism of other co-administered drugs.
- This causes an increase in the plasma concentration and potential toxicity of drugs such as [[phenytoin]], [[carbamazepine]], [[Anticonvulsants#Diazepam|diazepam]], [[Warfarin Sodium|warfarin]], and theophylline.

### Overdose and Poisoning Management

Acute overdose with Isoniazid is a medical emergency primarily presenting with intractable seizures and coma.

- **Seizure Control:** Intravenous diazepam (5-10 mg) is the drug of choice to halt seizure activity and can be repeated as necessary.
- **Specific Antidote:** Intravenous pyridoxine must be administered promptly. The dose should be equivalent, gram-for-gram, to the maximum amount of Isoniazid suspected to have been ingested. If the ingested dose is unknown, an initial bolus of 5 grams of pyridoxine is infused intravenously over 5 to 10 minutes.

### Mnemonic for Salient Features of Isoniazid

A helpful mnemonic to remember the characteristics and adverse effects of this drug is **"Pulmonologist Cleverly Prevented INH MISHAP"**:

- **P**ulmonologist: Peripheral neuritis
- **C**leverly: CNS toxicity; Completely absorbed
- **P**revented: Pyridoxine supplementation prevents side effects
- **I**NH: Targets **I**ntra- and extracellular organisms
- **M**: Mycolic acid synthesis inhibition
- **I** & **S**: **I**ntracellular organisms affected; **S**eizures
- **H**: Hepatotoxicity (Hepatitis)
- **A**: **A**cetylation determines metabolism (Fast vs. Slow)
- **P**: **P**sychosis

---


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
