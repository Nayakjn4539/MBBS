---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 450
---

# Diffuse Large B-Cell Lymphoma

### Diffuse Large B-Cell Lymphoma (DLBCL)

Diffuse Large B-Cell Lymphoma (DLBCL) is a highly aggressive neoplasm of mature B-lymphocytes and is the most common form of [[non-Hodgkin lymphoma]] (NHL), accounting for approximately 30% to 35% of all NHL cases in adults. 

#### Epidemiology & Clinical Presentation
*   **Age and Gender:** Most commonly affects older adults (median age between 60 to 70 years) with a slight male preponderance, but it can occur at any age, including in children.
*   **Presentation:** Typically manifests as a rapidly enlarging, symptomatic mass at a single or multiple nodal or extranodal sites.
*   **Nodal Involvement:** Commonly involves cervical, axillary, or supraclavicular [[lymph nodes]].
*   **Extranodal Involvement:** Extremely common. It can arise virtually anywhere in the body. 
    *   Most common primary extranodal site is the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (e.g., stomach, bowel).
    *   Other frequent extranodal sites include the Waldeyer ring (tonsils and adenoids), skin, bone, and [[central nervous system]] (CNS).
    *   Primary or secondary involvement of the liver and [[spleen]] frequently takes the form of large, destructive tumor masses.
*   **Bone Marrow:** Bone marrow involvement is relatively uncommon at presentation and usually occurs late in the disease course. Leukemic phase is rare.

#### Pathogenesis & Molecular Genetics
DLBCL can arise *de novo* or represent a malignant transformation (progression) from a previously existing indolent B-cell neoplasm. 
*   **Transformation:** About 40% of [[follicular lymphoma]] cases progress to DLBCL. It can also evolve from [[chronic lymphocytic leukemia]]/small lymphocytic lymphoma (a phenomenon known as Richter syndrome) or from MALT lymphoma.
*   **Genetic Alterations:** 
    *   Characterized by rearrangements or mutations in the BCL6 gene (a germinal center-specific transcription factor), leading to an inappropriate increase in BCL6 protein.
    *   Translocations involving BCL2 or MYC gene may also be seen. Tumors bearing concurrent translocations of MYC and BCL2 and/or BCL6 are designated as "double-hit" or "triple-hit" lymphomas, which are exceptionally aggressive.

#### Clinicopathological Subtypes
DLBCL is a heterogeneous disease encompassing several morphological and clinical subtypes with distinct infectious etiologies or anatomical predilections.

| Subtype | Salient Features | Pathogenesis / Association |
| :--- | :--- | :--- |
| **Immunodeficiency-associated DLBCL** | Arises in the setting of severe immunosuppression (e.g., advanced HIV/AIDS, post-transplant organ recipients). | Strongly associated with [[Epstein-Barr virus]] (EBV) infection. |
| **Primary Effusion Lymphoma** | Presents as malignant serous effusions in the pleura, pericardium, or peritoneum without a solid tumor mass. Seen mostly in advanced AIDS. | Associated with Kaposi sarcoma herpesvirus (KSHV) / Human herpesvirus 8 (HHV-8). |
| **Mediastinal Large B-cell Lymphoma** | Arises in the mediastinum of young females. Frequently spreads to abdominal viscera and central nervous system. | Prominent sclerosis; lacks specific viral associations. |

#### Morphology
**Gross Pathology:**
*   Involved lymph nodes are enlarged, matted, and their cut surface has a grey-white, "fish-flesh" appearance.
*   In organs like the spleen or liver, it typically produces an isolated large, destructive mass (unlike indolent B-cell lymphomas which tend to produce multifocal, nodular expansion).

**Microscopic Pathology:**
*   **Architecture:** Characterized by a diffuse pattern of growth that completely effaces the normal lymph node architecture.
*   **Cellular Size:** Composed of large neoplastic [[lymphoid cells]] (typically 4 to 5 times the diameter of a small resting lymphocyte).
*   **Cytologic Features:** 
    *   *Nuclei:* Large, round, or oval nuclei. They appear vesicular due to the margination of chromatin to the nuclear membrane.
    *   *Nucleoli:* Prominent and conspicuous. May have 2 to 3 nucleoli adjacent to the nuclear membrane, or a single centrally placed large nucleolus.
    *   *Cytoplasm:* Moderately abundant, which can be pale or basophilic.
*   **Mitotic Activity:** Demonstrates a prominent mitotic index and frequent apoptotic bodies, reflecting rapid cellular proliferation.
*   **Anaplastic Variants:** Some variants may display massive, pleomorphic, multinucleated cells with large inclusion-like nucleoli that morphologically mimic the Reed-Sternberg cells seen in [[Hodgkin lymphoma]].

> [!warning] Diagram Alert
> Microscopic illustration showing a diffuse infiltration of large lymphoid cells with vesicular nuclei, prominent nucleoli, and brisk mitotic figures, completely obliterating the normal nodal architecture

#### Immunophenotype
To establish the B-cell lineage and differentiate it from other neoplasms (like T-cell lymphomas or poorly differentiated carcinomas), [[immunohistochemistry]] is essential.
*   **Positive for pan B-cell markers:** CD19, CD20, CD22, CD79a.
*   **Surface Immunoglobulins:** Express surface [[IgM]] and/or [[IgG]] with light chain restriction.
*   **Germinal Center Markers:** A subset of cases (Germinal Center B-cell-like) will express CD10 and BCL6. 
*   **Negative for:** T-cell markers (e.g., CD3) and usually negative for TdT (terminal deoxynucleotidyl transferase, which differentiates it from lymphoblastic leukemia/lymphoma).

#### Prognosis and Treatment
*   **Course:** Highly aggressive neoplasm that is rapidly fatal if left untreated.
*   **Treatment:** Despite its aggressive nature, it is highly sensitive to treatment. Standard therapy involves combination [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] paired with targeted [[immunotherapy]] (specifically, the anti-CD20 monoclonal antibody, Rituximab). 
*   **Outcome:** With modern therapeutic regimens, complete remission is achieved in 60% to 80% of patients, and a significant proportion (over 50%) are permanently cured. 

***

**Mnemonic to remember key features of DLBCL:**
**L-A-R-G-E**
*   **L**arge cell size (4-5x size of normal lymphocytes)
*   **A**ggressive clinical course
*   **R**ituximab & Chemotherapy responsive (potentially curable)
*   **G**astrointestinal tract is the most common extranodal site
*   **E**volution from indolent lymphomas (Follicular lymphoma, SLL/CLL) can occur

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
