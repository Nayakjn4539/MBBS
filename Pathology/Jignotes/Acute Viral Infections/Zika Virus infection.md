---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 266
---

### [[Zika Virus]] Infection

Zika virus is a [[Dengue\|Flavivirus]] originally discovered in 1947, known to be widespread across Africa, Asia, and the Middle East. It has gained massive global attention due to its association with severe birth defects, most notably [[Congenital Toxoplasmosis|microcephaly]]. Major outbreaks have occurred in the State of Yap (2007), French Polynesia (2013–2014), and Brazil (2015), subsequently spreading to numerous countries in the Americas.

#### Epidemiology and Transmission
While an animal reservoir is likely, none has been definitively proven as the primary source of human infection. Transmission occurs via multiple routes:
1.  **Vector-borne:** Primary mode of transmission is through the bite of infected Aedes mosquitoes, principally *[[Medical Entomology Mosquitoes|Aedes aegypti]]*.
2.  **Perinatal/Vertical:** Transplacental transmission from an infected mother to the fetus.
3.  **Sexual Contact:** The virus can be detected in semen and vaginal secretions for up to several months post-infection.
4.  **Other Routes:** Transmission can also occur via [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] and the virus is detectable in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] and urine.

> [!warning] Diagram Alert
> Flowchart depicting the transmission cycle of Zika virus including mosquito vectors, sexual transmission, and vertical fetomaternal transmission

#### Pathogenesis
The pathogenesis of Zika virus is particularly devastating to the developing fetal nervous system:
*   **Placental Infection:** The virus replicates initially in the placenta, with viral proteins prominently seen in the chorionic villi.
*   **Fetal Neurotropism:** Following fetal infection, the virus exhibits a strong tropism for neural precursor cells. 
*   **Neuronal Destruction:** Viral replication occurs within these precursor cells, leading to direct cell death of human neurons and glial cells. 
*   **Structural Consequences:** This extensive cellular destruction results in reduced brain size, thinning of the cerebral cortex, and overall cerebral atrophy.

#### Clinical Features
The clinical presentation drastically differs depending on the age and immune status of the infected individual.

| Patient Population | Clinical Manifestations | Complications |
| :--- | :--- | :--- |
| **Adults** | Usually mild and nonspecific; [[fever]], myalgia, arthralgia, [[conjunctivitis]], and a maculopapular rash lasting a few days to a week. | Neurologic complications such as [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy\|Guillain-Barré syndrome]]. |
| **Fetus / Newborns** | Congenital Zika syndrome; Risk of adverse effects is highest if maternal infection occurs during the first and second trimesters. | Fetal death, moderate to severe brain defects, microcephaly. |

#### Morphology and Pathology of Congenital Zika Syndrome
The autopsies of infected newborns and imaging studies demonstrate hallmark morphological changes:
*   **Brain Abnormalities:** 
    *   **Microcephaly:** Occurs as either proportionate (small head in a child small for gestational age) or disproportionate (small head relative to normal body size).
    *   **Cerebral calcifications:** Notably present as a subcortical band of degenerating cells with prominent calcifications.
    *   **Cerebral atrophy** and **ventricular enlargement**.
    *   **Hypoplastic cerebral structures**.
*   **Ocular Abnormalities:**
    *   Pigment mottling.
    *   Chorioretinal atrophy.
    *   Optic nerve abnormalities.

> [!warning] Diagram Alert
> Gross pathology and histologic slide illustration showing a subcortical band of degenerating cells with calcifications and cerebral atrophy typical of Congenital Zika Syndrome

#### Easy to Remember Mnemonic
To easily recall the key high-yield facts about Zika, remember the acronym **ZIKA**:
*   **Z** - **Zzz...** (Transmitted by the buzzing *Aedes aegypti* mosquito)
*   **I** - **Intimate / In Utero** (Transmitted via sexual contact and transplacentally)
*   **K** - **Kills** neural precursor cells (Targeting the fetal brain)
*   **A** - **Atrophy** & **Arthralgia** (Cerebral atrophy in infants; mild arthralgia in adults)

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
