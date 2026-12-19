---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 603
---

# Chlamydiasis

### Chlamydiasis: Genitourinary Infections

**Chlamydiasis** is one of the most common sexually transmitted infections (STIs) globally, predominantly caused by ***[[Chlamydia trachomatis]]***. It is a major cause of nongonococcal urethritis (NGU) and is characterized by a high rate of asymptomatic carriage, particularly in females. 

#### Etiology and Microbiology
*   ***Chlamydia trachomatis*** is a small, round-to-ovoid obligate intracellular bacterium.
*   It acts as an **energy parasite**, depending entirely on the host cell for [[adenosine triphosphate]] (ATP) and nicotinamide adenine dinucleotide (NAD+).
*   The cell envelope features a double lipid bilayer similar to gram-negative bacteria, but it lacks detectable peptidoglycan. Consequently, it does not stain with the Gram stain and is inherently resistant to beta-lactam antibiotics like penicillin.
*   It possesses [[ribosomes]] and synthesizes its own proteins, making it susceptible to protein synthesis inhibitors like macrolides and [[tetracyclines]].

#### The Unique Life Cycle
The organism exhibits a unique, biphasic replication cycle involving two morphologically distinct forms.

> [!warning] Diagram Alert
> schematic representation of the chlamydial life cycle showing the transition from the extracellular elementary body to the intracellular reticulate body within a host cell vacuole

| Feature | Elementary Body (EB) | Reticulate Body (RB) |
| :--- | :--- | :--- |
| **Location** | Extracellular | Intracellular (within cytoplasmic vacuoles) |
| **Infectivity** | Highly infectious, | Noninfectious, |
| **Metabolism** | Metabolically inert | Metabolically active, |
| **Function** | Promotes [[Phagocytosis\|phagocytosis]] into host cells; prevents phagolysosome fusion | Divides repeatedly by binary fission to form an inclusion body, |

#### Clinical Manifestations

**1. Nongonococcal Urethritis and Cervicitis (Serotypes D–K)**
*   **Incubation Period:** Averages 2 to 3 weeks, which is notably longer than that of [[gonorrhea]].
*   **In Males:** The [[urethra]] is the primary site of infection. It presents as dysuria and a urethral discharge that tends to be more mucoid and contains fewer pus cells compared to [[gonococcal urethritis]]. If untreated, infection can ascend to involve the epididymis.
*   **In Females:** Commonly presents as cervicitis or [[urethritis]], but over 50% of cases are completely asymptomatic. 
*   **Complications:** Ascension into the upper reproductive tract causes [[pelvic inflammatory disease]] (PID), involving the [[fallopian tubes]] and adjacent tissues. Chronic or repeated infections frequently lead to severe sequelae including infertility and ectopic pregnancies.

**2. [[Lymphogranuloma Venereum]] (LGV) (Serotypes L1, L2, L3)**
*   A distinct, more invasive sexually transmitted disease caused by specific serovars.
*   Characterized initially by a painless, transient genital ulcer.
*   Progresses to involve regional [[lymph nodes]], forming painful, swollen inguinal buboes.

**3. Co-infections and Neonatal Transmission**
*   **Co-infection:** High rate of simultaneous infection with ***[[Neisseria gonorrhoeae]]***.
*   **Neonatal transmission:** Infants born to genitally infected mothers can acquire the infection during passage through the birth canal, developing [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis|inclusion conjunctivitis]] or infant pneumonia syndrome.

#### Laboratory Diagnosis
Culturing is difficult because the organism requires living cells, but several rapid and highly specific alternative methods are employed:

*   **Nucleic Acid Amplification Tests (NAAT):** Methods like [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) are currently the diagnostic assays of choice. They are the most sensitive and specific tools for detecting chlamydial DNA in clinical specimens (such as first-catch urine or endocervical swabs).
*   **Direct Microscopic Examination:** Direct fluorescent antibody staining of scrapings can reveal characteristic cytoplasmic inclusions.
*   **Staining Techniques:** Because *C. trachomatis* inclusions contain a glycogen matrix, they can be uniquely stained with Lugol's iodine (unlike other Chlamydia species). 
*   **Culture:** Previously the gold standard. Cultivation requires specialized cell lines such as the McCoy cell line or HeLa cell line. 

#### Treatment and Prevention
Due to the lack of a traditional cell wall, standard beta-lactam antibiotics are completely ineffective. 

*   **Primary Therapy:** [[Azithromycin]] (1 g oral single dose) or [[Doxycycline]] (twice daily for 7 days) are the drugs of choice for uncomplicated genital infections.
*   **Alternative Therapy:** [[Erythromycin]] or [[Levofloxacin]] can also be used. Erythromycin is specifically preferred for young children and pregnant women to avoid tetracycline-induced bone and teeth abnormalities. 
*   **Empiric Dual Therapy:** Because chlamydial infection frequently coexists with gonorrhea, patients presenting with NGU are routinely treated for both pathogens (e.g., ceftriaxone plus doxycycline).
*   **Prevention:** Management must include treatment of all sexual partners to prevent 'ping-pong' reinfections, along with the promotion of barrier contraceptives. 

> **Mnemonic for Chlamydia properties: C-L-E-A-N**
> **C**o-infection with *Gonococcus* is common.
> **L**acks detectable peptidoglycan.
> **E**lementary body = Extracellular & Enters the cell; Reticulate body = Replicates.
> **A**zithromycin is the drug of choice.
> **N**AAT is the best diagnostic test.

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
