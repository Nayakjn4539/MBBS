---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 146
---

# Bartonella Henselae

#### Overview and Morphology
*   **Organism Type:** Gram-negative rod (bacillus) that is highly pleomorphic.
*   **Growth Characteristics:** It is a highly fastidious organism, slow-growing, and functions as a facultative intracellular parasite.
*   **Pathogenic Feature:** Possesses a unique ability to invade mammalian cells and red blood cells (RBCs).

#### Transmission and Epidemiology
*   **Reservoir:** Domestic and wild cats (felines) act as the primary reservoir.
*   **Vector:** Cat fleas (*Ctenocephalides felis*) are associated with cat-to-cat transmission, but they are generally not considered the primary vector for cat-to-human transmission.
*   **Human Transmission:** Usually transmitted to humans via a **cat scratch** or **cat bite**. The organism is carried primarily on the paws of cats, hence the name of the classic disease it causes.

#### Clinical Manifestations
The clinical presentation of a Bartonella henselae infection depends heavily on the immune status of the host.

| Immune Status | Disease / Syndrome | Clinical Features |
| :--- | :--- | :--- |
| **Immunocompetent host** | **[[Bartonella Henselae\|Cat-scratch disease]]** | A localized infection characterized by a primary cutaneous papule or pustule at the site of the scratch, followed by tender, regional lymphadenopathy (swollen lymph nodes). |
| **Immunocompromised host** (e.g., [[AIDS]] patients) | **Bacillary angiomatosis** | An angioproliferative disorder causing lesions of the small [[blood vessels]] of the skin and visceral organs. Appears as vascular, tumor-like red/purple skin nodules. |
| **Immunocompromised host** | **Bacillary peliosis** | Another angioproliferative disorder resulting in blood-filled cystic spaces, primarily involving the liver (peliosis hepatis), [[spleen]], and [[lymph nodes]]. |
| **Any host** (Rare) | **Bacteremia** and **[[Infective Endocarditis\|Endocarditis]]** | Systemic spread and infection of the heart valves, often presenting as culture-negative endocarditis. |

#### Laboratory Diagnosis
Because the organism is notoriously fastidious, diagnosis often relies on special stains, serology, or molecular techniques rather than routine culture methods.
*   **Microscopy:** The Warthin-Starry silver nitrate stain or immunofluorescence staining is utilized to detect the bacilli in lymph node smears or tissue biopsies.
*   **Culture:** Can be cultivated on blood agar incubated at 37°C in the presence of 5% CO2. Growth is exceedingly slow, requiring 12 to 15 days, and sometimes up to 45 days. Prior cell lysis or freezing of the sample can increase culture sensitivity.
*   **Serology (Antibody detection):** Indirect immunofluorescence assay (IFA) and enzyme immunoassay (EIA) formats are commercially available to detect specific antibodies against the bacteria.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can be used to amplify the citrate synthase gene, 16S rRNA gene, or heat-shock protein gene for rapid and definitive identification from clinical samples.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic approach for a patient presenting with suspected cat-scratch disease vs bacillary angiomatosis, integrating patient history, Warthin-Starry silver staining, serology, and PCR results

#### Treatment
*   **Cat-scratch disease (mild to moderate):** Often self-limiting in healthy individuals; supportive care and analgesics may suffice.
*   **First-line Antimicrobial Therapy (severe/systemic disease):** Combinations containing [[rifampin]] along with [[doxycycline]] or a macrolide such as [[azithromycin]].
*   **For Bacillary angiomatosis and Bacillary peliosis:** Requires prolonged antibiotic therapy. Oral [[erythromycin]] or doxycycline are highly effective and considered the drugs of choice.

> **Mnemonic: "Cat's BAD Paws"**
> *   **B** = Bacillary angiomatosis (seen in HIV/AIDS)
> *   **A** = Azithromycin (Treatment option)
> *   **D** = Doxycycline (Treatment option)
> *   **P** = Peliosis hepatis
> *   **S** = Silver stain (Warthin-Starry silver nitrate stain used for diagnosis)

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
