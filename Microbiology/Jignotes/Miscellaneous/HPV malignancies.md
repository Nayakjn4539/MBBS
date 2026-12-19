---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 633
---

# HPV malignancies

### Human Papillomavirus (HPV) Characteristics
*   **Family:** Papillomaviridae
*   **Genome:** Double-stranded, circular Oncogenic DNA Virus
*   **Structure:** Non-enveloped, icosahedral symmetry
*   **Tropism:** Exhibits strict specificity for squamous epithelium (skin and mucous membranes)

### Classification by Oncogenic Potential
More than 150 types of Human papillomaviruses are recognized. They are classified based on their risk of progression to malignancy.

| Risk Category | Common HPV Types | Clinical Associations |
| :--- | :--- | :--- |
| **High-Risk (Oncogenic)** | Types 16, 18, 31, 33, 45, 52, 58 | Cervical carcinoma, Oropharyngeal carcinoma, Anal carcinoma, Penile carcinoma, Vulvar carcinoma, Vaginal carcinoma |
| **Low-Risk (Non-oncogenic)** | Types 6, 11 | Anogenital warts ([[Genital Warts\|Condylomata acuminata]]), Laryngeal papillomas, Common cutaneous warts |

### Mechanism of Viral Oncogenesis
The development of HPV-associated malignancies is largely dependent on the integration of the viral genome into the host chromosome and the action of early viral proteins that disrupt normal cell cycle regulation.

*   **Viral Integration:** The viral genome integrates into the host cell's DNA, establishing a stable genetic change required for continuous tumor cell proliferation.
*   **Expression of Oncoproteins:** The virus produces two critical early proteins, E6 protein and E7 protein, which target host antioncoproteins (tumor suppressor proteins).
    *   **E6 protein:** Binds to and promotes the degradation of p53 (a crucial cellular growth suppressor protein).
    *   **E7 protein:** Binds to and inactivates pRb (retinoblastoma gene product).
*   **Pathological Result:** The inactivation of p53 and pRb leads to the reversal of keratinocyte differentiation, continued active replication, and uncontrolled cell division, ultimately causing [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]].

> **Mnemonic:** 
> To remember which viral protein targets which tumor suppressor, use **"63 and 7R"**:
> *   E**6** targets p5**3**
> *   E**7** targets p**R**b

> [!warning] Diagram Alert
> flowchart showing HPV integration into host DNA, production of E6 and E7 proteins, their respective inhibition of p53 and pRb, and the resulting uncontrolled cell cycle progression leading to carcinoma

### Spectrum of HPV Malignancies
High-risk [[Human Papilloma Virus|Human papillomavirus]] types are responsible for a significant percentage of human cancers.

1.  **Cervical Carcinoma**
    *   The primary cause of the vast majority (>95%) of cervical cancers.
    *   HPV types 16 and 18 are responsible for up to 70% of all cervical carcinomas.
2.  **Other Genital Tract Carcinomas**
    *   Anal carcinoma
    *   Penile carcinoma
    *   Vulvar carcinoma
    *   Vaginal carcinoma
3.  **Head and Neck Cancers**
    *   Oropharyngeal carcinoma
    *   Laryngeal carcinoma
4.  **Esophageal Carcinoma**
    *   Associated with high-risk HPV types in certain populations.
5.  **[[Squamous Cell Carcinoma]] of the Skin**
    *   Seen in patients with Epidermodysplasia verruciformis, an inherited predisposition where multiple cutaneous warts fail to regress and undergo malignant transformation (especially in sun-exposed areas).

### Laboratory Diagnosis and Screening
*   **Cytology / Histopathology:** Detection of cytologic evidence of HPV infection via Papanicolaou smear (Pap smear) of cervical or anal scrapings.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) and hybrid capture assays are the most sensitive and specific methods used to detect HPV DNA and identify the specific virus genotypes.
*   **Culture:** HPV *cannot* be cultured in the routine diagnostic laboratory.

### Prevention and Prophylaxis
Preventing the initial transmission of the virus is the primary defense against HPV malignancies.

*   **Vaccination:** The administration of a recombinant [[HPV vaccine]] (e.g., Gardasil-9) which contains the subunit L1 antigen.
*   **Recommended Schedule:**
    *   **9 to 14 years:** 2 doses (administered at 0 and 6 months).
    *   **15 to 45 years:** 3 doses (administered at 0, 2, and 6 months).
*   **Barrier Methods:** Use of condoms during sexual intercourse reduces the risk of transmission.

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
