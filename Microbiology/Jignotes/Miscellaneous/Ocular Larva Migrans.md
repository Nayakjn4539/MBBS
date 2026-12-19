---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 617
---

# Ocular Larva Migrans

### Ocular Larva Migrans (OLM)

#### Etiological Agents
*   **Primary Pathogens:** Toxocara canis (dog roundworm) and Toxocara cati (cat roundworm).
*   These animal nematodes rarely complete their life cycle in humans but are responsible for the clinical syndrome known as [[Toxocariasis]], which presents in two main forms: Visceral Larva Migrans (VLM) and Ocular Larva Migrans (OLM). 
*   *Note: Detailed clinical manifestations and specific ophthalmologic findings of OLM below incorporate standard medical knowledge from outside the provided sources.*

#### Pathogenesis and Transmission
*   **Host Status:** Dogs and cats serve as the definitive hosts for these parasites. Humans act as accidental or dead-end hosts.
*   **Mode of Transmission:** Infection occurs via the ingestion of embryonated eggs commonly found in contaminated soil or dog and cat feces. This transmission route is especially prevalent in children with a history of pica (eating non-nutritive substances like dirt) *(outside knowledge)*.
*   **Migration Pathway:** After ingestion, the eggs hatch in the human small intestine. The emerging larvae penetrate the intestinal wall and migrate through the bloodstream to various somatic tissues, including the eye.
*   **Tissue Response:** Because the human body is an unnatural host, the larvae wander through tissues without maturing into adult worms, provoking a severe eosinophilic granulomatous response in the affected organs, particularly the retina *(outside knowledge)*.

#### Clinical Features
*The specific clinical signs of OLM are derived from medical knowledge outside the provided texts:*
1.  **Unilateral Presentation:** The disease almost exclusively affects one eye.
2.  **Visual Disturbances:** Patients often present with decreased visual acuity, [[strabismus]] (misalignment of the eyes), and localized eye pain.
3.  **Leukocoria:** A white pupillary reflex can occur, which requires careful clinical differentiation from [[retinoblastoma]] (a malignant childhood eye tumor).
4.  **Retinal Lesions:** Ophthalmic examination frequently reveals a white, elevated retinal granuloma located in the posterior pole or the retinal periphery.

#### Laboratory Diagnosis
Definitive diagnosis heavily relies on clinical ophthalmic exams. However, laboratory parameters indicative of Toxocariasis include:
*   **Blood Profile:** Pronounced blood eosinophilia accompanied by increased gamma globulin levels.
*   **Histopathology:** A tissue biopsy may occasionally reveal the entrapped larvae surrounded by severe inflammation. *(Note: Biopsying ocular tissue is highly risky and rarely performed; thus, it is more applicable to VLM).*
*   **Serology:** Detection of parasite-specific antibodies (e.g., via ELISA using *Toxocara* excretory-secretory antigens) is the safest and most common laboratory confirmation method *(outside knowledge)*.

> [!warning] Diagram Alert
> Flowchart showing the life cycle of Toxocara canis from infected dog feces to human ingestion and the subsequent aberrant larval migration through the bloodstream to the eye, causing Ocular Larva Migrans

#### Treatment and Management
*   **Anthelminthic Therapy:** [[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] (DEC) is highly effective at killing the wandering larva and arresting the progression of the disease. The recommended dosage is 100 mg thrice daily for 3 weeks.
*   **Alternative Anthelminthics:** [[Albendazole]] or [[Mebendazole]] are also widely utilized as first-line therapies *(outside knowledge)*.
*   **Symptomatic Management:** Essential for mitigating the severe host immune response triggered by dying larvae. 
*   **Adjunctive Corticosteroids:** Strongly indicated in OLM to suppress intraocular inflammation and prevent permanent vision loss *(outside knowledge)*.

#### Differential Diagnosis of Larva Migrans Syndromes

| Clinical Syndrome | Primary Causative Agents | Characteristic Presentation |
| :--- | :--- | :--- |
| **Ocular Larva Migrans** | *Toxocara canis*, *Toxocara cati* | Unilateral vision loss, retinal granuloma, [[leukocoria]] *(outside knowledge)* |
| **Visceral Larva Migrans** | *Toxocara canis* | Hepatomegaly, fever, blood eosinophilia |
| **Cutaneous Larva Migrans** | Ancylostoma braziliense, Ancylostoma caninum | Creeping eruption, itchy serpiginous skin tracks *(outside knowledge)* |

**Mnemonic to remember Larva Migrans targets:**
**"Toxocara Takes the Tissue, Ancylostoma Attacks the Area"**
*   **T**oxocara $\rightarrow$ **T**issue (Visceral & Ocular organs)
*   **A**ncylostoma $\rightarrow$ **A**rea (Surface/Cutaneous layer)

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
