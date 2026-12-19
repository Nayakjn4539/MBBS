---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 631
---

# EBV malignancies

### [[Epstein-Barr Virus]] (EBV) Associated Malignancies

Epstein-Barr virus (also known as Human herpesvirus 4 or HHV-4) is a highly oncogenic Oncogenic DNA Virus belonging to the Herpesviridae family. It is firmly established as the causative agent for several human malignancies, primarily affecting [[B lymphocytes]] and [[Simple diffusion|epithelial cells]].

#### Mechanism of Oncogenesis
The ability of EBV to transform normal cells into malignant tumor cells is a multi-step process involving specific viral oncogenes and host cellular changes.

1. **Cellular Entry and Latency:**
   * EBV primarily infects B lymphocytes and pharyngeal epithelial cells by attaching to the complement receptor CR2 (also known as the CD21 receptor).
   * The virus does not actively replicate or cause immediate cell lysis. Instead, it establishes a persistent, latent infection that immortalizes the infected [[B cells]], allowing them to proliferate indefinitely in culture.
2. **Expression of Viral Oncogenes:**
   * **Latent membrane protein-1 (LMP-1):** The most important viral oncogene. It integrates into the host cell membrane and mimics an active CD40 receptor. 
      * This activates the NF-kB pathway and JAK/STAT signaling pathways, promoting robust B-cell survival and proliferation.
      * It prevents [[apoptosis]] (programmed cell death) by activating the anti-apoptotic factor BCL2.
      * It induces the expression of pro-angiogenic factors like vascular endothelial growth factor (VEGF), contributing to tumor vascularization (especially in [[nasopharyngeal carcinoma]]).
   * **Epstein-Barr nuclear antigen (EBNA):** Essential for maintaining the viral episome and regulating host gene transcription to favor cellular growth.
3. **Genetic Mutations and Co-factors:**
   * Malignant transformation often requires a secondary genetic hit, such as the **t(8;14) translocation**, which shifts and hyperactivates the MYC oncogene, driving uncontrolled cell division.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of EBV entering a B cell via CD21, expressing LMP-1 and EBNA, blocking apoptosis via BCL2, and driving cellular proliferation leading to lymphoma.

#### Major Malignancies Associated with EBV

| Malignancy Type | Target Cells | Epidemiological & Clinical Characteristics | Key Co-factors |
| :--- | :--- | :--- | :--- |
| **[[Burkitt Lymphoma\|Burkitt's lymphoma]]** | B lymphocytes | Highly endemic in African children, typically presenting as a rapidly growing **tumor of the jaw**. Associated with >90% of endemic cases and 20% of sporadic cases. Shows characteristic **t(8;14) translocation**. | Falciparum malaria (impairs [[Cell Mediated Immunity]] and causes chronic B-cell stimulation). |
| **Nasopharyngeal carcinoma** | Epithelial cells | Endemic among Chinese populations. Characterized by aggressive epithelial origin tumor without characteristic chromosomal translocations. The EBV genome is found as cytoplasmic episomes in tumor cells. | Dietary nitrosamines (salted fish) and phorbol esters (herbal snuff). |
| **Hodgkin's lymphoma** | B lymphocytes | Specifically the **mixed-cellularity type**. EBV DNA is integrated into the pathognomonic Reed-Sternberg cells in over 50% of cases. | [[Immunosuppression]] or primary EBV infection in adolescence. |
| **[[Non-Hodgkin lymphoma\|Non-Hodgkin's lymphoma]]** | B lymphocytes | Highly prevalent in immunocompromised hosts (e.g., AIDS patients, transplant recipients). Includes 100% of CNS lymphomas and 50% of systemic NHLs in this population. | Loss of CD4+ T cells preventing the control of EBV-driven B-cell proliferation. |

#### EBV in Immunocompromised Patients
Patients with defective cellular immunity cannot control the latent EBV infection, leading to unrestricted viral-driven cellular proliferation.
* **Post-transplant lymphoproliferative disorder (PTLD):** Occurs in solid organ or bone marrow transplant recipients due to iatrogenic immune suppression.
* **Duncan syndrome:** An X-linked recessive disease characterized by an inability to mount an effective immune response against EBV, leading to fatal lymphoproliferative disorders in young boys.
* **AIDS-associated malignancies:** HIV patients frequently develop early-stage Burkitt's lymphoma and late-stage non-BL lymphoblastic lymphomas.

#### Pre-malignant / Related Conditions
* **[[Oral hairy leukoplakia]]:** While **not a malignancy**, it is a benign, wart-like epithelial hyperplasia on the lateral borders of the tongue. It is exclusively seen in immunocompromised patients (primarily [[HIV  AIDS|HIV infection]]) and is caused by active, lytic EBV replication (unlike the latent replication seen in lymphomas).

---

**Mnemonic to remember EBV-associated tumors:**
Think: **"EBV causes B-H-N-N"** (Bad Host Needs Notice)
* **B** - Burkitt's lymphoma
* **H** - Hodgkin's lymphoma (mixed cellularity) & [[Leukoplakia#Hairy Leukoplakia|Hairy leukoplakia]]
* **N** - Nasopharyngeal carcinoma
* **N** - Non-Hodgkin's lymphoma (including CNS lymphoma)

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
