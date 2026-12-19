---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1049
---

# Multiple Sclerosis

**Definition and Epidemiology**
Multiple sclerosis (MS) is an autoimmune demyelinating disease of the central nervous system (CNS) characterized by the progressive destruction of CNS myelin and oligodendrocytes. 
* It is the most common chronic CNS disease affecting young adults, typically presenting between 20 to 30 years of age. 
* The disease exhibits a strong female predominance.
* The etiology remains unknown, but a complex interplay of genetic susceptibility, infectious agents, and immunologic mechanisms has been proposed.

### Clinical Features
The clinical course of multiple sclerosis is classically relapsing and remitting, with acute attacks followed by periods of partial or complete recovery. As the disease progresses, remissions tend to become less frequent and incomplete. 
* **Initial Presentation:** The first attack usually begins with a single sign or symptom, most commonly [[Optic Neuritis]] (causing visual disturbances).
* **Progressive Symptoms:** Over time, patients develop paraesthesias, spasticity, and abnormalities in speech and gait.

### Morphologic Features
The pathologic hallmark of multiple sclerosis is the presence of scattered, discrete areas of demyelination known as plaques.

**Gross Pathology**
* Plaques appear as grey-pink, swollen, and sharply defined areas.
* They are usually bilaterally symmetric and exclusively located within the white matter of the brain and spinal cord.

**Microscopic Pathology**
The microscopic appearance depends heavily on the chronicity and age of the demyelinating plaques.

| Feature | Active Enlarging Plaques | Old Inactive Plaques |
| :--- | :--- | :--- |
| **Inflammation** | Dense accumulation of [[lymphocytes]] and [[macrophages]] around venules and at the plaque margin. | No perivascular inflammatory cell infiltrate. |
| **Glial Cells** | Loss of oligodendrocytes; prominent reactive astrocytosis; numerous lipid-laden macrophages (microglia) clearing debris. | Nearly total absence of oligodendrocytes; well-developed gliosis, but astrocytes are less prominent. |
| **Myelin & Axons** | Active demyelination is occurring; axons are generally intact. | Complete demyelination; some permanent axonal loss may be present. |

> [!warning] Diagram Alert
> Illustration comparing the histologic features of an active demyelinating plaque with perivascular inflammation versus an old inactive plaque with dense gliosis and axonal loss

### Laboratory Diagnosis
Diagnosis is made through a combination of clinical correlation, [[magnetic resonance imaging]] (MRI), and [[lumbar puncture]] (CSF evaluation). 

**Radiological Findings**
* **MRI:** Reveals characteristic demyelinating plaques (areas of white matter demyelination) within the brain and spinal cord.

**Cerebrospinal Fluid (CSF) Findings**
Examination of the [[cerebrospinal fluid]] obtained via lumbar puncture shows highly characteristic abnormalities reflecting intrathecal immune activation:

| CSF Parameter | Finding in Multiple Sclerosis |
| :--- | :--- |
| **White Blood Cells** | Mildly increased (usually <20 cells/cmm); predominantly [[T lymphocytes]]. |
| **Total Proteins** | Mildly increased or normal. |
| **Glucose** | Normal. |
| **Immunoglobulins** | Increased total IgG; increased CSF IgG/Albumin index (indicates intrathecal synthesis of IgG). |
| **Electrophoresis** | Presence of oligoclonal bands (specifically oligoclonal IgG bands) in the gamma region on high-resolution CSF electrophoresis. |
| **Specific Markers** | Increased myelin basic protein (detectable primarily during active disease phases). |

### Treatment Principles
* **Acute Attacks:** Treated with high-dose steroids to reduce acute inflammation.
* **Disease Progression:** Long-term therapy with disease-modifying drugs, such as interferon beta, is used to slow the progression of the disease.

---
### 🧠 Mnemonic: "MS PLAQUES"
To remember the key features of Multiple Sclerosis:
**M** - **M**yelin destruction (CNS only)
**S** - **S**ymmetric white matter plaques
**P** - **P**araesthesias & **P**erivascular inflammation
**L** - **L**umbar puncture shows oligoclonal bands
**A** - **A**strocytosis (reactive) & **A**xons initially intact
**Q** - **Q**uick improvement then relapse (Relapsing-remitting)
**U** - **U**nknown etiology (Autoimmune)
**E** - **E**ye involvement (Optic Neuritis)
**S** - **S**teroids for acute attacks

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
