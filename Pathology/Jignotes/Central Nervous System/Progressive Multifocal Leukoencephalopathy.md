---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1047
---

# Progressive Multifocal Leukoencephalopathy

### Progressive Multifocal Leukoencephalopathy (PML)

**Definition and Etiology**
*   Progressive multifocal leukoencephalopathy (PML) is a severe, slow viral infection of the central nervous system (CNS) characterized by progressive demyelination.
*   **Causative Agent:** It is caused by the JC virus, which belongs to the papovavirus family. (The virus is named after the initials of the first patient from whom it was isolated).
*   **Target Population:** It is an opportunistic infection that almost exclusively develops in immunocompromised individuals. It is an especially significant CNS disease in patients with [[AIDS]], occurring in up to 4% of such cases.

**Pathogenesis**
*   **Viral Tropism:** The JC virus exhibits a strict tropism for oligodendrocytes in the CNS. This restricted infection occurs because the viral genes specifically require glial host transcription factors for their expression. 
*   **Mechanism of Injury:** Once the virus infects the oligodendrocytes (the myelin-producing cells of the CNS), it induces cell lysis. The destruction of these cells leads to progressive and multifocal patches of demyelination scattered throughout the nervous system.

*Mnemonic for PML and JC virus:*
**JC** virus = **J**ust **C**ompromised (infects the immunocompromised)
**PML** = **P**oor **M**yelin **L**ost (causes demyelination)

**Morphological Features**

**Gross Appearance**
*   Lesions present as focal, irregular **gelatinous areas** within the brain parenchyma.
*   These demyelinating plaques are most prominently located at the **junction of the grey and white matter**.
*   **Common Sites of Involvement:** The cerebrum, brainstem, [[cerebellum]], and occasionally the spinal cord.

**Microscopic Features**
*   **Central Zone:** The core of the foci shows clear areas of demyelination heavily infiltrated by abundant **lipid-laden [[macrophages]]** (which serve to engulf and clear the broken-down myelin debris).
*   **Peripheral Zone:** The margins of the lesions characteristically exhibit **enlarged oligodendrocytes** containing distinct purple intranuclear viral inclusions.

> [!warning] Diagram Alert
> Microscopic view of Progressive Multifocal Leukoencephalopathy showing central demyelination with lipid-laden macrophages and peripheral enlarged oligodendroglial nuclei containing purple viral inclusions

**Summary Profile of PML**

| Feature | Characteristic |
| :--- | :--- |
| **Causative Organism** | JC virus (a papovavirus) |
| **Primary Target Cell** | Oligodendrocytes |
| **Primary Pathology** | Progressive multifocal demyelination |
| **High-Risk Group** | Immunocompromised patients (e.g., AIDS) |
| **Histological Hallmark** | Enlarged oligodendrocytes with purple intranuclear viral inclusions |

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
