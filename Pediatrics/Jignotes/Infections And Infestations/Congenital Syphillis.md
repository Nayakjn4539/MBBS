---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 245
---

# Congenital Syphillis

### Congenital Syphilis

**Etiology and Transmission**
Congenital syphilis is an infectious disease caused by the spirochete bacterium [[Treponema pallidum]]. 
*   **Route of Transmission**: It is primarily transmitted transplacentally from an infected mother to the fetus. 
*   **Risk Factors**: Transmission is most likely if the mother is in the primary or secondary stage of [[syphilis]], but it can also occur during the latent stage. The transplacental transmission rate approaches 100% in active early untreated cases, leading to fetal loss in nearly half of the affected pregnancies.
*   **Pathology**: An infected placenta is typically enlarged and demonstrates histological changes such as endovascular arteritis, perivascular arteritis, and proliferative villitis.

---

### Clinical Manifestations

Clinical features are classically divided into early and late manifestations based on the age of presentation.

#### Early Manifestations (Presenting before 2 years of age)
The infant is often asymptomatic at birth, with signs developing in the first few weeks or months of life.
*   **Maculopapular rash**: Characteristic skin eruption that can involve the palms and soles.
*   **Snuffles**: A severe, chronic rhinitis producing a bilateral serosanguineous (blood-tinged) discharge that excoriates the upper lip and leaves fine scars. Destructive changes to the nasal strictures may ulcerate and eventually lead to a flat nasal bridge.
*   **Reticuloendothelial involvement**: Hepatosplenomegaly and generalized lymphadenopathy are common.
*   **Bone involvement**: Osteochondritis and periosteitis lead to severe bone pain, causing the infant to refuse to move the affected limbs, a condition known as pseudoparalysis (Parrot's pseudoparalysis).
*   **Other systemic involvement**: Features can also include [[Respiratory distress syndrome|respiratory distress]], poor feeding, [[fever]], and varying degrees of [[central nervous system]] (CNS), renal, and gastrointestinal involvement.

#### Late Manifestations (Presenting after 2 years of age)
These represent chronic destructive changes and hypersensitivity reactions to the persistent spirochetes.

| Sign | Clinical Description |
| :--- | :--- |
| **Olympian brow** | Periosteitis of the frontal bone leading to bony prominence of the forehead. |
| **Higoumenakis sign** | Unilateral or bilateral thickening of the sternal head of the clavicle. |
| **[[Congenital Syphilis\|Saber shins]]** | Anterior bowing and thickening of the tibia. |
| **Hutchinson's teeth** | Malformed, peg-shaped upper central incisors. |
| **Mulberry molars** | Excessive, poorly developed cusps in the lower first molars. |
| **Saddle nose** | Depressed nasal root due to cartilage destruction from early snuffles. |
| **Rhagades** | Linear scars radiating from around the mouth and other body orifices. |
| **Clutton joints** | Painless, symmetrical synovitis (effusion) of lower limb joints, especially the knees. |
| **Juvenile tabes** | Spinal cord involvement leading to neurosyphilis manifestations. |

**Mnemonic for [[Keratitis#Hutchinson's Triad|Hutchinson's Triad]]**:
Remember **"TEE"** for the classic late congenital syphilis triad:
*   **T**eeth: Hutchinson's teeth
*   **E**ars: Nerve deafness (sensorineural hearing loss)
*   **E**yes: [[Interstitial keratitis]] (corneal edema, aggressive vascularization forming a "salmon patch", and eventual ghost vessels).

---

### Diagnosis and Investigations

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for congenital syphilis including maternal history evaluation and serological differentiation

*   **Microscopy**: Direct demonstration of Treponema pallidum using dark field microscopy on smears taken from active mucosal or cutaneous lesions is definitive and diagnostic.
*   **Serological Tests**:
    *   *Non-treponemal tests*: VDRL (Venereal Disease Research Laboratory) and RPR (Rapid Plasma Reagin).
    *   *Treponemal tests*: TPI (Treponema pallidum immobilization), FTA-ABS (Fluorescent treponemal antibody absorption), and MHA-TP (Microhemagglutination assay).
*   **Interpretation of Serology**: Maternal IgG antibodies cross the placenta, complicating diagnosis. If the infant's antibody titer steadily declines over 3-6 months, it indicates passive transfer of maternal antibodies. A non-treponemal titer in the infant that is **four-fold or greater** than the maternal titer strongly indicates active congenital infection.
*   **Radiological Evaluation**: X-rays of the long bones are highly valuable, especially in infants. Findings include:
    *   Metaphyseal lucent bands.
    *   Metaphyseal serration (sawteeth appearance).
    *   Metaphyseal bony destruction specifically on the medial aspect of the proximal tibia (Wimberger's sign).
    *   Diaphyseal destructive lesions and periosteal reaction (cortical thickening).

---

### Management and Treatment

The need for treatment depends on the mother's treatment history and the infant's clinical and serological status.

**Asymptomatic Infants:**
*   If the mother received adequate treatment at least 1 month before delivery: No immediate treatment is required for the infant, but careful follow-up is necessary.
*   If the mother did not receive adequate treatment or her treatment status is unknown, and the neonate shows no clinical signs: Treat the neonate prophylactically with procaine penicillin or benzathine penicillin.

**Symptomatic Infants / Confirmed Infection:**
*   **Drug of Choice**: Intravenous Crystalline penicillin G (aqueous).
*   **Dosage**: 
    *   *First 7 days of life*: 50,000 units/kg/dose given intravenously every 12 hours.
    *   *After 7 days of life*: 50,000 units/kg/dose given intravenously every 8 hours.
    *   Alternatively represented as 100,000 units/kg/day IV divided 12-hourly for 7 days, and then 8-hourly.
*   **Duration**: The total course of treatment must be strictly maintained for **10 to 14 days**.
*   **Follow-up**: The infant must be closely monitored for growth and regression of signs, with follow-up scheduled at 4 weeks and beyond. Serological tests should be repeated; persistent positive titers at 6 months mandate re-treatment.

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
