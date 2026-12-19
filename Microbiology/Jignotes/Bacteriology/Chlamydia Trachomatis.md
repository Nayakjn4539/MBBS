---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 163
---

# Chlamydia Trachomatis

### General Characteristics of Chlamydia trachomatis

*   **Gram-Staining Property:** Technically classified as a gram-negative bacterium (its cell envelope has two lipid bilayers), but it is *not* routinely stained by the Gram stain.
*   **Cell Wall:** Unique in that it lacks detectable peptidoglycan in its cell envelope.
*   **Obligate Intracellularity:** They are obligate intracellular parasites that rely completely on the host cell for survival.
*   **Energy Parasites:** They are unable to synthesize their own [[adenosine triphosphate]] (ATP) or regenerate nicotinamide adenine dinucleotide (NAD+), utilizing host coenzymes instead.
*   **Protein Synthesis:** Despite relying on the host for energy, they possess their own 70S [[ribosomes]] and synthesize their own proteins. 

> [!warning] Diagram Alert
> life cycle of chlamydia trachomatis showing the extracellular elementary body entering a host cell by phagocytosis and reorganizing into the intracellular reticulate body which multiplies and converts back into elementary bodies

### The Biphasic Life Cycle
Chlamydia trachomatis exhibits a unique life cycle characterized by two distinct morphological forms:

1.  **Elementary Body (EB):**
    *   *Role:* The infectious, extracellular form.
    *   *Features:* Tiny, condensed, and metabolically inert. 
    *   *Pathogenesis:* Binds to host cell glycolipid receptors and enters via receptor-mediated endocytosis/[[Phagocytosis|phagocytosis]]. Once inside, it prevents phagosome-lysosome fusion to avoid enzymatic destruction.
2.  **Reticulate Body (RB):**
    *   *Role:* The noninfectious, intracellular reproductive form.
    *   *Features:* Larger and metabolically active. 
    *   *Pathogenesis:* Reorganizes from the EB within the first 8 hours of infection. It divides repeatedly by binary fission within the cytoplasmic vacuole, eventually forming an inclusion body. 
3.  **Release:** After about 48 hours, the RBs condense back into new infectious EBs, which are released from the host cell via cytolysis, resulting in host cell death.

### Serotypes and Clinical Manifestations
The clinical diseases caused by Chlamydia trachomatis are strictly correlated with its specific serotypes, which are classified based on the major outer membrane protein (MOMP).

| Serotype | Clinical Disease | Key Features & Complications |
| :--- | :--- | :--- |
| **A, B, Ba, C** | [[Trachoma]] | A chronic keratoconjunctivitis that leads to corneal scarring and is a leading cause of preventable blindness worldwide. |
| **D through K** | Nongonococcal urethritis (NGU) & Oculogenital disease | **Men:** [[Urethritis]], epididymitis, [[proctitis]]. <br>**Women:** Cervicitis, urethritis, [[salpingitis]], [[pelvic inflammatory disease]] (PID). Can lead to ectopic pregnancy and infertility. <br>**Neonates:** [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis\|Inclusion conjunctivitis]] (ophthalmia neonatorum) and infant pneumonia syndrome acquired during passage through the birth canal. |
| **L1, L2, L3** | [[Lymphogranuloma venereum]] (LGV) | Characterized by a small, painless genital ulcer that is often unnoticed, followed later by severe, painful swelling of the lymph nodes (inguinal buboes). |

> **Mnemonic for Chlamydia Serotypes:**
> *   **A, B, C** = **A**frica, **B**lindness, **C**hildren (Trachoma)
> *   **D to K** = **D**ick to **K**oochie (Venereal transmission: Urethritis, Cervicitis, PID, neonatal infections)
> *   **L1, L2, L3** = **L**ymph nodes (Lymphogranuloma venereum)

### Laboratory Diagnosis

*   **Specimen Collection:** Because the organism is intracellular, firm scraping or swabbing of the infected site (urethra, cervix, conjunctiva) is required to collect epithelial cells. First-catch morning urine is also highly effective for genitourinary screening.
*   **Microscopy and Staining:**
    *   *Does not Gram stain.*
    *   **Direct fluorescent antibody (DIF) staining:** Used for direct visualization of the cytoplasmic inclusion body.
    *   **Lugol's iodine:** *C. trachomatis* inclusions contain a dense [[glycogen]] matrix that stains dark brown with iodine (this differentiates it from other *Chlamydia* species).
    *   Other histological stains: Castaneda stain, Machiavello stain, Gimenez stain, and Giemsa stain.
    *   *Pathology Eponyms:* The inclusion bodies are specifically termed the **Halberstaedter-Prowazek body** in Trachoma, and the **Miyagawa corpuscle** in LGV.
*   **Molecular Methods:**
    *   **Nucleic acid amplification tests (NAAT):** Includes PCR, LCR, and TMA. This is the **gold standard** for diagnosis due to its exceptionally high sensitivity and specificity.
*   **Culture:**
    *   Historically the gold standard but labor-intensive. 
    *   Requires live tissue cultures utilizing the **McCoy cell line** or **HeLa cell line**.
*   **Antigen and Serology:**
    *   Enzyme immunoassay (EIA) can detect chlamydial lipopolysaccharide (LPS) antigens.
    *   Micro-immunofluorescence (MIF) is useful for diagnosing systemic infections like LGV or infant pneumonia.

### Treatment and Prevention

*   **First-Line Pharmacotherapy:** 
    *   **[[Azithromycin]]** (1g single oral dose; excellent for compliance).
    *   **[[Doxycycline]]** (100mg twice daily for 7 days).
*   **Alternative Therapy:** **[[Erythromycin]]** is the drug of choice for small children and pregnant women (since tetracyclines affect bone and teeth development).
*   **Co-infection Management:** Patients are frequently co-infected with *Neisseria gonorrhoeae*. Empiric therapy for both organisms (e.g., adding **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]** to the regimen) is standard clinical practice.
*   **Exam Trap Alert:** Beta-lactam antibiotics (like **penicillin** and **cephalosporins**) are *ineffective* against Chlamydia because the organism lacks detectable peptidoglycan in its cell wall for the drug to target.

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
