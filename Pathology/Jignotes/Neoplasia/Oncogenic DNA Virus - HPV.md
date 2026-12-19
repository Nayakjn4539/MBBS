---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 240
---

# Oncogenic DNA Virus - HPV

# Oncogenic DNA Virus: Human Papillomavirus (HPV)

### Classification and Associated Lesions
[[Human Papilloma Virus|Human papillomavirus]] (HPV) is a widespread oncogenic DNA virus with over 100 genetically distinct types. It exhibits a strong tropism for squamous epithelium, infecting immature squamous cells while replicating within maturing, nonproliferating cells. HPVs are broadly classified based on their oncogenic potential into **low-risk** and **high-risk** types. 

| HPV Risk Category | HPV Types | Associated Lesions |
| --- | --- | --- |
| **Low-Oncogenic Risk** | 1, 2, 4, 7 | Benign squamous papillomas (common warts), plantar warts |
| **Low-Oncogenic Risk** | 6, 11 | [[Genital Warts\|Condylomata acuminata]] (genital warts), laryngeal papillomas |
| **High-Oncogenic Risk** | 16, 18, 31, 33 | [[Squamous cell carcinoma]] of the cervix, anogenital region, and oropharyngeal cancers (specifically tonsillar mucosa) |

### Pathogenesis and Physical State of the Virus
The oncogenic potential of HPV is heavily dependent on the physical state of the viral genome within the host cell:
*   **Benign Lesions (Low-risk HPV):** The viral genome remains non-integrated and exists as free, circular DNA known as an **episome** (episomal viral DNA).
*   **Malignant Tumors (High-risk HPV):** The viral genome is **integrated** into the host genome. This integration is a critical step for malignant transformation as it leads to the continuous overexpression of two key viral oncoproteins: **E6 protein** and **E7 protein**.

> [!warning] Diagram Alert
> Flowchart showing the molecular pathogenesis of High-Risk HPV leading to carcinoma, highlighting the integration of viral DNA and the specific actions of E6 and E7 oncoproteins on host regulatory genes.

### Molecular Mechanisms of Oncogenesis
The E6 oncoprotein and E7 oncoprotein drive carcinogenesis by hijacking normal cell cycle regulatory pathways and neutralizing critical [[tumor suppressor genes]].

#### 1. Action of E6 oncoprotein
*   **Inactivation of p53:** E6 binds to and mediates the degradation of the **p53 tumor suppressor gene** (the "guardian of the genome"). E6 from high-risk HPV types has a significantly higher affinity for p53 than E6 from low-risk types.
*   **Evasion of Apoptosis:** By degrading p53, it subsequently degrades **BAX** (a proapoptotic factor), effectively preventing cellular [[apoptosis]] in response to DNA damage.
*   **Cell Immortalization:** E6 stimulates the expression of **TERT** (the catalytic subunit of [[telomerase]]), which prevents replicative senescence and allows for limitless replicative potential.

#### 2. Action of E7 oncoprotein
*   **Inactivation of RB:** E7 binds tightly to the hypophosphorylated form of the **[[retinoblastoma protein]]** (**[[RB gene]]**) and inactivates it. 
*   **Cell Cycle Progression:** The inactivation of RB leads to the release of **E2F transcription factors**, driving the cell past the G1-S checkpoint and into continuous proliferation.
*   **Cyclin Activation:** E7 further promotes the cell cycle by activating **cyclin A** and **cyclin E** while simultaneously inactivating cyclin-dependent kinase inhibitors (**CDKIs**) such as p21 and p27.

*Note: The combined action of E6 and E7 induces centrosome duplication, leading to profound [[genomic instability]] and accumulation of mutations.*

> **Mnemonic for HPV Oncoproteins:**
> **"6-5-3 and 7-R-B"** 
> *   E**6** inhibits p**53**
> *   E**7** inhibits **RB**

### Morphological and Cytological Hallmarks
The cytopathic effect of HPV infection is highly characteristic and can be identified under microscopic examination of tissues (e.g., in a Pap smear or cervical biopsy). 

*   **Koilocytes (Koilocytotic atypia):** These are pathognomonic, virus-infected squamous cells.
*   **Microscopic Features of Koilocytes:**
    *   Large polyhedral cells.
    *   Nuclei are enlarged, hyperchromatic, and often have a wrinkled or "raisinoid" appearance.
    *   A prominent, crisply outlined **perinuclear halo** (cytoplasmic clearing) surrounds the nucleus.
    *   Frequent binucleation or multinucleation.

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
