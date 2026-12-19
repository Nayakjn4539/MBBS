---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 123
---

# Fragile-X-associated Ataxia syndrome

### Fragile X-Associated Tremor/Ataxia Syndrome (FXTAS)

**Fragile X-associated tremor/ataxia syndrome** (FXTAS) is a progressive late-onset **neurodegenerative syndrome** that occurs in individuals who carry a specific genetic **premutation** in the **FMR1 gene**. While the full mutation of this gene causes classic **[[Genetic Disorders|Fragile X syndrome]]** (characterized by severe **[[Somatotropes\|intellectual disability]]** in children), the premutation leads to entirely distinct clinical entities in adults.

#### Genetic Basis
The underlying genetic defect involves the amplification of **CGG repeats** within the 5' untranslated region of the **FMR1 gene** located on the X chromosome (Xq27.3). 

*   **Normal:** 6 to 55 CGG repeats (average is 29).
*   **Premutation:** 55 to 200 CGG repeats. Individuals with this expansion are carriers (e.g., transmitting males and carrier females).
*   **Full Mutation:** 200 to 4000 CGG repeats. This causes classic **Fragile X syndrome**.

**Fragile X-associated tremor/ataxia syndrome** exclusively affects individuals who have the **premutation** (55–200 repeats). It most commonly presents in **transmitting males** (up to 50% of premutation-carrying males) and less commonly in carrier females. 

> [!warning] Diagram Alert
> flowchart showing the spectrum of cgg repeats in fmr1 gene and their corresponding clinical syndromes

#### Pathogenesis: Toxic Gain of Function
The mechanism of disease in FXTAS is fundamentally different from classic Fragile X syndrome. 

*   **In Full Mutation (Classic Fragile X):** The massive repeat expansion leads to hypermethylation and **transcriptional silencing** of the **FMR1 gene**. This results in a loss of **FMRP** (fragile X mental retardation protein), a translational regulator critical for **synaptic plasticity**.
*   **In Premutation (FXTAS):** The **FMR1 gene** is *not* silenced. Instead, the gene continues to be transcribed, leading to an abnormal accumulation of **toxic mRNA** in the cellular nucleus. This expanded mRNA forms intranuclear inclusions and exerts a **toxic gain of function**, sequestering crucial RNA-binding proteins and leading to progressive neuronal toxicity and death. 

#### Clinical Features
The clinical manifestations of FXTAS typically begin in the **sixth decade of life** (older adults). The disease is progressive.

*   **[[Intention tremor]]**
*   **[[Cerebellar ataxia]]**
*   Progressive cognitive decline and autonomic dysfunction
*   Eventual progression to **parkinsonism** 

**Associated Premutation Condition in Females:**
While males predominantly suffer from FXTAS, approximately 20% of female premutation carriers suffer from **Fragile X-associated primary ovarian failure**. This presents as:
*   **[[Premature menopause]]** (before age 40)
*   Menstrual irregularities and decreased fertility
*   Elevated **FSH levels** and decreased **antimullerian hormone levels** 

> **Mnemonic for Premutation Clinical Associations: "TOP"**
> *   **T**remor/Ataxia syndrome (FXTAS)
> *   **O**varian failure (Primary)
> *   **P**remutation of FMR1 (55–200 CGG repeats)

> **Mnemonic for FXTAS Clinical Triad: "TAP"**
> *   **T**remor (Intention)
> *   **A**taxia (Cerebellar)
> *   **P**arkinsonism 

#### Comparison: Premutation vs. Full Mutation

| Feature | Premutation (FXTAS) | Full Mutation (Fragile X Syndrome) |
| :--- | :--- | :--- |
| **Number of CGG repeats** | 55 to 200 | > 200 (up to 4000) |
| **Pathogenic Mechanism** | Accumulation of toxic mRNA (**toxic gain of function**) | Transcriptional silencing of gene (**loss of protein function**) |
| **Protein Levels (**FMRP**)** | Normal to slightly decreased | Markedly decreased or absent |
| **Target Population** | Older adults (mostly transmitting males) | Children (mostly males) |
| **Primary Manifestations** | **Intention tremor**, **cerebellar ataxia**, **parkinsonism** | **Intellectual disability**, **macroorchidism**, large ears, long face |
| **Female Carriers** | Increased risk of **Fragile X-associated primary ovarian failure** | 50% of females with full mutation are mildly affected cognitively |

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
