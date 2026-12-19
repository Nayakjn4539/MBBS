---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 160
---

# Sjogren Syndrome

### Sjögren Syndrome

Sjögren syndrome is a chronic systemic autoimmune disease characterized by immune-mediated destruction of exocrine glands, predominantly the lacrimal glands and [[salivary glands]]. This immune destruction leads to a characteristic clinical presentation of profound dryness of the eyes and mouth.

#### Classification
Sjögren syndrome can manifest in two distinct clinical forms:
*   **Primary Sjögren Syndrome (Sicca Syndrome):** Occurs as an isolated disorder without another underlying connective tissue disease.
*   **Secondary Sjögren Syndrome:** More common, occurring in association with another autoimmune disease. It is classically associated with [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[systemic lupus erythematosus]], [[polymyositis]], [[scleroderma]], [[vasculitis]], and [[mixed connective tissue disease]].
*   *Classic Triad:* The syndrome is often classically described by the triad of dry eyes, dry mouth, and rheumatoid arthritis.

#### Etiology and Pathogenesis

The exact etiology of Sjögren syndrome remains elusive, but it is believed to result from an autoimmune T-cell reaction against an unknown self-antigen expressed in the exocrine glands. 

*   **Viral Triggers:** The initial trigger may be a viral infection (such as [[Epstein-Barr virus]] or human T-cell leukemia virus-1) of the salivary glands. This infection causes local death of salivary epithelial cells and the release of tissue self-antigens.
*   **Genetic Susceptibility:** Occurs in genetically susceptible individuals, with a weak association with specific HLA alleles.
*   **Cellular Immunity:** The aberrant immune response involves the escape of tolerance by CD4+ T cells and [[B cells]] specific to self-antigens, leading to activation and tissue destruction followed by [[fibrosis]].
*   **Humoral Immunity (Autoantibodies):** B-cell hyperactivity leads to the production of multiple autoantibodies.

| Autoantibody | Diagnostic Significance |
| :--- | :--- |
| **Anti-SS-A (Ro)** | Found in 70-95% of patients; highly sensitive serologic marker. |
| **Anti-SS-B (La)** | Found in 70-95% of patients; highly sensitive serologic marker. |
| **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis\|Rheumatoid factor]]** | Positive in up to 75% of patients, regardless of coexisting rheumatoid arthritis. |
| **Antinuclear antibodies (ANA)** | Detected in 50% to 80% of patients. Often display a speckled or nucleolar pattern. |

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of Sjogren syndrome starting from viral trigger and genetic susceptibility to autoantibody production and gland destruction

#### Morphology and Histopathology

The primary targets are the lacrimal glands and salivary glands, but other exocrine glands (respiratory tract, gastrointestinal tract, and vagina) may also be involved. 

*   **Early Stage:** The earliest histologic finding is periductal and perivascular lymphocytic infiltration. The infiltrate is predominantly composed of activated CD4+ T cells and some B cells, including plasma cells.
*   **Progressive Stage:** The lymphocytic infiltrate becomes intensely dense, and lymphoid follicles with germinal centers may form. 
*   **Ductal Changes:** The ductal lining epithelial cells undergo [[hyperplasia]], which obstructs the ducts.
*   **Late Stage:** Progressive [[atrophy]] of the acini, fibrosis, and hyalinization occur. Ultimately, the glandular parenchyma is completely atrophied and replaced by adipose tissue (fat).

#### Clinical Features

Symptoms primarily arise from the destruction of exocrine glands, but systemic manifestations can also occur.

**1. Glandular Manifestations:**
*   **Keratoconjunctivitis sicca (Dry Eyes):** The lack of tears leads to the drying of the corneal epithelium. Patients present with blurred vision, burning, and itching. Chronic dryness can lead to inflammation, erosion, and ulceration of the cornea and conjunctiva.
*   **[[Xerostomia]] (Dry Mouth):** Causes difficulty in swallowing solid foods, a decrease in taste sensation, and the formation of cracks and fissures in the mouth. The oral mucosa may undergo atrophy.
*   **Other Mucosal Surfaces:** Dryness and crusting of the nose can lead to ulcerations and perforation of the nasal septum.

**2. Extraglandular Manifestations:**
Extraglandular disease develops in approximately one-third of patients.
*   Synovitis
*   Pulmonary fibrosis
*   Peripheral neuropathy

#### Complications and Neoplastic Risk

The intense lymphoid infiltrate within the salivary glands places these patients at a high risk for developing malignant [[lymphoid neoplasms]].
*   There is a markedly increased risk of developing [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]].
*   Specifically, patients frequently develop [[marginal zone lymphoma]].
*   This complication classically presents as late-stage, unilateral enlargement of the parotid gland during the disease course.

***

**Mnemonic to remember Sjögren Syndrome:**
**"SICCA"**
*   **S**alivary and tear glands destroyed
*   **I**ncreased risk of B-cell lymphoma (Marginal zone)
*   **C**onnective tissue disease association (Secondary form)
*   **C**D4+ T cell infiltration
*   **A**nti-Ro (SS-A) and Anti-La (SS-B) antibodies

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
