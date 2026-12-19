---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 245
---

# Dyskeratosis Congenita

**Mucosal and Cutaneous Involvement**
Dyskeratosis congenita is a complex, multisystem genodermatosis characterized by prominent mucosal and appendageal alterations. 
*   **Oral Cavity:** Extensive involvement of the buccal mucosa is characteristic, frequently presenting with verrucous thickening and [[leukoplakia]]. 
*   **Other Mucosal Sites:** The anus, [[vagina]], conjunctiva (which can present as bullous conjunctivitis), and urethral meatus are also commonly involved.
*   **Skin and Appendages:** Patients often exhibit [[hyperhidrosis]] affecting the palms and soles.

**Hematologic Complications**
A major cause of morbidity and mortality in these patients is the progressive failure of the bone marrow.
*   **Anemia:** Patients frequently develop an [[aplastic anemia]] resembling a Fanconi type of anemia.
*   **Progression:** The hematologic decline typically begins with [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]], which ultimately progresses into severe, life-threatening pancytopenia. 
*   **Associated Organomegaly:** [[Spleenomegaly and Hypersplenism#Hypersplenism|Hypersplenism]] may develop in these patients.

> [!warning] Diagram Alert
> Flowchart detailing the hematologic progression in dyskeratosis congenita, starting from isolated leukopenia and thrombocytopenia and advancing to severe pancytopenia and aplastic anemia

**Systemic and Internal Organ Manifestations**
The disease extends far beyond the skin and mucous membranes, affecting multiple organ systems.

| System | Clinical Manifestations |
| :--- | :--- |
| **Dental & Gingival** | Gingival disorders, dental caries, hypodontia (congenitally missing teeth), thin tooth enamel, and periodontitis. |
| **Gastrointestinal** | [[Dysphagia]] secondary to the development of esophageal strictures and diverticula. |
| **Pulmonary** | Interstitial fibrosis and an increased susceptibility to opportunistic infections, notably **[[Pneumocystis jirovecii Pneumonia\|Pneumocystis jiroveci pneumonia]]** (formerly known as *P. carinii* pneumonia). |
| **Neuromusculoskeletal** | Skeletal abnormalities and mental deficiency. |

**Malignancy Risk**
There is a highly increased susceptibility to malignant neoplasms, which frequently arise within the sites of preexisting leukoplakia. High-risk areas for the development of these cancers include:
*   Skin
*   Mouth
*   [[Nasopharynx]]
*   Esophagus
*   Rectum
*   Cervix

**Mnemonic**
To remember the wide array of systemic and life-threatening complications, use the mnemonic **"CHOMP MDS"**:
*   **C**aries / Conjunctiva (bullous)
*   **H**yperhidrosis / Hypodontia / Hypersplenism
*   **O**ral leukoplakia 
*   **M**alignancies (highly increased risk)
*   **P**ulmonary fibrosis / Pneumocystis jiroveci pneumonia
*   **M**ental deficiency
*   **D**ysphagia (due to esophageal strictures)
*   **S**keletal abnormalities / Severe pancytopenia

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
