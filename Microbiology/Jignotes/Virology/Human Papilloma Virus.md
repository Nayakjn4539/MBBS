---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 203
---

# Human Papilloma Virus

### Morphology and Classification
*   **Family**: Papillomaviridae (formerly classified under the subfamily Papillomavirinae within the family Papovaviridae).
*   **Structure**: Non-enveloped (naked) virus with an icosahedral capsid measuring 50–55 nm in diameter.
*   **Genome**: Composed of double-stranded circular DNA consisting of approximately 8 kbp (kilobase pairs) of nucleotides. 

### Genomic Organization
The viral genome is divided into three distinct regions:
1.  **Early (E) region**: Codes for nonstructural viral proteins involved in viral replication and oncogenesis.
2.  **Late (L) region**: Codes for the structural proteins forming the viral capsid (L1 and L2).
3.  **Noncoding regulatory region**: Regulates viral gene expression and replication.

### Pathogenesis and Oncogenesis
[[Human Papilloma Virus|Human papillomavirus]] (HPV) exhibits strict tissue tropism, specifically infecting the squamous epithelium of the skin and mucous membranes. 

*   **Replication Cycle**: The virus infects the basal layer of the epithelium. As the infected basal cell multiplies and migrates toward the surface, the virus replication cycle proceeds in parallel with the steps of keratinocyte differentiation. Progeny virions are released from the terminally differentiated cornified layer.
*   **Oncogenic Mechanisms**: HPV oncogenesis is driven by the early viral proteins **E6 protein** and **E7 protein**, which bind to and inactivate host cellular antioncoproteins ([[tumor suppressor genes]]):
    *   **E6 protein** binds to and inactivates **p53** (a cellular growth suppressor).
    *   **E7 protein** binds to and inactivates **pRb** (retinoblastoma gene product).
    *   *Mnemonic*: To remember which viral protein targets which tumor suppressor, remember that **6** comes before **7**, and **p53** comes before **Rb** alphabetically.
*   **Viral Persistence vs. Integration**: 
    *   In benign warts, the viral genome is maintained as an autonomously replicating episome in the host cell nucleus.
    *   In malignant progression, a portion of the viral DNA undergoes non-site-specific integration into the host cell chromosome.

> [!warning] Diagram Alert
> Schematic representation of the replication cycle of Human Papilloma Virus in the basal and cornified layers of the epithelium

### Clinical Manifestations
More than 150 types of Human papillomavirus are recognized. They are categorized based on their oncogenic potential and preferred anatomical sites:

| **Risk Category** | **HPV Serotypes** | **Associated Clinical Diseases** |
| :--- | :--- | :--- |
| **Low-Risk (Cutaneous)** | Types 1, 2, 3, 4 | **Cutaneous warts**: Common warts ([[Human Papilloma Virus\|verruca vulgaris]]), flat warts (verruca plana), and plantar warts (verruca plantaris). Usually benign and resolve spontaneously. |
| **Low-Risk (Mucosal)** | Types 6, 11 | **Anogenital warts** ([[condyloma acuminata]]) and **laryngeal papillomas**. |
| **High-Risk (Oncogenic)** | Types 16, 18, 31, 33, 45, 52, 58 | **Cervical carcinoma**, **[[cervical intraepithelial neoplasia]]** (CIN), and carcinomas of the anus, vulva, vagina, penis, and oropharynx. |

*   **Epidermodysplasia verruciformis**: A rare genetic predisposition resulting in multiple cutaneous warts that do not spontaneously regress. These lesions have a high risk of transforming into **[[squamous cell carcinoma]]**, especially in sun-exposed areas.

### Laboratory Diagnosis
HPV **cannot** be cultured using standard laboratory media. Diagnosis relies on direct visualization, cytology, and molecular detection.

*   **Clinical Inspection**: Most lesions are visible to the naked eye. The application of a 5% **acetic acid solution** turns mucosal lesions white, improving visibility.
*   **Cytologic Evidence**: **Papanicolaou smear** (PAP smear) prepared from cervical or anal scrapings is used to detect cellular changes and dysplasia. 
*   **Histopathology**: Routine staining of tissue biopsies reveals characteristic viral inclusion bodies and structural changes.
*   **Molecular Methods**: Detection and specific typing of **HPV DNA** are performed using **[[Molecular Diagnostics|Polymerase chain reaction]]** (PCR) and the **hybrid capture assay**. 

### Treatment
Treatment is aimed at removing or destroying the symptomatic lesions:
*   **Physical/Surgical Destruction**: **[[Cryosurgery]]** (using liquid nitrogen), **electrodesiccation**, **laser vaporization**, and **surgical excision**.
*   **Medical Therapy**: Topical applications of **podophyllum**, **[[Interferons|interferon]]**, or **imiquimod** (an interferon inducer) are used primarily for genital warts.

### Prevention and Vaccination
Vaccination is the most effective preventative measure against high-risk and common low-risk strains.
*   **Vaccine Type**: **Gardasil-9** is a recombinant vaccine containing the subunit **L1 antigen** (the major capsid protein).
*   **Dosage Schedule**:
    *   **9 to 14 years of age**: 2 doses administered at 0 and 6 months.
    *   **15 to 45 years of age**: 3 doses administered at 0, 2, and 6 months.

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
