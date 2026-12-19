---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 238
---
# Radiation Carcinogenesis

Radiation is a well-established physical carcinogen capable of transforming virtually any cell type into a [[Molecualr Basis of Cancer|cancer cell]] given sufficient exposure. The development of radiation-induced cancers is typically characterized by an extremely long latent period, possessing a cumulative effect over time. Radiation can also exhibit additive or synergistic effects with other chemical or biologic carcinogens.

There are two primary forms of carcinogenic radiation: [[Radiation Carcinogenesis|Ultraviolet (UV) radiation]] and [[Radiation Hazards\|Ionizing radiation]].

---

### Ionizing Radiation

#### Forms and Sources
*   **Electromagnetic radiation**: [[Occupational Hazards|X-rays]] and gamma rays.
*   **Particulate radiation**: Alpha particles, beta particles, protons, and neutrons.
*   **Common sources**: Nuclear reactor accidents, radiotherapy, radioactive ores, and excessive diagnostic imaging (e.g., CT scans).

#### Mechanism of Action
*   **Free Radical Generation**: Ionizing radiation injures cells directly or indirectly by generating free radicals (such as hydroxyl free radicals) from water or molecular oxygen.
*   **DNA Damage**: These highly reactive free radicals cause severe DNA damage, leading to chromosomal breakages, translocations, and point mutations.
*   **Neoplastic Transformation**: If the radiation-induced DNA damage is not adequately repaired by the cell's repair mechanisms, it results in permanent [[mutations]] that predispose the affected cells to neoplastic transformation.

#### Hierarchy of Tissue Vulnerability
In humans, there is a distinct hierarchy regarding which tissues are most susceptible to ionizing radiation-induced cancers:
*   **Highly Vulnerable**: Myeloid leukemias (tumors of granulocytes and their precursors) are the most frequent. Thyroid cancer follows closely, but predominantly when exposure occurs in young patients or children.
*   **Intermediate Vulnerability**: Cancers of the breast, [[Anantomical development of lungs|lungs]], and [[salivary glands]].
*   **Relatively Resistant**: The skin, bone, and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] are relatively resistant to radiation-induced neoplasia, despite the fact that gastrointestinal epithelial cells are highly sensitive to the acute cell-killing effects of radiation.

#### Epidemiological Evidence
*   **Atomic Bomb Survivors**: Survivors of Hiroshima and Nagasaki demonstrated a marked increase in the incidence of [[leukemia]] after an average latent period of about 7 years. Subsequently, the incidence of solid tumors with longer latent periods (e.g., [[breast carcinoma]], colon carcinoma, [[Thyroid Carcinomas|thyroid carcinoma]], and [[lung carcinoma]]) increased.
*   **Occupational Exposure**: Miners exposed to radioactive elements (e.g., uranium) have a 10-fold higher incidence of lung cancers. Pioneers in the early use of X-rays frequently developed skin cancers.
*   **Medical Exposure**: Children receiving multiple CT scans have a slightly but significantly higher risk of developing leukemia and brain tumors.

---

### Ultraviolet (UV) Radiation

#### Forms and Sources
*   Derived primarily from sunlight, with UVB rays being the most common carcinogenic source.

#### Mechanism of Action
*   **Pyrimidine Dimers**: UV radiation causes the formation of cross-linked pyrimidine dimers within the [[DNA]].
*   **Repair Failure**: Under normal circumstances, these dimers are repaired by the [[nucleotide excision repair]] pathway. However, overwhelming UV exposure or inherited defects in this repair system allow the dimers to persist, leading to widespread mutations and subsequent carcinogenesis.

#### Associated Cancers
Excessive exposure to UV rays is the primary cause of several forms of skin cancer:
*   **[[Squamous cell carcinoma]]**.
*   **[[Basal cell carcinoma]]**.
*   **[[Malignant melanoma]]**.

#### Risk Factors and Susceptibility
*   **Melanin Content**: Fair-skinned individuals (e.g., Europeans, albinos) are at a much higher risk because they lack sufficient light-absorbing, protective [[melanin]] pigmentation. 
*   **Geographic Location**: Inhabitants living closer to the equator receive more direct sunlight and thus have a higher risk.
*   **[[Xeroderma Pigmentosum]]**: An autosomal recessive genetic disorder characterized by an inherited defect in the nucleotide excision repair mechanism. These patients are highly susceptible to UV-induced DNA damage and invariably develop multiple skin cancers at a very early age.
*   **[[Albinism]]**: A genetic disorder causing a lack of melanin production, greatly increasing the vulnerability to UV damage.

---

### Summary of Radiation Carcinogenesis

| Feature | Ionizing Radiation | Ultraviolet (UV) Radiation |
| :--- | :--- | :--- |
| **Sources** | X-rays, gamma rays, radioactive isotopes, CT scans | Sunlight (UVB) |
| **Mechanism** | Generation of free radicals (hydroxyl) leading to DNA breaks | Formation of pyrimidine dimers in DNA |
| **Primary DNA Repair Mechanism** | Homologous recombination, Non-homologous end joining | Nucleotide excision repair |
| **Associated Cancers** | Myeloid leukemia, thyroid carcinoma, breast carcinoma, lung carcinoma | Squamous cell carcinoma, basal cell carcinoma, malignant melanoma |
| **High-Risk Groups** | Atomic bomb survivors, miners of radioactive ores, patients receiving radiotherapy | Fair-skinned individuals, outdoor workers, patients with xeroderma pigmentosum or albinism |

> [!warning] Diagram Alert
> Flowchart illustrating the two pathways of radiation carcinogenesis: 1. Ionizing radiation -> Hydroxyl free radicals -> DNA strand breaks -> Myeloid leukemia/Thyroid cancer. 2. UV radiation -> Pyrimidine dimers -> Failure of Nucleotide Excision Repair -> Squamous cell carcinoma/Melanoma.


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
