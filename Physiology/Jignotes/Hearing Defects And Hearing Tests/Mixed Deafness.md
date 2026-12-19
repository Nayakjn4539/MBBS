---
status: pending
tags: []
subject: Physiology
topic: Hearing Defects And Hearing Tests
up: 1478
---

# Mixed Deafness

### Definition
**Mixed deafness** is a type of hearing impairment that involves a combination of both **[[conductive hearing loss]]** (a defect in the transmission of sound through the [[external ear]] or [[middle ear]]) and **[[sensorineural hearing loss]]** (a defect in the [[inner ear]], [[cochlea]], or auditory nerve). 

### Etiology and Causes
Any condition that simultaneously affects the sound-conducting apparatus and the sound-perceiving neural structures can result in mixed deafness. Common causes include:
*   **Trauma**: Direct physical injury or fractures to the base of the skull that damage both the ossicular chain and the cochlea.
*   **Infection**: Severe infections (like chronic [[otitis media]]) that start in the middle ear and spread to the inner ear spaces.
*   **Tumors**: Neoplastic growths that compress or invade both the [[middle ear cavity]] and the vestibulocochlear nerve.

### Genetic Basis of Deafness
Genetic mutations can lead to hearing loss that presents with sensorineural or mixed patterns. These mutations are broadly classified into two categories based on their clinical presentation:

#### 1. Nonsyndromic Deafness
In this category, hearing loss is the *only* clinical abnormality present. Important genetic mutations responsible include:
*   **Connexin 26**: The most common mutation leading to congenital hearing loss. It disrupts the normal recycling of potassium ions ($K^+$) through the sustentacular cells in the inner ear.
*   **Myosin mutations**:
    *   **Myosin-VIIa**: Associated with the actin filaments in hair cell processes.
    *   **Myosin-Ib**: Likely part of the "adaptation motor" that adjusts tension on the tip links of stereocilia.
    *   **Myosin-VI**: Essential for the normal formation of cilia.
*   **Alpha-tectin**: A mutant form of this major protein in the tectorial membrane also causes deafness.

#### 2. Syndromic Deafness
In this category, hearing loss is associated with other systemic abnormalities in the body. Notable examples include:
*   **Pendred syndrome**: Caused by a mutant multifunctional anion exchanger (pendrin), leading to deafness combined with a [[goiter]] (thyroid enlargement).
*   **Long QT syndrome**: One form involves a mutation in the **KVLQT1** potassium channel protein. Normally, this protein maintains high $K^+$ concentration in the endolymph of the stria vascularis and maintains the normal [[QT interval]] in the [[heart]]. Homozygous mutations lead to deafness, [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]], and sudden death.
*   **Bartter syndrome**: Mutations in the membrane protein **barttin** cause deafness alongside classical renal manifestations.

*Mnemonic to remember Syndromic Deafness associations:* **"Please Listen to the Beat"** 
*   **P**endred syndrome (Thyroid)
*   **L**ong QT syndrome (Heart)
*   **B**artter syndrome (Kidneys)

### Clinical Evaluation & Diagnosis
To differentiate mixed deafness from pure conductive or sensorineural deafness, clinical and instrumental assessments are used:
*   **[[Sensorineural Hearing Loss#Tuning Fork Tests|Tuning Fork Tests]]**: A combination of findings from the Rinne test, Weber test, and Schwabach test may show signs of both conductive and neural loss.
*   **[[Audiometry#Pure Tone Audiometry|Pure Tone Audiometry]]**: The [[Audiometry|audiogram]] will demonstrate an elevation in threshold (loss of decibels) for *both* air conduction and bone conduction. However, an "air-bone gap" is still characteristically visible because air conduction is worse than bone conduction due to the added conductive deficit.

> [!warning] Diagram Alert
> Audiogram showing an air-bone gap combined with a drop in both air and bone conduction thresholds, indicative of mixed deafness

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
