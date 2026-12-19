---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 897
---

# Clindamycin

### Overview and Classification
Clindamycin is a broad-spectrum antibiotic belonging to the lincosamides class. It was developed as a congener of lincomycin and has largely replaced it in clinical practice due to superior efficacy and a better pharmacokinetic profile.

### Mechanism of Action
*   **Target:** Clindamycin binds reversibly to the 50S ribosomal subunit of bacterial ribosomes.
*   **Effect:** It suppresses protein synthesis at the peptidyl transferase step.
*   **Activity Type:** It is primarily a bacteriostatic agent, though it may exhibit bactericidal activity against specific organisms depending on the drug concentration and the pathogen. 

> [!warning] Diagram Alert
> illustration showing a bacterial ribosome with clindamycin binding to the 50S subunit blocking the translocation of transfer RNA during protein synthesis

### Antimicrobial Spectrum
Clindamycin is active against a diverse range of pathogens but is notably ineffective against aerobic gram-negative bacilli and [[Clostridium difficile]]. 

| Category | Susceptible Organisms |
| :--- | :--- |
| **Gram-Positive Cocci** | [[Staphylococcus aureus]] (including [[Staphylococcal infections\|MRSA]]), Streptococcus pneumoniae, [[Streptococcus pyogenes]], and other Streptococcus species. |
| **Anaerobes** | Bacteroides fragilis, other Bacteroides species, and various gram-positive anaerobes like Actinomyces. *Note: Utility against gram-negative anaerobes is decreasing due to rising resistance*. |
| **Protozoa & Atypicals** | [[Toxoplasma gondii]], Pneumocystis jiroveci, [[Malaria\|Plasmodium falciparum]], and [[Babesia]]. |

**Mechanism of Resistance:** 
Resistance is typically mediated by ribosomal methylation at the binding site. Because clindamycin, macrolides (e.g., [[erythromycin]]), and streptogramin B share the same ribosomal binding site, bacteria often display cross-resistance to all three classes (known as MLS_B resistance). 

### Pharmacokinetics (ADME)
*   **Absorption:** Available in oral, intravenous (IV), intramuscular (IM), and topical formulations. It is well-absorbed orally, but oral administration is sometimes limited by gastrointestinal intolerance.
*   **Distribution:** It distributes exceptionally well into body fluids and tissues, notably achieving excellent concentrations in bone. However, it exhibits poor penetration into the [[cerebrospinal fluid]] (CSF) and does not cross the Blood-Brain Barrier well.
*   **Metabolism:** Undergoes extensive oxidative metabolism in the liver into active and inactive metabolites.
*   **Excretion:** Primarily excreted into the [[bile]] and urine. Because the urinary excretion of the active drug is low, it has limited clinical utility for treating [[Treatment of Urinary Tract Infections|urinary tract infections]].
*   **Dose Adjustments:** Accumulation can occur in patients with severe renal impairment or hepatic failure, necessitating cautious dosing and monitoring.

### Therapeutic Uses
Clindamycin is heavily utilized for anaerobic, bone, and skin infections, as well as an alternative agent in specific parasitic infections.

*   **Anaerobic Infections:** Used for [[lung abscess]], [[pelvic inflammatory disease]], and intra-abdominal infections (often combined with an aminoglycoside to cover aerobic gram-negative bacilli).
*   **Skin and Soft-Tissue Infections:** Effective for superficial and deep infections caused by Streptococcus species and MRSA. It is also a key drug for diabetic foot infections when combined with [[ciprofloxacin]].
*   **[[Toxic Shock Syndrome]]:** Strongly indicated because its inhibition of protein synthesis directly stops the production and release of bacterial toxins.
*   **[[Acne Vulgaris]]:** Topical preparations are widely used to control acne caused by Propionibacterium acnes.
*   **Opportunistic Infections in [[AIDS]]:**
    *   Combined with [[pyrimethamine]] for [[toxoplasmosis]].
    *   Combined with [[primaquine]] for Pneumocystis jirovecii Pneumonia.
*   **[[Malaria]] & [[Babesiosis]]:** Used in combination with [[quinine]] for severe or chloroquine-resistant falciparum malaria and babesiosis.
*   **[[Infective Endocarditis|Endocarditis]] Prophylaxis:** Used prior to dental procedures in patients with valvular defects who have severe allergies to penicillin.

### Adverse Effects
*   **Gastrointestinal Disturbances:** Nausea, vomiting, and non-infectious diarrhea are the most common side effects.
*   **[[Pseudomembranous Colitis]]:** This is the most feared complication, caused by the depletion of normal gut flora and subsequent overgrowth of the resistant organism Clostridium difficile, which releases damaging enterotoxins. 
    *   *Treatment:* Stop clindamycin immediately and treat with oral [[metronidazole]], oral [[vancomycin]], or fidaxomicin.
*   **Dermatological:** Skin rash and hypersensitivity reactions.
*   **Hepatic:** Potential for accumulation and toxicity in patients with hepatic failure.
*   **Local Reactions:** Intravenous injection can cause [[thrombophlebitis]].

### Drug Interactions
*   **Neuromuscular Blocking Agents:** Clindamycin inhibits the presynaptic release of [[acetylcholine]] and weakly blocks postjunctional receptors. It can significantly potentiate the effects of both depolarizing and competitive neuromuscular blockers.
*   **Macrolides and [[Chloramphenicol]]:** Due to overlapping binding sites on the 50S ribosomal subunit, concurrent use can lead to mutual antagonism and cross-resistance.

***

**Mnemonic to remember Clindamycin coverage and side effects:**
**"CLINDA"**
**C** - Clostridium difficile overgrowth (Pseudomembranous colitis)
**L** - Lung abscesses (and other above-the-diaphragm anaerobes)
**I** - Inhibits 50S protein synthesis
**N** - Neuromuscular blockade enhancement
**D** - Diabetic foot (when combined with quinolones)
**A** - Acne vulgaris (topical use)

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
