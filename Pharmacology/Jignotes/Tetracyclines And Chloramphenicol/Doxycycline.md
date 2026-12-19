---
status: pending
tags: []
subject: Pharmacology
topic: Tetracyclines And Chloramphenicol
up: 974
---

# Doxycycline

### Classification and General Properties
**Doxycycline** is a second-generation, semisynthetic member of the [[tetracyclines]] class of antimicrobials. It acts as a broad-spectrum, bacteriostatic protein synthesis inhibitor. 

*   **Key Distinguishing Feature:** Unlike other tetracyclines, doxycycline is the least nephrotoxic and is eliminated primarily via non-renal routes, making it the only tetracycline considered safe to use in patients with [[Acute renal failure|renal failure]]. 

> [!warning] Diagram Alert
> Flowchart comparing the renal vs. non-renal elimination pathways of various tetracyclines, highlighting Doxycycline's safety in renal impairment

### Mechanism of Action
*   Doxycycline readily penetrates the bacterial cell wall and binds reversibly to the **30S ribosomal subunit** of the bacteria.
*   It specifically blocks the **A-site** (acceptor site), which prevents the binding of aminoacyl-tRNA to the mRNA-ribosome complex.
*   This blockade halts the addition of amino acids to the growing peptide chain, successfully inhibiting bacterial protein synthesis.

### Pharmacokinetics
*   **Absorption:** Highly absorbed orally. Its oral bioavailability is excellent compared to older generations.
*   **Distribution:** Widely distributed in body tissues and fluids, with good intracellular penetration.
*   **Excretion:** Eliminated primarily via feces (gastrointestinal excretion) and bile, not significantly concentrated in the urine. 

### Therapeutic Uses
Doxycycline is highly versatile and is the [[Drugs for Threadworm#Drug of Choice|drug of choice]] (DOC) or a first-line alternative for several unique and atypical infections.

**1. Zoonotic and Rickettsial Infections**
*   **[[Rocky Mountain spotted fever]] (RMSF)**, [[epidemic typhus]], murine typhus, and [[scrub typhus]]: Doxycycline is the definitive DOC for adults and children (even those < 9 years of age, where the risk of dental staining is outweighed by the risk of mortality).
    *   *Note on Scrub Typhus:* Used alone for mild-to-moderate disease; combined with [[Azithromycin]] for severe cases.
*   **[[Lyme disease]]** (caused by *[[Borrelia burgdorferi]]*): First-line therapy.
*   **[[Ehrlichiosis]]** and **Anaplasmosis**: DOC for all ages.
*   **[[Brucellosis]]**: Highly effective when combined with [[rifampin]] or [[streptomycin]].
*   **[[Tularemia]]**: Used as an effective treatment option.
*   **[[Anthrax]]**: Indicated for both prevention and treatment of bioterrorism exposures (requires 60 days of therapy).

**2. Atypical Pneumonias and STDs**
*   **[[Atypical pneumonia]]**: Excellent activity against *[[Mycoplasma pneumoniae]]* and *Chlamydia pneumoniae*.
*   **[[Sexually Transmitted Diseases]] (STDs)**:
    *   *[[Chlamydia trachomatis]]*: Highly effective for nonspecific urethritis and [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis|inclusion conjunctivitis]].
    *   *[[Lymphogranuloma venereum]] (LGV)*: 100 mg oral b.d. for 3 weeks.
    *   *[[Granuloma inguinale]]*: 100 mg oral b.d. for 3 weeks.

**3. Malaria**
*   **Treatment**: Used in combination with [[quinine]] to treat chloroquine-resistant *[[Malaria|Plasmodium falciparum]]*.
*   **Malaria prophylaxis**: Given as 100 mg/day. Administration begins 1 to 2 days before travel to an endemic area and continues daily until 4 weeks after leaving.

**4. Other Significant Indications**
*   **[[Cholera]]**: Given to reduce stool volume and eradicate the organism.
*   **Plague prophylaxis**: Post-exposure prophylaxis.
*   **Skin and soft-tissue infections**: Used in outpatient empiric therapy for methicillin-resistant Staphylococcus aureus (MRSA) infections.
*   **[[Acne vulgaris]]**: Low doses are utilized to inhibit *Propionibacteria*, thereby preventing the formation of irritant free fatty acids.

### Adverse Effects
The side effect profile of doxycycline shares many traits with the general tetracyclines class:
*   **Photosensitivity**: Pronounced exaggerated sunburn upon exposure to UV light.
*   **Gastrointestinal Distress & [[Esophagitis]]**: Can cause pill-induced esophageal ulceration; patients are advised to take the medication with plenty of water and remain upright.
*   **Dental and Skeletal Effects**: Reversibly binds to calcium. In children, it can cause yellow-brown tooth discoloration and transient inhibition of bone growth.
*   **Superinfections**: Disruption of normal flora can lead to *[[Candida Albicans|Candida]]* overgrowth (e.g., vaginal candidiasis) or *[[Clostridium difficile]]* colitis.

*(Note: Unlike outdated tetracyclines, doxycycline is not typically associated with Fanconi syndrome from expired drug degradation products, nor does it cause acute renal failure)*.

### Contraindications and Precautions
*   **Pregnancy**: Contraindicated due to risk of teratogenic bone/teeth effects on the fetus.
*   **Children < 8 years old**: Generally contraindicated to prevent tooth staining and bone growth impairment, *except* in life-threatening emergencies like Rocky Mountain spotted fever and anthrax where it remains the DOC.
*   **Drug Interactions**: Absorption is severely impaired by the co-administration of antacids, dairy products, and iron supplements (multivalent cations form non-absorbable chelates).

### Helpful Mnemonics

**Mnemonic for Doxycycline Indications: "My Pink Rec"**
*   **My** = Mycoplasma (STDs and pneumonia)
*   **P** = Plague prophylaxis
*   **i** = (Filler)
*   **n** = (Filler)
*   **k** = (Filler)
*   **R** = Rickettsia (RMSF, Scrub typhus)
*   **e** = (Filler)
*   **c** = Chlamydia / Cholera

**Mnemonic for Tetracyclines Adverse Effects: "Tetra PACKET"**
*   **P** = Photosensitivity
*   **A** = Acute renal failure (*Except Doxycycline!*)
*   **C** = Calcium binding (bone growth suppression)
*   **K** = Kidney issues / expired drug causes Fanconi syndrome
*   **E** = Esophagitis
*   **T** = Teeth discoloration (yellow/brown)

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
