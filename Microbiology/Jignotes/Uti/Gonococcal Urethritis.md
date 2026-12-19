---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 602
---

# Gonococcal Urethritis

### Etiology and Morphology
*   **Causative Agent:** [[Neisseria gonorrhoeae]] (commonly referred to as Gonococcus), which is an obligate human pathogen. 
*   **Morphology:** They are Gram-negative diplococci characteristically arranged in pairs with adjacent sides appearing flattened or concave, often described as having a pear, kidney bean, or seed-like shape.
*   **Microscopic Location:** In clinical samples of purulent material, they are predominantly found as intracellular bacteria engulfed within polymorphonuclear leukocytes (also known as pus cells or [[Leukocyte Classification#Neutrophils|neutrophils]]).

### Pathogenesis and Virulence Factors
*   **Pili (Fimbriae):** These surface appendages are the primary virulence factor. They facilitate initial adhesion to host [[Simple diffusion|epithelial cells]] and promote virulence by resisting [[Phagocytosis\|phagocytosis]] by host immune cells.
*   **IgA protease:** Secreted by the bacteria to degrade secretory IgA, facilitating the colonization of the mucosal surfaces.

### Clinical Manifestations
*   **Incubation Period:** Rapid onset, typically occurring within 48 hours of exposure. 
*   **Symptoms:**
    *   Severe dysuria (painful urination).
    *   Abundant, thick, and yellow purulent urethral discharge (classically described as "seed-resembling" or semen-like).
*   **Complications:** If the infection is left untreated, it can spread hematogenously, leading to Disseminated gonococcal infection (DGI). DGI commonly presents with complications such as polyarthritis and [[Infective Endocarditis|endocarditis]]. 

### Laboratory Diagnosis

> [!warning] Diagram Alert
> flowchart showing the diagnostic steps for gonococcal urethritis starting from specimen collection of urethral discharge, to gram stain microscopy, and final confirmation via selective culture and biochemical testing

*   **Specimen Collection:** Urethral discharge is collected directly from the site. A sterile Dacron swab or Rayon swab should be used, as calcium alginate and certain cotton swabs can be inhibitory or toxic to the pathogen. 
*   **Direct Microscopy:** A Gram stain of the urethral exudate is a rapid presumptive diagnostic tool. It reveals the characteristic intracellular Gram-negative diplococci packed inside polymorphonuclear leukocytes.
*   **Culture Methods:**
    *   *N. gonorrhoeae* is a fastidious organism requiring enriched media and a moist environment supplemented with 5-10% carbon dioxide at 35-36°C.
    *   **Chocolate agar:** A non-selective enriched medium used for cultivating the bacteria.
    *   **Selective Media:** To prevent the overgrowth of normal flora, selective media such as Thayer-Martin medium or Modified Thayer-Martin medium are heavily utilized. These media are enriched chocolate agars containing specific antibiotics ([[vancomycin]], [[colistin]], [[nystatin]], and sometimes [[trimethoprim]]) to suppress contaminants.
*   **Biochemical Identification:**
    *   **[[Biochemical Tests for bacterial Identification#Oxidase Test|Oxidase test]]:** Positive.
    *   **[[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]]:** Positive.
    *   **Sugar Fermentation:** The organism exclusively utilizes [[glucose]] but acts as a **non-maltose fermenter**. This is critical for differentiating it from other species.

### Gonococcal vs. Nongonococcal Urethritis (NGU)

| Feature | Gonococcal Urethritis | Nongonococcal Urethritis (NGU) |
| :--- | :--- | :--- |
| **Onset of Symptoms** | Acute, approx. 48 hours | Gradual, longer than 1 week (typically 2-3 weeks) |
| **Urethral Discharge** | Purulent discharge (thick, yellow/green) | Mucous to mucopurulent discharge (clear/watery) |
| **Gram Stain Findings** | Intracellular Gram-negative diplococci within neutrophils | Often shows sterile pyuria (numerous pus cells but no visible organisms) |
| **Common Etiologic Agents** | Neisseria gonorrhoeae | [[Chlamydia trachomatis]], Mycoplasma genitalium, Ureaplasma urealyticum, [[Trichomonas vaginalis]] |

### Treatment
*   **Primary Therapy:** [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] is the definitive drug of choice for the treatment of gonococcal infections. 
*   **Co-infection Management:** Because patients are frequently co-infected with Chlamydia trachomatis, standard medical protocol dictates treating both infections simultaneously. A combination regimen typically pairs ceftriaxone with either [[doxycycline]] or [[azithromycin]]. 

**Mnemonic for Neisseria Sugar Fermentation:**
*   **G**onococcus ferments **G**lucose only.
*   **M**eningococcus ferments **M**altose and Glucose.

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
