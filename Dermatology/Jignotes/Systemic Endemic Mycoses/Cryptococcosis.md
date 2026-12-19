---
status: pending
tags: []
subject: Dermatology
topic: Systemic Endemic Mycoses
up: 140
---

# Cryptococcosis

#### Etiology and Pathogenesis
*   **Causative Organisms**: *[[Cryptococcus neoformans]]* and *[[Cryptococcus gattii]]* (predominantly found in subtropical and tropical areas).
*   **Primary Infection**: Typically begins as a pulmonary infection following inhalation of the organism. 
*   **Course of Disease**: 
    *   In 90% of patients, the infection remains localized to the [[lung]]. 
    *   In the remaining 10%, organisms undergo hematogenous dissemination to other organs.
*   **Risk Factors**: The 10% group that develops disseminated disease is usually immunocompromised or debilitated. The incidence of dissemination is significantly higher in patients with [[acquired immunodeficiency syndrome]] ([[AIDS]]), occurring in up to 50% of this population. 

#### Clinical Features
**Pulmonary Manifestations**
*   Primary pulmonary cryptococcosis may be exceptionally mild, with symptoms like fever, cough, and pain being completely absent, or it can be severe enough to cause death.
*   Disease is usually identifiable via radiographic studies.

**Central Nervous System (CNS) Manifestations**
*   When dissemination occurs, the organism has a special affinity for the [[central nervous system]].
*   It is the most common cause of mycotic meningitis.
*   **Symptoms**: Restlessness, hallucinations, depression, severe headache, vertigo, nausea, vomiting, nuchal rigidity, epileptiform seizures, and symptoms of intraocular hypertension.

**Cutaneous Manifestations**
*   Skin involvement occurs in 10-15% of patients with cryptococcosis (although the incidence is somewhat lower in the [[HIV  AIDS|HIV]]-infected population).
*   [[Vitamin A#Cutaneous Lesions|Cutaneous lesions]] may precede overt systemic disease by 2 to 8 months.
*   **Sites of Predilection**: Occurs most frequently on the head and neck.
*   **Morphology**: Highly variable and polymorphic. Presentations include subcutaneous swellings, abscesses, blisters, tumorlike masses, draining sinuses, ulcers, eczematous plaques, granulomas, papules, nodules, pustules, acneiform lesions, plaques, and cellulitis.
*   **AIDS-Specific Findings**: Approximately 50% of HIV patients with disseminated disease develop molluscum contagiosum-like lesions, often featuring a central hemorrhagic crust. These lesions may first become evident during the initiation of [[Ritonavir|highly active antiretroviral therapy]] (HAART). Solitary cutaneous lesions and indolent cellulitis may be the presenting signs of disseminated disease.
*   Primary inoculation cryptococcosis is a rare presentation, requiring a clear history of implantation or a foreign body, and usually presents as a solitary skin lesion on an exposed area.

**Other Systemic Manifestations**
*   Disseminated disease can initially present as hepatitis, osteomyelitis, [[prostatitis]], [[pyelonephritis]], or [[peritonitis]].
*   Other involved organs can include the liver, [[spleen]], myocardium, skeletal system, and [[lymph nodes]].

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of Cryptococcosis, starting from inhalation to pulmonary infection, followed by potential hematogenous dissemination to the CNS, skin, and other viscera based on host immune status

#### Histopathology and Diagnosis
*   **Tissue Appearance**: Appears as a pleomorphic budding yeast. The organisms vary greatly in size and shape (in contrast to most other fungal organisms).
*   **Capsule**: A prominent capsule surrounds the yeast, although its thickness is inversely proportional to the extent of the granulomatous reaction. Multiple yeast cells often share a common capsule.
*   **Cultures**: Blood, urine, and tissue from oral and skin lesions should be cultured. 
*   **Molecular Testing**: PCR probes are available for rapid culture confirmation.

**Special Stains for Cryptococcus**

| Stain | Utility/Target |
| :--- | :--- |
| Hematoxylin and eosin | Readily identifies the prominent capsule |
| Mucicarmine | Stains the polysaccharide capsule |
| Methylene blue | Highlights the capsular material |
| Alcian blue | Highlights the capsular material |
| Fontana-Masson stain | Stains for [[melanin]] within the organism |

> **Mnemonic:** To remember the stains used to highlight the *Cryptococcus* capsule and structure, think of the acronym **HAMMF** (A crypt is a **HAMM**ock **F**or the dead):
> **H** - Hematoxylin and eosin
> **A** - Alcian blue
> **M** - Mucicarmine
> **M** - Methylene blue
> **F** - Fontana-Masson stain

#### Treatment and Management
Treatment regimens depend heavily on the severity of the disease and the patient's immune status.

*   **Critically Ill Patients**: 
    *   Initial therapy with intravenous [[amphotericin B]], followed by oral [[fluconazole]].
*   **Non-AIDS Patients (Less Severely Ill)**: 
    *   Fluconazole 400–600 mg/day for 8–10 weeks.
*   **Non-AIDS Meningitis**: 
    *   Combination therapy with [[flucytosine]] and amphotericin B.
*   **HIV/AIDS Patients**: 
    *   Meningitis may be treated with 600 mg/day of fluconazole or [[itraconazole]].
    *   Lifelong suppressive therapy is required to prevent relapse: Fluconazole indefinitely at a suppressive dose of 200 mg/day.
*   **Refractory Disease**: 
    *   [[Voriconazole]] has expanded the number of therapeutic options and has shown a 40% response rate in disease refractory to other drugs.
    *   *Note*: [[Caspofungin]] has very limited activity against cryptococcosis and is not a primary therapeutic option.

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
