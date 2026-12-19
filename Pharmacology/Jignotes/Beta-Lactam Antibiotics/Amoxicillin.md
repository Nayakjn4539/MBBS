---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 947
---

# Amoxicillin

Amoxicillin is a semi-synthetic, extended-spectrum penicillin belonging to the class of [[aminopenicillins]]. It is structurally derived by attaching specific R groups to the 6-aminopenicillanic acid nucleus, which broadens its antibacterial activity against specific gram-negative pathogens.

> [!warning] Diagram Alert
> Flowchart depicting the classification of beta-lactam antibiotics highlighting the aminopenicillin subgroup and their structural modifications

#### Mechanism of Action
*   **Target:** Penicillin-binding proteins (PBPs) located on the bacterial cell membrane.
*   **Action:** Binds to PBPs to inhibit the cross-linking (transpeptidation) of peptidoglycan chains.
*   **Result:** Disrupts bacterial cell wall synthesis, leading to a loss of cell wall integrity and eventual bacterial lysis (bactericidal action).

#### Antimicrobial Spectrum
Amoxicillin exhibits a broad spectrum of activity that includes typical gram-positive organisms and expanded gram-negative coverage.
*   **Gram-Positive Organisms:** Streptococcus pneumoniae (penicillin-susceptible strains), [[Streptococcus pyogenes]], and susceptible Enterococcus species (like Enterococcus faecalis). It is also highly active against [[Listeria monocytogenes]]. 
*   **Gram-Negative Organisms:** [[Haemophilus influenzae]], [[Escherichia coli]], and Proteus mirabilis. 

> ***Mnemonic for Amoxicillin's Extended Spectrum:*** 
> **HELP** destroys bacteria:
> **H** - Haemophilus influenzae
> **E** - Escherichia coli / Enterococci
> **L** - Listeria monocytogenes
> **P** - Proteus mirabilis

#### Pharmacokinetics: Amoxicillin vs. [[Ampicillin]]
Amoxicillin is often preferred over ampicillin for oral use due to superior pharmacokinetic properties.

| Feature | Amoxicillin | Ampicillin |
| :--- | :--- | :--- |
| **Oral Absorption** | Excellent and rapid | Incomplete and variable |
| **Effect of Food** | Does not interfere with absorption | Decreases absorption |
| **Dosing Frequency** | Typically 8 hourly (TDS) due to longer action | Typically 6 hourly (QID) |
| **GI Side Effects** | [[Acute Diarrhoeal Diseases\|Diarrhea]] is rare (due to complete absorption) | High incidence of diarrhea (unabsorbed drug alters gut flora) |
| **Protein Binding** | Less protein bound | Higher protein binding |

#### Clinical Uses & Indications
*   **Respiratory Tract Infections:** Highly effective for upper and lower respiratory infections such as [[acute otitis media]], sinusitis, epiglottitis, acute exacerbations of chronic bronchitis, and community-acquired pneumonia. 
*   **Prophylaxis for Bacterial Endocarditis:** Recommended as the drug of choice for high-risk patients (e.g., those with valvular heart disease) undergoing dental procedures.
*   **[[Peptic Ulcer Disease]]:** A key component in multi-drug regimens for the eradication of [[Helicobacter pylori]]. Common triple therapy includes a proton pump inhibitor + Amoxicillin + [[Clarithromycin]].
*   **Urinary Tract Infections:** Useful for infections caused by susceptible Enterobacteriaceae and Enterococci, though resistance limits its empiric use without a beta-lactamase inhibitor.
*   **Salmonella gastroenteritis and [[Typhoid fever]]:** Used in susceptible strains.

#### Resistance and Beta-Lactamase Inhibitors
Amoxicillin is susceptible to destruction by beta-lactamases (penicillinases) produced by resistant bacteria such as methicillin-sensitive Staphylococcus aureus (MSSA), [[Moraxella catarrhalis]], and resistant strains of Haemophilus influenzae. 
*   **Combination Therapy:** To combat this, amoxicillin is co-formulated with [[clavulanic acid]] (a beta-lactamase inhibitor). 
*   This combination greatly broadens its spectrum to include beta-lactamase producing pathogens and anaerobes.

#### Adverse Effects
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity Reactions]]:** Ranges from mild maculopapular rash to severe [[anaphylaxis]], bronchospasm, and [[Postural Hypotension|hypotension]]. It is contraindicated in patients with severe penicillin allergy.
*   **Gastrointestinal Upset:** Nausea, vomiting, and non-specific abdominal discomfort, though less severe than ampicillin.
*   **Superinfections:** Broad-spectrum use increases the risk of opportunistic infections such as vaginal candidiasis or Clostridium difficile infection.

#### Dosage and Administration
*   **Standard Adult Dose:** 250 to 500 mg orally three times a day (TDS).
*   **Pediatric Acute Otitis Media:** Empirical treatment uses higher doses of 80 to 90 mg/kg/day due to increasing prevalence of penicillin-resistant pneumococci.
*   **Helicobacter pylori eradication:** 1 gram orally twice a day (BD) as part of standard triple or sequential therapy.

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
