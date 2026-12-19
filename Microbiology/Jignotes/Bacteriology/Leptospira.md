---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 162
---

# Leptospira

### Classification
*Leptospira* belongs to the order *Spirochaetales* and the family *Leptospiraceae*. 
*   **Species**: It comprises two primary species: *[[Leptospirosis\|Leptospira interrogans]]* (pathogenic to humans) and *Leptospira biflexa* (environmental saprophyte).
*   **Serogroups**: Pathogenic strains are antigenically complex and classified into over 25 serogroups based on their surface *lipopolysaccharide* (*LPS*) antigens.

### Morphology
*   **Structure**: *Leptospira interrogans* are extremely thin, long, flexible, and spirally coiled *spirochetes* measuring 6-20 µm in length and 0.1 µm in width. 
*   **Appearance**: They are tightly and regularly coiled with characteristic hooked ends that resemble an *umbrella handle* or a shepherd's crook. 
*   **Motility**: They are highly motile organisms with a rapid, corkscrew-like motion.
*   **Visualization**: Because they are too slender to be seen with standard light microscopy and take up *Gram stain* poorly, they must be visualized using *dark ground microscopy* (*DGM*), *phase contrast microscopy*, or *silver impregnation staining*.

> [!warning] Diagram Alert
> Schematic diagram of Leptospira interrogans showing tightly coiled spirals with characteristic hooked ends resembling an umbrella handle or shepherd's crook under dark ground microscopy

### Epidemiology and Transmission
*   **Reservoir**: *[[Leptospirosis]]* is primarily a zoonotic infection. A wide variety of wild and domestic animals (such as rats, dogs, cattle, and pigs) act as reservoirs.
*   **Shedding**: The organisms localize in the kidneys of infected animals and are shed in large numbers via *animal urine*.
*   **Mode of Infection**: Humans are accidental hosts. Infection occurs through direct contact with infected animal urine or ingestion/exposure to contaminated water, soil, or food. The *spirochetes* can enter the human body via mucous membranes, intact conjunctiva, or minor skin abrasions. They can survive for several weeks in stagnant water environments.

### Clinical Manifestations
The disease caused by *Leptospira* is globally recognized under several local names, including *Weil's disease*, *marsh fever*, *swineherd's disease*, and *infectious jaundice*. The illness is typically biphasic.

| Feature | First Stage (Septicemic Phase) | Second Stage (Immune Phase) |
| :--- | :--- | :--- |
| **Duration** | 3–10 days | 10–30 days |
| **Pathogenesis** | *Spirochetes* actively multiply in the blood and *[[cerebrospinal fluid]]* (*[[Organization Of Nervous System\|CSF]]*). | Appearance of *IgM antibodies* and clearance from blood. Organisms localize in kidneys. |
| **Clinical Signs** | High-grade fever, severe *myalgia*, headache, *conjunctival suffusion*, abdominal pain, vomiting. | *Aseptic meningitis*, *[[Anterior Uveitis\|uveitis]]*, rash, peripheral neuropathy. |
| **Isolation Site** | *[[Methods for detection of bacteraemia\|Blood culture]]* and *CSF culture* | *Urine culture* |

**Severe Leptospirosis (*Weil's Disease*)**
This fulminant presentation is characterized by profound organ dysfunction.
*   **Hepatic involvement**: Severe *[[jaundice]]* with raised liver enzymes.
*   **Hemorrhagic complications**: *Pulmonary hemorrhage*, *petechiae*, *[[Hemorrhagic Disorders|purpura]]*, and *gastrointestinal hemorrhage*.
*   **Renal involvement**: Elevated serum urea and creatinine leading to *[[Acute renal failure|renal failure]]*.

> **Mnemonic for Severe Leptospirosis / Weil's Disease:** 
> **WEIL**
> **W**ater contamination (source of infection)
> **E**ye involvement (*conjunctival suffusion*)
> **I**cterus (*jaundice* from hepatic involvement)
> **L**oss of kidney function (*renal failure*)

### Laboratory Diagnosis
*   **Specimen Collection**: 
    *   First week: *[[Blood]]* and *CSF*.
    *   Second week onwards (between 10-30 days): *Urine*.
*   **Microscopy**: Detection using *dark ground microscopy* or *phase contrast microscopy* to observe the characteristic hooked ends and corkscrew motility.
*   **Culture**: 
    *   *Leptospira* requires specialized semi-synthetic liquid media, most commonly *EMJH medium* (Ellinghausen, McCullough, Johnson, Harris), which contains an *albumin fatty acid supplement*. 
    *   Other media include *Korthof's medium* and *Fletcher's medium*.
    *   Growth appears as a dense ring just below the surface of the liquid medium, known as *Dinger's ring*.
    *   Cultures must be incubated at 25-30°C for 4 to 6 weeks.
*   **Serology (Antibody Detection)**:
    *   **Genus-specific tests**: Include *macroscopic slide agglutination test*, *latex agglutination test*, *[[Enzyme-Linked Immunosorbent Assay|ELISA]]*, and *immunochromatographic test*.
    *   **Serovar-specific test**: The *Microscopic agglutination test* (*MAT*) is the gold standard for confirmation. It tests acute and convalescent phase sera to demonstrate a rising antibody titer.
*   **Molecular Methods**: *[[PCR]]* detecting specific targets like 16S rRNA, 23S rRNA, or IS1533 genes.
*   **Clinical Guidelines**: *Faine's diagnostic criteria* is a WHO-approved scoring system combining clinical, epidemiological, and laboratory findings to diagnose *leptospirosis*.
*   **Nonspecific Findings**: Elevated *blood urea nitrogen*, serum creatinine, and *[[bilirubin]]* alongside urinary sediments containing leukocytes, erythrocytes, and granular casts.

### Treatment and Prevention
*   **Pharmacotherapy**:
    *   Mild cases: Oral *[[Doxycycline]]*.
    *   Severe cases (*Weil's disease*): Intravenous *[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]]*.
    *   Refractory to treatment during the second stage (immune phase) as tissue damage is largely immune-mediated.
*   **Prophylaxis and Prevention**:
    *   *[[Influenza#Chemoprophylaxis|Chemoprophylaxis]]* with *doxycycline* (200 mg once a week) is recommended for short-term anticipated exposures like fresh-water swimming or military training.
    *   Environmental control measures include general sanitation, strict *rodent control*, and avoidance of swimming in contaminated bodies of water.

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
