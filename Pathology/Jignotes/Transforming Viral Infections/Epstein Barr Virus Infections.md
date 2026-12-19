---
status: pending
tags: []
subject: Pathology
topic: Transforming Viral Infections
up: 272
---

# Epstein Barr Virus Infections

### Virology and Transmission
[[Epstein-Barr virus]] (EBV) is a single-stranded DNA virus belonging to the $\gamma$-group of the herpesvirus family. It holds the historical distinction of being the first virus directly linked to a human tumor.
*   **Transmission Route:** The virus is primarily transmitted through oropharyngeal secretions (saliva), which has earned its associated acute illness the moniker "kissing disease".
*   **Cellular Tropism:** EBV exhibits a strong tropism for [[B lymphocytes]] and the epithelial cells of the oropharynx. The virus enters these cells by binding its surface glycoproteins to CD21 (also known as complement receptor 2 or CR2), which is prominently expressed on host B cells.

### Pathogenesis and Oncogenic Transformation
The hallmark of an Epstein-Barr virus infection is its ability to establish a latent infection within B lymphocytes, immortalizing them rather than causing cell death (lysis).

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of EBV infection, highlighting CD21 binding, elaboration of LMP1 and EBNA-2, activation of NF-kB and JAK/STAT pathways, and eventual B-cell immortalization

The molecular basis of EBV-induced oncogenesis involves the virus "hijacking" normal cellular signaling pathways:
*   **LMP1 (Latent Membrane Protein 1):** This is the most crucial viral oncoprotein. It mimics the CD40 receptor on the surface of B cells, continuously activating growth signaling pathways via **NF-$\kappa$B** and **JAK/STAT**. LMP1 also upregulates BCL2, effectively preventing cellular apoptosis and promoting survival.
*   **EBNA-2 (Epstein-Barr Nuclear Antigen 2):** This viral protein activates host cyclin D, actively pushing the cell through the cell cycle and promoting unchecked proliferation.
*   **Host Immune Control:** In an immunocompetent host, the proliferation of EBV-infected B cells is strictly controlled by Cytotoxic T lymphocytes (CD8+ T cells), which appear in the blood as Atypical lymphocytes.
*   **Malignant Transformation:** If host immunity is compromised (e.g., [[HIV  AIDS|HIV infection]], immunosuppressive therapy), or if the immortalized cells acquire additional genetic hits like the **t(8;14)** translocation activating the MYC oncogene, a full-blown malignancy can develop.

### Infectious Mononucleosis (Glandular Fever)
[[Infectious mononucleosis]] (IM) is an acute, benign, and self-limiting lymphoproliferative disorder caused by primary EBV infection, most commonly affecting adolescents and young adults.

**Clinical Features:**
Following an incubation period of 30 to 50 days, patients typically present with the following findings:
*   **Fever:** Often high-grade.
*   **Pharyngitis:** Severe sore throat, frequently with palatal petechiae.
*   **Lymphadenopathy:** Classically generalized, but most prominent in the cervical, axillary, and inguinal regions.
*   **Organomegaly:** [[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]] is a prominent feature, and mild [[Chronic Liver Disease|hepatomegaly]] with liver enzyme elevation may occur.

> **Mnemonic for Infectious Mononucleosis Presentation:**
> **F**atigue, **A**denopathy, **S**ore throat, **T**emperature (**FAST**) + **Splenomegaly**

### EBV-Associated Malignancies
EBV is a potent oncogenic virus implicated in a diverse array of hematopoietic and epithelial neoplasms.

1.  **[[Burkitt Lymphoma]]**
    *   Strongest association is with the **African (endemic) form**, where 100% of cases carry the EBV genome and present commonly as a mandibular/jaw mass in children.
    *   Also associated with sporadic and immunodeficiency-associated (HIV) forms.
    *   Histologically exhibits a characteristic **"starry-sky" appearance** and is driven by the **t(8;14) MYC translocation**.
2.  **[[Nasopharyngeal Carcinoma]]**
    *   Endemic in South-East Asia (particularly in Chinese populations) and Eskimos.
    *   100% of these tumors carry EBV DNA in the nuclei of the malignant epithelial cells.
    *   Patients show high titers of IgA antibodies to EBV antigens.
3.  **[[Hodgkin Lymphoma]]**
    *   EBV is found in the malignant Reed-Sternberg cells in 30% to 40% of all cases.
    *   Particularly associated with the **Mixed Cellularity** subtype (~70% EBV+) and the **Lymphocyte Depletion** subtype.
4.  **Immunodeficiency-Associated B-cell Lymphomas**
    *   Occurs in settings of profound T-cell deficiency, such as in patients with advanced [[AIDS]] or those on post-transplant immunosuppression.
5.  **Other Neoplasms**
    *   Primary effusion lymphoma, NK-cell lymphomas, and a subset of gastric carcinomas.

### Laboratory Diagnosis

| Diagnostic Modality | Key Findings / Features |
| :--- | :--- |
| **Hematology (Peripheral Smear)** | Absolute lymphocytosis.<br>Presence of >20% Atypical lymphocytes (also called **Downey cells**). These are enlarged, reactive CD8+ Cytotoxic T lymphocytes with abundant cytoplasm that often indents around surrounding RBCs ("ballerina skirt" appearance). |
| **Heterophile Antibody Test** | Also known as the Paul-Bunnell test or **Monospot test**.<br>Detects heterophile antibodies that agglutinate sheep or horse RBCs. Positive during the acute phase of IM. |
| **EBV-Specific Serology** | **Anti-VCA IgM:** Peaks early, highly specific for acute infection.<br>**Anti-VCA IgG:** Appears later, persists for life (indicates past exposure).<br>**Anti-EBNA:** Appears 3-6 weeks post-infection, persists for life.<br>**IgA to EBV antigens:** Strongly associated with Nasopharyngeal carcinoma. |
| **Molecular Methods** | PCR detection of EBV DNA or viral load quantification in blood or CSF. |

### Complications
While generally self-limiting, EBV infections can occasionally result in severe, life-threatening complications:
*   **[[Spleenic artery aneurysm, infarct and rupture#Splenic Rupture|Splenic rupture]]:** The rapidly enlarging spleen is fragile and can rupture even with minor abdominal trauma. This is a surgical emergency.
*   **Neurological:** Cranial nerve palsies, aseptic meningitis, and Guillain-Barre syndrome.
*   **Hematological:** Autoimmune hemolytic anemia and severe thrombocytopenia.
*   **Hepatic:** Marked hepatic dysfunction leading to clinical jaundice and, rarely, fulminant liver failure.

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
