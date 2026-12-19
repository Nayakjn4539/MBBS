---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 666
---

# Pegfilgrastim

**Overview**
Pegfilgrastim is a biologic response modifier classified as a myeloid growth factor or granulocyte colony-stimulating factor (G-CSF). It is a long-acting, pegylated version of standard [[filgrastim]] used primarily in the field of oncology and hematology to manage and prevent severe [[neutropenia]].

**Mechanism of Action**
*   Pegfilgrastim acts by directly stimulating the bone marrow to increase granulocyte production.
*   This targeted stimulation specifically elevates the absolute neutrophil count (ANC), thereby reducing the duration and severity of neutropenia and preventing opportunistic infections.

**Pharmacokinetics and Administration**
*   **Pegylation Advantage:** The structural attachment of a polyethylene glycol (PEG) molecule to the base G-CSF protein significantly increases its half-life, allowing it to stay in the system much longer than standard agents.
*   **Route of Administration:** It is administered exclusively via the subcutaneous route. 
*   **Dosing Schedule:** Thanks to its extended half-life, it is given as a highly convenient *single dose* approximately 24 hours after the completion of [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]. This is a major clinical advantage over agents like filgrastim, tbo-filgrastim, or [[sargramostim]], which require daily dosing.
*   **Monitoring:** Due to its sustained and predictable mechanism of action, routine monitoring of the absolute neutrophil count (ANC) is typically not necessary.

**Therapeutic Uses**
*   **Prophylaxis:** Primarily used prophylactically to reduce the risk, duration, and severity of neutropenia following myelosuppressive chemotherapy.
*   **Post-Transplantation:** Utilized in patients undergoing [[Bone Marrow Examination and Biopsy|bone marrow transplantation]] to accelerate the recovery and proliferation of granulocytes.

**Adverse Effects**
*   **Bone pain:** The most common and frequently reported adverse effect is bone pain. This occurs as a direct physiological result of the bone marrow actively expanding and rapidly overproducing new [[Leukocyte Classification#Neutrophils|neutrophils]] within the medullary cavity.

> [!warning] Diagram Alert
> Flowchart illustrating the pegylation process extending the drug's half-life, followed by its mechanism of binding to receptors on bone marrow precursor cells to stimulate their differentiation into mature circulating neutrophils

### Comparison Table: Filgrastim vs. Pegfilgrastim

| Feature | Filgrastim | Pegfilgrastim |
| :--- | :--- | :--- |
| **Formulation** | Standard G-CSF | Pegylated G-CSF |
| **Half-Life** | Short | Long |
| **Dosing Frequency** | Once daily (begins 24-72 hours post-chemo) | Single dose (24 hours post-chemo) |
| **ANC Monitoring** | Required daily until ANC reaches 5000-10000/μL | Typically not necessary |
| **Route** | Subcutaneous or Intravenous | Subcutaneous only |
| **Primary Side Effect** | Bone pain | Bone pain |

### Mnemonics

To easily recall the properties of **Pegfilgrastim**, remember the acronym **PEG**:
*   **P** - **P**rolonged action (thanks to pegylation).
*   **E** - **E**asy dosing (just a single subcutaneous dose instead of daily).
*   **G** - **G**ranulocyte stimulation (prevents neutropenia).

To remember the main side effect for all myeloid growth factors: 
* *"Producing WBCs to the **BONE** causes **PAIN** in the **BONE**."*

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
