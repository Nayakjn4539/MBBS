---
status: pending
tags: []
subject: Pharmacology
topic: Tetracyclines And Chloramphenicol
up: 972
---

# Oxytetracycline

### Overview of Oxytetracycline

Oxytetracycline is a naturally occurring, first-generation broad-spectrum antibiotic belonging to the [[tetracyclines]] class. It is primarily a bacteriostatic agent derived through biosynthesis and is highly effective against a wide variety of microorganisms, including gram-positive bacteria, gram-negative bacteria, protozoa, spirochetes, mycobacteria, and atypical bacterial species.

### Mechanism of Action

Like all tetracyclines, oxytetracycline functions as a protein synthesis inhibitor.

*   **Target Site:** It binds reversibly to the 30S ribosomal subunit of the bacterial ribosome.
*   **Action:** It physically blocks the attachment of the aminoacyl-tRNA to the acceptor site (A-site) on the mRNA-ribosome complex.
*   **Result:** The addition of new amino acids to the growing peptide chain is halted, successfully inhibiting bacterial protein synthesis and replication.

> [!warning] Diagram Alert
> Mechanism of action of oxytetracycline binding to the 30S ribosomal subunit and blocking the A-site

### Classification of Tetracyclines

| Generation | Derivation | Examples |
| :--- | :--- | :--- |
| **First Generation** | Biosynthesis (Naturally occurring) | Oxytetracycline, [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]], Chlortetracycline, [[Demeclocycline]] |
| **Second Generation** | Semisynthetic | [[Doxycycline]], [[Minocycline]], Lymecycline, Methacycline |
| **Third Generation** | Synthetic (Glycylcyclines) | [[Tigecycline]] |

### Antimicrobial Spectrum & Clinical Indications

Oxytetracycline provides coverage across multiple hard-to-treat and atypical infections. It is clinically indicated for:

1.  **Atypical Bacterial Infections:**
    *   [[Mycoplasma pneumoniae]] (causing atypical pneumonia)
    *   [[Chlamydia trachomatis]] (causing [[lymphogranuloma venereum]], [[trachoma]], and urethritis)
    *   [[Rickettsiae]] (causing [[Rocky Mountain spotted fever]], [[scrub typhus]], and [[Q fever]])
2.  **Spirochetal Infections:**
    *   Borrelia species (causing [[Lyme disease]])
    *   [[Treponema pallidum]] (used as an alternative in [[syphilis]] for patients with a penicillin allergy)
3.  **Gram-Negative & Gram-Positive Pathogens:**
    *   [[Vibrio cholerae]] ([[cholera]])
    *   Brucella species ([[brucellosis]])
    *   [[Yersinia pestis]] ([[plague]])
    *   [[Acne Vulgaris|Propionibacterium acnes]] (used in the management of severe acne vulgaris)
4.  **Protozoal Infections:**
    *   Effective as an adjunct in treating Plasmodium species ([[malaria]]) and [[Entamoeba histolytica]] ([[amoebiasis]]).

### Pharmacokinetics and Dosage

*   **Standard Adult Dosage:** 250–500 mg administered orally every 6 to 8 hours.
*   **Absorption:** Oral absorption is significantly impaired by the presence of multivalent cations (such as [[calcium]], [[magnesium]], aluminum, and [[iron]]). 
*   **Administration Instruction:** Must not be taken with milk, dairy products, antacids, or iron supplements due to the formation of insoluble chelates that prevent gastrointestinal absorption.

### Adverse Effects

The adverse effect profile of oxytetracycline is consistent with the broader tetracycline class:

*   **Gastrointestinal Distress:** Nausea, vomiting, diarrhea, and esophageal ulceration (patients are advised to take the medication with plenty of water and remain upright).
*   **Skeletal and Dental Effects:** Strongly binds to calcium, leading to deposition in developing bones and teeth. Causes permanent yellow-brown tooth discoloration and enamel hypoplasia in children. It can also depress bone growth in fetuses and infants.
*   **Dermatological:** Causes severe phototoxicity, making patients highly susceptible to severe sunburns upon exposure to ultraviolet light.
*   **Neurological:** Can rarely cause pseudotumor cerebri (benign intracranial hypertension) presenting with headache and blurred vision.
*   **Renal Toxicity:** The use of expired or degraded oxytetracycline formulations directly causes tubular damage, known as Fanconi syndrome.
*   **Hepatic Toxicity:** High doses can cause [[Alcohol Toxicity|hepatotoxicity]], particularly in pregnant women. 
*   **Superinfections:** Broad-spectrum alteration of normal flora can lead to [[Candida albicans]] overgrowth (thrush, vulvovaginitis) and Clostridium difficile colitis.

> **Mnemonic for Tetracycline Adverse Effects: "CAPITAL"**
> *   **C**alcium binding (leads to yellow teeth & impaired bone growth)
> *   **A**ntacids & milk prevent absorption (due to chelation)
> *   **P**hotosensitivity
> *   **I**ntracranial hypertension (pseudotumor cerebri)
> *   **T**eratogenic
> *   **A**bdominal distress (nausea, vomiting, [[esophagitis]])
> *   **L**iver toxicity 
> *   *(Bonus: Expired pills = Fanconi syndrome)*

### Contraindications

*   **Pregnancy and Lactation:** Teratogenic effects regarding bone development and tooth calcification make it strictly contraindicated.
*   **Pediatric Patients:** Avoided in children under the age of 8 years due to the high risk of permanent tooth discoloration and bone growth restriction.
*   **Renal Impairment:** Requires dose adjustment or avoidance in significant renal dysfunction, as unchanged drug accumulates.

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
