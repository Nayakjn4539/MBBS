---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 229
---

# Mycoplasma Infections

### Etiology and Epidemiology
*   **Causative Agents**: The most common pathogen is [[Mycoplasma pneumoniae]]. Other notable species include the genital mycoplasmas: Mycoplasma hominis, Mycoplasma genitalium, and Ureaplasma urealyticum.
*   **Epidemiology**: It is a major cause of community-acquired pneumonia and classically presents as primary atypical pneumonia. 
*   **Age and Season**: Epidemics chiefly occur during the winter months. It is uncommon in children below 4 years of age, though subclinical and mild infections do occur in infants.
*   **Risk Factors**: Children living in overcrowded environments are highly prone to the infection.

### Pathogenesis and Pathology
*   Mycoplasma pneumoniae typically targets the interstitial tissue of the lungs.
*   It causes round cell infiltration and edematous swelling of the alveolar septa.
*   The mucosa of the bronchioles becomes inflamed, necrotic, and may ulcerate, leading to the obstruction of terminal bronchioles.
*   This obstruction can subsequently result in [[emphysema]] and [[atelectasis]]. 
*   Patchy fibrinous exudates may also form on the pleura.

### Clinical Features
The incubation period is typically 12 to 14 days. The onset of illness can be insidious or abrupt.

#### Pulmonary Manifestations
*   **Initial Symptoms**: Malaise, headache, [[fever]], sore throat, and myalgia.
*   **Cough**: Begins as a dry cough but later becomes productive with mucoid expectoration that may be blood-streaked.
*   **Physical Signs**: Characteristically, clinical signs are minimal compared to the severity of the patient's complaints and radiographic findings. Mild pharyngeal congestion, cervical lymphadenopathy, and a few scattered crepitations may be present. Dyspnea is unusual.

#### Extrapulmonary Manifestations and Complications
*   **Hematological**: [[Auto-immune hemolytic anemia|Hemolytic anemia]].
*   **Dermatological**: Acts as a major infectious trigger for [[Erythema multiforme]] (characterized by target lesions), [[Stevens-Johnson syndrome]], and [[Erythema nodosum]] (large, tender, red patches over the shins).

*Mnemonic for Mycoplasma pneumonia features: **MYCO***
*   **M**yalgia and Macrolides (treatment)
*   **Y**oung children and adolescents
*   **C**old agglutinins 
*   **O**ut-of-proportion X-ray (radiological findings are worse than clinical signs)

### Diagnosis and Investigations
> [!warning] Diagram Alert
> chest X-ray showing poorly defined hazy or fluffy infiltrates radiating from the hilar region to the lower lobe, characteristic of atypical pneumonia
*   **Blood Counts**: The leukocyte count is usually within the normal range.
*   **Chest X-Ray**: Findings are notoriously more extensive than suggested by the physical examination. It reveals poorly defined hazy or fluffy exudates radiating from the hilar regions. Infiltrates typically involve a single lobe, most often the lower lobe. Enlarged hilar lymph nodes and [[pleural effusion]] are occasionally seen.
*   **Cold Agglutinins**: Elevated in one-third to three-quarters (1/3 to 3/4) of patients.
*   **Serology**: The diagnosis can be rapidly confirmed by demonstrating IgM and IgG antibodies using an [[Enzyme-Linked Immunosorbent Assay|ELISA]] test during the acute stage.
*   **Molecular Testing**: [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) on a throat swab is highly effective for confirming the diagnosis.
*   **Cultures**: The organism can be recovered from the pharynx and sputum, though it is less commonly utilized for rapid diagnosis.

### Treatment
*   **First-Line Antibiotics**: Macrolide antibiotics are the treatment of choice. Options include [[Erythromycin]], [[Azithromycin]], or [[Clarithromycin]]. 
*   **Alternative Antibiotics**: [[Antibacterials that Cause misreading of m-RNA|Tetracycline]] is an effective alternative (for appropriate age groups).
*   **Duration**: Therapy is typically administered for 7 to 10 days.
*   **Important Note**: *Mycoplasma* is completely resistant to [[Amoxicillin]] and other beta-lactams because it lacks a cell wall, making macrolides essential.
*   **Supportive Care**: In cases associated with severe complications like Stevens-Johnson syndrome, supportive care for hydration, nutrition, and comfort is crucial, alongside treating the intercurrent mycoplasma infection. Intravenous methylprednisolone or [[Immunoglobulins|immunoglobulin]] may be used to speed remission in severe dermatological reactions.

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
