---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1359
---


> *Note: The specific details regarding biguanide antiseptics are not present in the provided sources. The following comprehensive information is drawn from external medical knowledge, which you may want to independently verify.*

# Biguanide (Antiseptics)

### Overview
Biguanide compounds are widely used as antiseptics and disinfectants in clinical practice. The most important and widely used prototype drug in this class is Chlorhexidine. Other agents include Polyhexamethylene biguanide (PHMB). They are highly effective, broad-spectrum agents favored for their persistent action and low systemic toxicity. 

### Mechanism of Action
Chlorhexidine and other biguanides are highly cationic (positively charged). They exert their antibacterial action through a sequential mechanism based on their concentration:
1. **Binding:** The positively charged biguanide molecules strongly bind to the negatively charged [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]].
2. **Disruption:** This interaction disrupts the integrity of the [[cell membrane]].

| Concentration | Mechanism on Bacteria | Primary Effect |
| :--- | :--- | :--- |
| **Low Concentration** | Alters membrane permeability, causing leakage of low-molecular-weight intracellular components (like potassium and phosphorus). | Bacteriostatic |
| **High Concentration** | Penetrates the cell to cause precipitation and coagulation of cytoplasmic proteins and [[nucleic acids]]. | Bactericidal |

> [!warning] Diagram Alert
> flowchart showing mechanism of action of biguanides on bacterial cell membrane leading to leakage or coagulation based on concentration

### Antimicrobial Spectrum
* **Highly effective against:** Gram-positive bacteria (especially [[Staphylococcus aureus]]) and Gram-negative bacteria.
* **Moderately effective against:** Viruses (enveloped viruses) and fungi.
* **Ineffective against:** [[Spores#Bacterial Spores|Bacterial spores]] (not sporicidal) and [[Mycobacterium tuberculosis]].

### Pharmacokinetics and Chemical Properties
* **Residual Action:** Chlorhexidine strongly binds to the stratum corneum of the skin, providing a persistent antimicrobial effect (up to 6 hours) even after washing.
* **Inactivation:** Because biguanides are cationic, their activity is strongly neutralized by anionic detergents, soaps, and organic matter like pus or [[blood]]. 
* **Toxicity:** Absorption through intact skin and mucous membranes is minimal, resulting in very low systemic toxicity.

### Clinical Uses
* **Surgical scrub and Hand wash:** Formulated as 4% chlorhexidine gluconate for preoperative hand preparation for surgical teams.
* **Patient Skin Preparation:** Used prior to invasive procedures or surgeries to sterilize the surgical site.
* **Oral hygiene:** Formulated as 0.12% or 0.2% mouthwash for the prevention and treatment of [[gingivitis]], dental plaque control, and aphthous ulcers.
* **Catheter site care:** Used to clean central venous line sites to prevent catheter-related bloodstream infections.
* **Obstetric and Gynecological Procedures:** Used as an antiseptic obstetric cream.

### Adverse Effects and Contraindications
* **Oral Cavity Effects:** Prolonged use of chlorhexidine mouthwashes causes brownish discoloration of teeth and tongue, and alteration of taste ([[dysgeusia]]).
* **[[Ototoxicity]]:** Can cause sensorineural deafness if it enters the middle ear. **Contraindicated** in patients with a ruptured tympanic membrane.
* **Ocular toxicity:** Direct instillation into the eyes can cause severe corneal damage and [[conjunctivitis]]. 
* **Hypersensitivity:** Contact [[Atopic Dermatitis|dermatitis]] and rare cases of [[anaphylaxis]] have been reported.

### Mnemonic
To easily remember the key facts about **CHLOR**hexidine, use this mnemonic:
* **C** - **C**ationic compound (neutralized by regular soaps)
* **H** - **H**and scrub (surgical) & **H**ygiene (oral mouthwashes)
* **L** - **L**ow concentration causes Leakage; High concentration causes coagulation
* **O** - **O**totoxic & **O**cular toxicity (keep away from ears and eyes)
* **R** - **R**esidual action (persists on the skin for hours)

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
