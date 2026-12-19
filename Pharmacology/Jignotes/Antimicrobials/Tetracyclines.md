---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 894
---

# Tetracyclines

Tetracyclines are a class of broad-spectrum, bacteriostatic antibiotics that inhibit bacterial protein synthesis. They are effective against a wide variety of organisms, including Gram-positive and Gram-negative bacteria, protozoa, spirochetes, mycobacteria, and atypical pathogens.

#### Classification
Depending on their source and pharmacokinetic properties, they are classified into three generations:

| Generation | Characteristics | Examples |
| :--- | :--- | :--- |
| **First Generation** | Naturally occurring (biosynthesis); short-acting. | [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]], Chlortetracycline, [[Oxytetracycline]], [[Demeclocycline]] |
| **Second Generation** | Semisynthetic; longer-acting and better oral bioavailability. | [[Doxycycline]], [[Minocycline]], Methacycline, Lymecycline |
| **Third Generation** | Synthetic glycylcyclines; designed to overcome classical resistance mechanisms; given IV only. | [[Tigecycline]] |

#### Mechanism of Action
*   **Target:** Bind reversibly to the 30S ribosomal subunit of the bacterial ribosome.
*   **Action:** They physically block the attachment of incoming aminoacyl-tRNA to the A site (acceptor site) on the mRNA-ribosome complex.
*   **Result:** This prevents the addition of new [[amino acids]] to the growing peptide chain, successfully inhibiting [[peptide bond formation]] and halting bacterial protein synthesis.

> [!warning] Diagram Alert
> mechanism of action showing tetracyclines binding reversibly to the 30S ribosomal subunit and blocking the aminoacyl-tRNA from binding to the A site of the mRNA-ribosome complex

#### Antimicrobial Spectrum & Clinical Uses
Tetracyclines are considered the drugs of choice (DOC) for numerous atypical and zoonotic infections. 

**Mnemonic to remember major indications:** **"VACUUM THe BedRoom"**
*   **V** - [[Vibrio cholerae]] ([[Cholera]])
*   **A** - [[Acne vulgaris]] (low dose Tetracycline or Minocycline)
*   **C** - [[Chlamydia trachomatis]] ([[Lymphogranuloma venereum]], [[trachoma]], [[urethritis]])
*   **U** - Ureaplasma urealyticum
*   **M** - [[Mycoplasma pneumoniae]] ([[Atypical pneumonia]])
*   **T** - [[Tularemia]]
*   **H** - [[Helicobacter pylori]] (part of quadruple therapy for [[peptic ulcer disease]])
*   **B** - [[Borrelia burgdorferi]] ([[Lyme disease]]) / [[Brucella]] species ([[Brucellosis]])
*   **R** - [[Rickettsial infections]] ([[Rocky Mountain spotted fever]], [[Scrub typhus]], [[Epidemic typhus]])

*Non-Antimicrobial Uses:*
*   **Syndrome of Inappropriate Antidiuretic Hormone (SIADH):** Demeclocycline is utilized because it acts as an ADH receptor antagonist in the collecting ducts of the [[kidney]], promoting water diuresis.

#### Pharmacokinetics (ADME)
*   **Absorption:** Highly impaired by multivalent cations ([[calcium]], [[magnesium]], aluminum, [[iron]]) due to the formation of insoluble chelates. They must not be co-administered with [[milk]], dairy products, antacids, or iron supplements.
*   **Distribution:** High volume of distribution with excellent tissue penetration. They easily cross the placenta and excrete into [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. They have a strong affinity for calcium and heavily deposit in newly formed bone and teeth.
    *   *Special Note:* Minocycline is highly lipid-soluble and penetrates well into saliva and tears, making it useful for eradicating the meningococcal carrier state.
*   **Excretion:** Most are excreted via the kidneys and require dose reduction in renal impairment.
    *   *Exceptions:* Doxycycline and Tigecycline are excreted primarily via the biliary tract into the feces and are absolutely safe in [[Acute renal failure|renal failure]].

#### Adverse Effects
**Mnemonic for Side Effects:** **"Tetra PACKET"**
*   **P** - Photosensitivity / Phototoxicity (most prominent with Demeclocycline and Doxycycline; patients must use sunscreen and avoid direct sunlight).
*   **A** - Anti-anabolic effect (inhibits host protein synthesis at high doses, leading to elevated blood urea nitrogen or [[uremia]]).
*   **C** - Calcium binding (causes permanent yellow-brown teeth discoloration and bone growth dysplasia in children).
*   **K** - Kidney damage (ingestion of expired Tetracyclines degrades into toxic byproducts, causing Fanconi syndrome, characterized by proximal tubular dysfunction).
*   **E** - [[Esophagitis]] and esophageal ulceration (especially if pills are taken without adequate water or just before bedtime).
*   **T** - [[Folate#Toxicity|Toxicity]] in pregnancy (high doses can cause severe [[Alcohol Toxicity|hepatotoxicity]] leading to acute yellow atrophy of the liver).

*Other Notable Side Effects:*
*   **Vestibular toxicity:** Manifests as [[vertigo]], [[tinnitus]], and ataxia (almost exclusively associated with Minocycline).
*   **Pseudotumor cerebri (Benign intracranial hypertension):** Presents with severe headache and blurred vision due to increased cerebrospinal fluid pressure.
*   **Superinfections:** Suppression of normal gut flora can lead to overgrowth of [[Candida albicans]] (oral thrush, vaginal candidiasis) or [[Clostridium difficile]] ([[pseudomembranous colitis]]).

#### Contraindications
*   **Pregnancy and Lactation:** Due to the risk of fetal hepatotoxicity, teratogenicity (bone deformities), and teeth discoloration.
*   **Children < 8 years of age:** Risk of permanent dental enamel hypoplasia and skeletal growth retardation.
*   **Renal Failure:** All Tetracyclines are contraindicated *except* Doxycycline and Tigecycline.

#### Mechanisms of Bacterial Resistance
Resistance is predominantly plasmid-mediated and occurs through three main pathways:
1.  **Efflux pumps:** The most common mechanism. Bacteria produce energy-dependent transport proteins that rapidly pump the drug out of the bacterial cell, decreasing intracellular accumulation.
2.  **Ribosomal protection proteins:** Bacteria synthesize proteins that alter the conformation of the ribosome or displace the bound antibiotic from the 30S ribosomal subunit, allowing [[translation]] to continue.
3.  **Enzymatic inactivation:** Rare production of enzymes that chemically modify and neutralize the antibiotic. 

*(Note: Tigecycline is structurally modified to evade classical efflux pumps and ribosomal protection mechanisms, retaining efficacy against many multidrug-resistant organisms like [[Staphylococcal infections|MRSA]] and VRE).*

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
