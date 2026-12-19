---
status: pending
tags: []
subject: Dermatology
topic: Genetic Pigmentary Disorders
up: 222
---

# Hermansky-Pudlak Syndrome

### Hermansky-Pudlak Syndrome (HPS)

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Hermansky-Pudlak syndrome, showing BLOC protein defects leading to abnormal biogenesis of lysosome-related organelles, resulting in melanosome dysfunction (albinism) and dense body defects in platelets (bleeding).

#### Genetics and Epidemiology
Hermansky-Pudlak syndrome is a rare, inherited group of genetic pigmentary disorders characterized by defects in the Biogenesis of Lysosome-related Organelles Complex (BLOC). 

*   **Genotype-Phenotype Correlation:** Mutations in genes that produce proteins contributing to specific BLOC complexes create similar clinical phenotypes.
*   **Most Common Subtype:** HPS1. Together with HPS4, it accounts for 50% of the known worldwide cases. Both represent the most severe forms of the disease.
*   **Endemic Population:** It is highly prevalent among Puerto Ricans. 
    *   1 in 21 Puerto Ricans carries a specific mutation (a 16–base pair duplication in the HPS1 gene).
    *   Overall prevalence in the northwest region of Puerto Rico is 1 in 1800.
    *   It accounts for 80% of all cases of [[albinism]] in Puerto Rico.

| HPS Subtype | BLOC Complex | Clinical Severity |
| :--- | :--- | :--- |
| HPS1, HPS4 | BLOC-3 proteins | Most severe forms |
| HPS3, HPS5, HPS6 | BLOC-2 proteins | Relatively similar, milder phenotypes |
| HPS2 | AP-3 complex | Associated with [[hemophagocytic lymphohistiocytosis]] |

#### Clinical Features

**1. Dermatologic Manifestations**
*   **Pigmentary Changes:** Highly variable. Ranges from a total lack of pigment to simply lighter hair color and skin color compared to unaffected family members.
*   **Actinic Damage:** Patients are highly susceptible to solar damage. Up to 80% of patients with the 16-bp HPS1 duplication develop solar lentigines, actinic keratoses, and nonmelanoma skin cancers.
*   **Other Cutaneous Signs:** Presence of atypical nevi, [[acanthosis nigricans]]–like lesions (favoring the axillae and neck), and trichomegaly.

**2. Ocular Manifestations**
Changes heavily mirror those seen in oculocutaneous albinism (OCA):
*   Iris transillumination
*   Hypopigmented retina
*   Visual impairment
*   Horizontal nystagmus
*   [[Strabismus]]

**3. Hematologic and Immunologic Manifestations**
*   **Bleeding Diathesis:** Arises due to platelet delta storage pool deficiencies.
*   **Immunodeficiency:** HPS type 2 specifically carries a high risk for the development of hemophagocytic lymphohistiocytosis.

**4. Severe Systemic and Late Complications**
Late complications are the primary drivers of premature mortality (typically occurring between ages 20 and 50):
*   **Interstitial pulmonary fibrosis:** The most prominent severe complication. Around 60% of HPS patients develop pulmonary symptoms, with an average age of onset at 35 years.
*   **Gastrointestinal:** [[Inflammatory bowel disease]] (IBD).
*   **Renal & Cardiac:** [[Acute renal failure|Renal failure]] and cardiomyopathy.

#### Management and Treatment
Therapy is largely supportive, focusing on managing complications and screening for systemic involvement:
*   **Pulmonary Fibrosis Management:** 
    *   **Pirfenidone:** An antifibrotic agent that can slow the progression of pulmonary fibrosis in HPS1 patients, provided they have significant residual lung function (initial forced ventilatory capacity >50%).
    *   **[[Lung transplantation]]:** Considered for advanced pulmonary disease.
*   **Dermatologic Care:** Strict sun protection and routine screening for skin cancer due to the high risk of actinic keratoses and nonmelanoma skin cancers.

#### Mnemonic for Hermansky-Pudlak Syndrome (HPS)
**H.P.S.**
*   **H**ypopigmentation (Albinism, lighter hair/skin)
*   **P**ulmonary fibrosis & **P**uerto Rican prevalence & **P**latelet delta pool defect
*   **S**trabismus / **S**ight impairment (OCA-like ocular features)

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
