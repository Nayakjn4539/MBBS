---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 969
---

# Doripenem

### Doripenem Overview
Doripenem is a potent, ultra-broad-spectrum antimicrobial agent that belongs to the Carbapenems subclass of beta-lactam antibiotics. Along with other agents in its class such as [[Imipenem]], [[Meropenem]], [[Ertapenem]], and [[Faropenem]], it serves as a critical reserve drug for severe, hospital-acquired, and multidrug-resistant bacterial infections. 

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of beta-lactam antibiotics binding to penicillin-binding proteins leading to bacterial cell lysis

### Mechanism of Action
Like all beta-lactam antibiotics, Doripenem works by targeting the structural integrity of the bacterial cell.
1. **Target Binding:** The drug binds to specific penicillin-binding proteins (PBPs) located on the bacterial cell membrane.
2. **Inhibition of Synthesis:** By binding to PBPs, it disrupts the cross-linking of the peptidoglycan layer, preventing bacterial cell wall synthesis.
3. **Cell Death:** The lack of a structurally sound cell wall leads to cell lysis and death, making Doripenem a drug with potent bactericidal activity.

### Antimicrobial Spectrum
As a member of the Carbapenems, Doripenem shares a famously broad spectrum of activity, offering excellent coverage against a wide variety of pathogens. 

| Organism Category | Susceptible Pathogens Covered | Notable Exceptions/Resistances |
| :--- | :--- | :--- |
| **Gram-positive bacteria** | Streptococci (including penicillin-resistant strains), Staphylococci (penicillinase-producing), Enterococcus faecalis, Listeria | Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections\|MRSA]]), Vancomycin-resistant enterococci (VRE) |
| **Gram-negative bacteria** | Enterobacteriaceae, [[Pseudomonas aeruginosa]], [[Acinetobacter Infections\|Acinetobacter]] | Some emerging carbapenemase-producing Enterobacteriaceae |
| **Anaerobic organisms** | Highly susceptible to most anaerobes, including Bacteroides fragilis | - |

*Note: Carbapenems are highly resistant to hydrolysis by most typical beta-lactamases, giving them an edge in treating resistant Gram-negative infections.*

### Pharmacokinetics and Administration
* **Route of Administration:** It is administered via the intravenous route (IV) usually for severe, hospitalized cases. It is not absorbed orally.
* **Distribution:** It distributes widely into body tissues and fluids, providing excellent coverage for deep-seated infections.
* **Elimination:** Doripenem is cleared primarily through the kidneys. 
* **Clinical Adjustment:** Because of its renal clearance, the dosage must be carefully modified and monitored in patients presenting with renal insufficiency or [[Acute renal failure|renal failure]].

### Adverse Effects
Doripenem is generally well-tolerated, but it shares the potential adverse effect profile of the Carbapenems class:
* **Gastrointestinal Issues:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] are the most common untoward reactions.
* **Neurological Toxicity:** There is a risk of developing [[seizures]]. This risk is heavily dose-dependent and is particularly elevated in patients with underlying central nervous system lesions or uncorrected renal insufficiency. *(Note: Imipenem typically carries the highest seizure risk among carbapenems).*
* **Allergic Reactions:** Patients can develop [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] (e.g., macular skin rashes, [[anaphylaxis]]). Patients who have documented severe, immediate-type allergic reactions to other beta-lactam antibiotics (like [[penicillins]] or cephalosporins) may experience cross-reactivity, though most patients with mild penicillin allergies can safely receive carbapenems.

### Mnemonic for Carbapenem Drugs
To remember the primary drugs in the Carbapenems class, remember the phrase: **"I M E D" (I Medicate)**!
* **I** - Imipenem
* **M** - Meropenem
* **E** - Ertapenem
* **D** - Doripenem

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
