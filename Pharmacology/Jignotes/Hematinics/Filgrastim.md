---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 665
---

# Filgrastim

**Overview and Classification**
Filgrastim is a myeloid growth factor and a synthetic granulocyte colony-stimulating factor (G-CSF) used in the management of hematological toxicities. 

**Mechanism of Action**
*   **Target:** Acts directly on the bone marrow.
*   **Action:** Stimulates granulocyte production within the marrow space.
*   **Result:** Causes a targeted increase in neutrophil counts, which significantly reduces the duration and severity of severe neutropenia.

> [!warning] Diagram Alert
> flowchart showing the stimulation of bone marrow stem cells by G-CSF leading to the proliferation and differentiation of neutrophils

**Clinical Indications**
*   **Primary Use:** Used prophylactically to reduce the risk of [[neutropenia]] and associated opportunistic infections.
*   **Clinical Scenarios:** Administered following [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] and [[Bone Marrow Examination and Biopsy|bone marrow transplantation]].

**Pharmacokinetics & Administration**
*   **Routes:** Can be administered either via subcutaneous injection or intravenous infusion.
*   **Dosing Schedule:** It is dosed *once a day*.
*   **Timing:** Treatment is initiated 24 to 72 hours after the completion of chemotherapy.
*   **Duration:** Continued daily until the absolute neutrophil count (ANC) recovers and reaches a target range of 5,000 to 10,000/μL.

**Adverse Effects**
*   **Bone pain:** This is the most common and classic adverse effect associated with myeloid growth factors as they cause rapid expansion of bone marrow.

**Monitoring Parameters**
*   Continuous monitoring of the absolute neutrophil count (ANC) is necessary to determine when the drug should be discontinued (target: 5,000–10,000/μL).

---

### Comparison of Myeloid Growth Factors

To better understand drug selection, it is important to contrast filgrastim with its long-acting counterpart, [[pegfilgrastim]], and [[sargramostim]] (a GM-CSF).

| Feature | Filgrastim | Pegfilgrastim | Sargramostim |
| :--- | :--- | :--- | :--- |
| **Classification** | G-CSF | Pegylated G-CSF | GM-CSF |
| **Routes of Administration** | SC, IV | SC only | SC, IV |
| **Dosing Frequency** | Once daily | Single dose | Once daily |
| **Timing of First Dose** | 24 to 72 hours post-chemotherapy | 24 hours post-chemotherapy | 24 to 72 hours post-chemotherapy |
| **Monitoring Requirement** | Requires daily ANC monitoring | Routine ANC monitoring generally not necessary | Requires daily ANC monitoring |
| **Primary Adverse Effect** | Bone pain | Bone pain | Bone pain |

---

### 🧠 Mnemonic for Filgrastim
Remember the name **FIL-GRA-STIM**:
*   **FIL**ls the bone marrow
*   **GRA**nulocytes (specifically [[Leukocyte Classification#Neutrophils|neutrophils]]) increase
*   **STIM**ulates rapid recovery from neutropenia after chemotherapy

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
