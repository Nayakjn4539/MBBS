---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 667
---

# Lenograstim

> *Disclaimer: Specific details exclusively focusing on Lenograstim are not present in the provided sources. The sources do, however, extensively discuss its direct pharmacological class—myeloid growth factors and granulocyte colony-stimulating factors (G-CSF), such as [[Filgrastim]] and [[Pegfilgrastim]]. Information specific to the name Lenograstim is drawn from outside medical knowledge and should be independently verified, while class-wide traits are cited directly from the sources.*

### Lenograstim and Myeloid Growth Factors

#### Overview of Colony-Stimulating Factors
*   Lenograstim belongs to a group of hematinics classified as myeloid growth factors or granulocyte colony-stimulating factors (G-CSF).
*   Other closely related agents in this class include filgrastim, tbo-filgrastim, and pegfilgrastim.
*   [[Sargramostim]] is a similar agent but functions as a granulocyte-macrophage colony-stimulating factor (GM-CSF).
*   The overarching clinical goal of these agents is to manage and prevent [[neutropenia]] (abnormally low numbers of white blood cells).

> [!warning] Diagram Alert
> Flowchart showing the differentiation of hematopoietic stem cells into myeloid progenitor cells, highlighting the specific differentiation step stimulated by G-CSF to produce mature neutrophils

#### Mechanism of Action
*   **Target:** G-CSF agents stimulate granulocyte production directly within the bone marrow.
*   **Effect:** This targeted stimulation accelerates the proliferation and maturation of neutrophils, thereby significantly increasing the absolute neutrophil count (ANC) and reducing the overall duration and severity of severe neutropenia.

#### Clinical Indications
*   **Chemotherapy-induced neutropenia:** Myeloid growth factors are typically utilized prophylactically to lower the risk of neutropenia and associated opportunistic infections following the administration of myelosuppressive [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].
*   **Bone marrow transplantation:** Indicated to accelerate myeloid recovery and reduce vulnerable periods of immunosuppression following a bone marrow transplantation.

#### Pharmacokinetics and Administration
*   **Routes of Administration:** Most standard G-CSF medications can be administered either via subcutaneous injection or intravenous infusion. 
*   **Dosing Frequency:** Standard short-acting agents (which include filgrastim and tbo-filgrastim) are initiated 24 to 72 hours after chemotherapy and are dosed **once a day**.
*   **Duration of Therapy:** Daily administration must continue until the absolute neutrophil count reaches a safe threshold, generally between 5,000 to 10,000/μL.
*   *Clinical Contrast:* Pegfilgrastim is a pegylated derivative of G-CSF that has a significantly longer half-life. It requires only a single dose administered 24 hours after chemotherapy, and routine monitoring of the absolute neutrophil count is generally not necessary.

#### Adverse Effects
*   **Bone pain:** The most common and distinct adverse effect associated with all myeloid growth factors, occurring as the bone marrow rapidly expands its production of cells. 

#### Mnemonic for G-CSF Adverse Effects
To remember the primary side effect of myeloid growth factors like Lenograstim and Filgrastim:
*   **G-CSF**: **G**reatly **C**auses **S**keletal **F**laring (Bone pain)

#### Comparison of Myeloid Growth Factors

| Drug Class | Specific Agents | Dosing Frequency | Primary Target Cells |
| :--- | :--- | :--- | :--- |
| **Granulocyte colony-stimulating factor** | Lenograstim (outside source), Filgrastim, Tbo-filgrastim | Once daily | [[Leukocyte Classification#Neutrophils\|Neutrophils]] |
| **Pegylated G-CSF** | Pegfilgrastim | Single dose per cycle | Neutrophils |
| **Granulocyte-macrophage colony-stimulating factor** | Sargramostim | Once daily | Neutrophils, [[Macrophages]] |

*(Clinical Pearl: Current evidence shows no clinical superiority of one specific G-CSF agent over another in terms of overall efficacy, safety, or tolerability.)*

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
