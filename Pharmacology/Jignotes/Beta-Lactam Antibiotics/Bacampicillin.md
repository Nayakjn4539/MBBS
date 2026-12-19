---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 946
---
# Bacampicillin

*Disclaimer: The detailed pharmacological profile below includes external medical knowledge that you may want to independently verify, as the provided reference materials solely discuss the legal classification of this drug.*

### Overview of Bacampicillin
Bacampicillin is a semi-synthetic, broad-spectrum beta-lactam antibiotic. It is an orally active prodrug of [[ampicillin]], belonging to the aminopenicillin class. 

### Mechanism of Action
*   **Prodrug Conversion:** After oral administration, bacampicillin is highly lipophilic and rapidly absorbed. It is subsequently hydrolyzed by tissue and blood esterases into the active antimicrobial moiety, ampicillin.
*   **Target Binding:** The active ampicillin binds to specific penicillin-binding proteins (PBPs) located inside the bacterial cell wall.
*   **Inhibition of Synthesis:** It inhibits the third and final transpeptidation stage of bacterial cell wall synthesis by halting peptidoglycan cross-linking.
*   **Bactericidal Effect:** Structural integrity is lost, and cell lysis is mediated by bacterial cell wall autolytic enzymes such as autolysins.

> [!warning] Diagram Alert
> Flowchart demonstrating the oral absorption of Bacampicillin, enzymatic cleavage by esterases into active Ampicillin, and its subsequent binding to Penicillin-Binding Proteins (PBPs) leading to bacterial cell lysis

### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Highly and rapidly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. |
| **Bioavailability** | Significantly higher oral bioavailability compared to standard oral ampicillin. |
| **Metabolism** | Hydrolyzed completely in the [[intestinal mucosa]] and blood to ampicillin, acetaldehyde, and carbon dioxide. |
| **Excretion** | Primarily excreted unchanged (as ampicillin) by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]] and [[tubular secretion]]. |

### Antimicrobial Spectrum
The antibacterial spectrum is identical to that of ampicillin. It covers non-beta-lactamase producing organisms:
*   **Gram-positive bacteria:** *Streptococcus pneumoniae*, *Enterococcus faecalis*, *[[Listeria monocytogenes]]*.
*   **Gram-negative bacteria:** *[[Haemophilus influenzae]]*, *[[Neisseria gonorrhoeae]]*, *[[Escherichia coli]]*, *Proteus mirabilis*, *[[Enteric Fever|Salmonella]]* species.

### Clinical Indications
Used primarily for treating susceptible bacterial infections, including:
1.  **Upper and lower respiratory tract infections** (e.g., pharyngitis, tonsillitis, bronchitis, [[pneumonia]]).
2.  **Urinary tract infections** (UTIs) caused by susceptible Enterobacteriaceae.
3.  **Skin and soft tissue infections**.
4.  **Uncomplicated gonorrhea**.

### Advantages Over Ampicillin
*   **Better Absorption:** The esterification makes the molecule more lipophilic, leading to faster and nearly complete absorption.
*   **Lower GI Toxicity:** Because it is almost completely absorbed in the upper gastrointestinal tract, very little unabsorbed drug reaches the lower bowel. This drastically minimizes the alteration of normal [[Intestinal Bacterial Flora|intestinal flora]] and lowers the incidence of antibiotic-associated diarrhea.
*   **Convenient Dosing:** Can be administered twice daily (BID) compared to the four-times-daily (QID) dosing often required for ampicillin.

### Adverse Effects
*   **Gastrointestinal:** Nausea, vomiting, epigastric distress (less frequent than ampicillin).
*   **Dermatological:** Maculopapular rash (common with aminopenicillins, especially in patients with [[infectious mononucleosis]]), [[urticaria]].
*   **Hypersensitivity:** [[Anaphylaxis]], [[angioedema]] (strict cross-reactivity exists with other [[penicillins]] and cephalosporins).

### Legal and Regulatory Status
*   According to medication dispensing rules, bacampicillin is classified as a **Schedule H drug**.
*   **Label Warning:** The packaging must clearly display the warning: *"To be sold by retail on the prescription of a Registered Medical Practitioner only"*.
*   **Symbol:** The symbol **Rx** must be printed prominently on the left-hand top corner of the label.

### Mnemonic for Aminopenicillins (Ampicillin & Prodrugs)
**"AMPed up coverage"**
*   **A** - **Ampicillin** (and its prodrugs like Bacampicillin)
*   **M** - **Maculopapular rash** (classic side effect)
*   **P** - **Prodrugs** available to improve oral absorption 
*   **e** - **Enterococcus** and **Escherichia coli** coverage
*   **d** - **[[Acute Diarrhoeal Diseases|Diarrhea]]** is a common side effect (but decreased by using Bacampicillin)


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
