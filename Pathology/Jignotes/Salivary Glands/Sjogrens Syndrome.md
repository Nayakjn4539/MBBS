---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 559
---

# Sjogrens Syndrome

### Sjögren's Syndrome

**Definition** 
Sjögren's syndrome is a chronic, systemic autoimmune inflammatory disease characterized by the immunologically mediated destruction of [[Cholinergic Drugs|exocrine glands]], predominantly targeting the lacrimal glands and salivary glands. This glandular destruction leads to the classic clinical presentation of dry eyes (keratoconjunctivitis sicca) and dry mouth ([[xerostomia]]). 

#### Classification
The disease presents in two distinct clinical forms:
*   **Primary Sjögren's syndrome (Sicca syndrome):** The condition occurs as an isolated, primary disorder without any other associated systemic autoimmune disease.
*   **Secondary Sjögren's syndrome:** The more common presentation. It occurs in association with another underlying autoimmune condition. 

| Primary Sjögren's Syndrome | Secondary Sjögren's Syndrome |
| :--- | :--- |
| Isolated entity | Associated with other [[autoimmune diseases]] |
| Also known as Sicca syndrome | Most commonly associated with [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] |
| Can present with severe glandular symptoms | Also seen with [[systemic lupus erythematosus]], [[polymyositis]], [[scleroderma]], and [[mixed connective tissue disease]] |

#### Aetiopathogenesis
The exact etiology is multifactorial, involving genetic, environmental, and immunological factors:
1.  **Viral Trigger:** The initial trigger is hypothesized to be a viral infection of the salivary glands, commonly implicating the [[Epstein-Barr virus]] (EBV) or human T-cell leukemia virus-1 (HTLV-1).
2.  **Cellular Injury:** The viral infection leads to the local death of salivary epithelial cells and the subsequent release of hidden tissue self-antigens.
3.  **Immune Activation:** In individuals with a genetic susceptibility (associated with specific HLA alleles), autoreactive CD4+ T cells and [[B cells]] escape tolerance and mount an aggressive immune response against these self-antigens. 
4.  **Glandular Destruction:** The ensuing local immune reaction causes progressive tissue damage, ultimately leading to [[fibrosis]] and loss of glandular secretory function.

> [!warning] Diagram Alert
> flowchart depicting the pathogenesis of sjogren's syndrome from viral trigger and genetic susceptibility to immune activation and eventual glandular fibrosis

#### Clinical Features
**1. Glandular Manifestations:**
*   **Oral:** Xerostomia (dry mouth) causes a lack of saliva, difficulty in swallowing solid foods, decreased taste sensation, and the development of cracks and fissures in the buccal mucosa. 
*   **Ocular:** Keratoconjunctivitis sicca (dry eyes) presents with eye discomfort, blurred vision, a burning sensation, and severe itching. It can progress to corneal ulceration and conjunctival infections.
*   **Physical Signs:** Painless, bilateral enlargement of the salivary glands (especially the parotid glands) is frequently observed.

**2. Extraglandular Manifestations:**
Present in approximately one-third of patients and include:
*   Synovitis
*   Pulmonary fibrosis
*   Peripheral neuropathy

> **Mnemonic:** To remember the classic triad of Sjögren's Syndrome, think of the **3 D's**:
> **D**ry mouth (xerostomia)
> **D**ry eyes (keratoconjunctivitis sicca)
> **D**estruction of glands by autoantibodies (Anti-SSA/Anti-SSB)

#### Laboratory Diagnosis & Autoantibodies
Serological testing is critical for establishing the diagnosis, as patients frequently reveal a specific profile of autoantibodies.

| Autoantibody Marker | Diagnostic Significance |
| :--- | :--- |
| **Antinuclear antibodies (ANA)** | Positive in the vast majority of patients; highly sensitive but not specific. |
| **Anti-SSA (anti-Ro) antibodies** | Highly specific for Sjögren's syndrome; often correlates with early disease onset and longer duration. |
| **Anti-SSB (anti-La) antibodies** | Highly specific for Sjögren's syndrome; strongly associated with the disease alongside anti-SSA. |
| **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis\|Rheumatoid factor]] (RF)** | Frequently positive, even in the primary form of the disease without coexisting rheumatoid arthritis. |

#### Morphology (Pathology of Salivary Glands)
A biopsy of the minor salivary glands (typically taken from the inner lip) is the gold standard for histopathological diagnosis. The morphologic changes reflect a progressive, destructive immune reaction.

*   **Early Stage:** 
    *   The earliest histological finding is dense periductal lymphocytic infiltration and perivascular lymphocytic infiltration.
    *   The cellular infiltrate is predominantly composed of activated CD4+ T cells, B cells, and plasma cells.
*   **Intermediate Stage:**
    *   As the disease progresses, the lymphocytic infiltrate becomes extremely intense and voluminous.
    *   Formation of hyperplastic lymphoid follicles complete with active germinal centers occurs within the glandular parenchyma. 
    *   The epithelial cells lining the salivary ducts undergo hyperplasia, often causing total obstruction of the ductal lumens.
*   **Late Stage:**
    *   There is progressive, severe atrophy of the salivary acini.
    *   The functional glandular tissue is gradually replaced by fibrosis, hyalinization, and adipose tissue (fat).

> [!warning] Diagram Alert
> microscopic view of a minor salivary gland biopsy showing dense periductal lymphocytic infiltrates forming lymphoid follicles with germinal centers alongside acinar atrophy

#### Complications and Prognosis
*   **Malignant Transformation:** The most feared complication of Sjögren's syndrome is the greatly increased risk of developing [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]] (up to a 40-fold increased risk compared to the general population). 
*   **Lymphoma Subtype:** The vast majority of these are extranodal marginal zone lymphomas, commonly referred to as MALToma (Mucosa-Associated Lymphoid Tissue lymphoma). 
*   **Pathogenesis of Lymphoma:** The chronic antigenic stimulation in the inflamed salivary glands drives a polyclonal-to-monoclonal transition. Initially, the intense lymphoid infiltrate may histologically mimic a [[lymphoma]] (pseudolymphoma) before true monoclonal malignant transformation occurs.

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
