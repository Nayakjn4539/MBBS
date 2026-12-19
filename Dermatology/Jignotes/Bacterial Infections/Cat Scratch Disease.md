---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 65
---

# Cat Scratch Disease

### Etiology and Microbiology
[[Bartonella Henselae|Cat-scratch disease]] is a common bacterial infection primarily caused by Bartonella henselae. 
*   **Microbiology:** Bartonella species are aerobic, fastidious, [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]].
*   **Atypical Pathogens:** In immunocompromised patients, Bartonella grahamii—an organism typically infecting rodents and acquired by cats through hunting—has also been reported as a cause of typical cat-scratch disease.

### Epidemiology and Transmission
Cat-scratch disease is relatively common, with approximately 22,000 cases reported annually in the United States. 
*   **Demographics:** It predominantly affects children and young adults (60–90% of cases). It is the most frequent cause of chronic lymphadenopathy in this age group.
*   **Transmission Vector:** The infectious agent is transmitted from cat to cat by cat fleas. Transmission to humans occurs through cat scratches or bites, and very rarely through dog bites. 
*   **Reservoir:** In geographic areas where cat fleas are endemic, about 40% of cats are asymptomatically bacteremic with the organism.

> [!warning] Diagram Alert
> flowchart showing the transmission cycle from cat fleas to cats to humans and the clinical timeline from primary papule to regional lymphadenopathy

### Clinical Features
**Primary Skin Lesion**
*   The primary lesion presents as an erythematous papule or pustule at the site of inoculation, appearing 3 to 10 days after the scratch.
*   The lesion generally resolves within a few weeks without leaving a scar.

**Lymphadenopathy**
*   Regional lymphadenopathy is the clinical hallmark of the disease. 
*   It typically appears 1 to 2 weeks after the primary skin lesion, or 10 to 50 days (average 17 days) after the initial inoculation. 
*   The swollen nodes are usually unilateral. 
*   **Locations:** Because most inoculations happen on the upper extremities, epitrochlear lymph nodes and axillary lymph nodes are most commonly involved (50%), followed by cervical lymph nodes (25%) and inguinal lymph nodes (18%).
*   **Evolution:** The lymphadenopathy resolves spontaneously over weeks to months, although spontaneous suppuration occurs in 10% to 50% of patients. Generalized lymphadenopathy does not occur.

**Systemic and Atypical Manifestations**
*   **Constitutional Symptoms:** [[Fever]], malaise, and anorexia may accompany the lymphadenopathy.
*   **Oculoglandular syndrome of Parinaud:** If the primary inoculation occurs in the conjunctiva, it leads to chronic granulomatous conjunctivitis paired with preauricular adenopathy.
*   **Rare Complications:** Infrequent systemic findings include acute encephalopathy, osteolytic lesions, hepatic and splenic abscesses, [[hypercalcemia]], [[erythema nodosum]], and a diffuse exanthem.

### Diagnosis
The diagnosis is primarily established based on the clinical features and history of feline exposure. 

*   **Serology:** A serologic test is available; a titer of greater than 1:256 is considered diagnostic of an acute infection.
*   **Histopathology:** Biopsy of the primary skin lesion or involved lymph node demonstrates [[granulomatous inflammation]] with central stellate necrosis.
*   **Special Stains:** The bacteria stain poorly with standard tissue Gram staining and are best visualized using modified silver stains, such as the Warthin-Starry stain.
*   **Advanced Testing:** Since the organism is highly difficult to culture, electron microscopy and [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) can be utilized to identify the bacilli in tissue. 
*   **Skin Testing:** The Hanger and Rose test is a historical cat-scratch skin test that is rarely used today due to the reliability of clinical features and serology.

| Differential Diagnosis of Localized Lymphadenopathy | 
| :--- |
| [[Tularemia]] |
| [[Sporotrichosis]] | 
| Atypical mycobacterial infection | 
| [[Hodgkin Lymphoma\|Hodgkin disease]] |
*These conditions must be excluded when evaluating a patient with persistent localized lymph node enlargement.*

### Treatment and Management
*   **Natural History:** The vast majority of cases resolve spontaneously without the need for antibiotic therapy.
*   **Medical Therapy:** Antibiotics have not been shown to significantly shorten the duration of the disease in typical cases. However, in patients with severe disease, [[azithromycin]] has been found to be more effective than a placebo.
*   **Surgical Management:** If lymph nodes become fluctuant, they should be managed by needle aspiration; they must *not* be incised and drained.

### Mnemonic for Cat Scratch Disease
**CATS**
*   **C**hronic lymphadenopathy (most common cause in kids)
*   **A**zithromycin for severe cases / **A**spiration (NOT I&D) for fluctuant nodes
*   **T**iter > 1:256 is diagnostic
*   **S**tellate necrosis / **S**ilver stain (Warthin-Starry stain)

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
