---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 443
---

# Chronic Non Specific Lymphadenitis

### Chronic Non-Specific Lymphadenitis

**Overview**
Chronic Non-Specific Lymphadenitis (often referred to as Reactive Lymphadenitis) is the chronic inflammatory enlargement of [[Lymph Nodes]] occurring secondary to a wide variety of non-specific antigenic stimuli. It represents an active, localized immunologic response against foreign antigens, leading to cellular proliferation within distinct functional compartments of the [[Lymph Node]]. 

**Gross Morphology**
*   The affected Lymph Nodes are typically **enlarged**, **firm**, and **non-tender**.
*   The cut surface is usually uniform, grey-white, and may occasionally display a prominent nodular appearance.

> [!warning] Diagram Alert
> histological zones of a normal lymph node showing the cortex (B-cell zone), paracortex (T-cell zone), and medulla, alongside the three corresponding patterns of reactive hyperplasia

**Microscopic Patterns**
Depending on the specific type of antigenic stimulus, the reactive changes take one of three distinct microscopic patterns:

#### 1. Follicular Hyperplasia
This pattern represents a prominent **B-cell response** and primarily affects the cortical region of the Lymph Node.
*   **Pathology:** Marked enlargement and prominence of the Germinal Centers within the Lymphoid Follicles.
*   **Microscopic Features:**
    *   Proliferation of mitotically active [[B Lymphocytes]] (centrocytes and centroblasts).
    *   Abundant presence of highly active phagocytic cells containing engulfed nuclear debris (commonly known as Tingible Body Macrophages).
    *   The surrounding parafollicular and medullary regions become highly cellular, containing a varying mix of Plasma Cells, Histiocytes, [[Leukocyte Classification#Neutrophils|Neutrophils]], and [[Eosinophil Structure and Function|Eosinophils]].
*   **Common Causes:**
    *   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]
    *   [[Toxoplasmosis]]
    *   [[Syphilis]]
    *   Early stages of HIV Infection ([[AIDS]])

*Mnemonic for causes of Follicular Hyperplasia:* **RATS**
*   **R** - Rheumatoid Arthritis
*   **A** - AIDS / HIV Infection
*   **T** - Toxoplasmosis
*   **S** - Syphilis

#### 2. Paracortical Hyperplasia
This pattern represents a **T-cell response** and involves the interfollicular zones.
*   **Pathology:** Expansion of the Paracortex (the specific T-cell region of the node) due to reactive changes. The extensively expanded paracortex may encroach upon and compress the adjacent B-cell follicles.
*   **Microscopic Features:**
    *   Dense infiltration by activated [[T Lymphocytes]] (immunoblasts).
    *   Prominent proliferation of high endothelial venules.
*   **Common Causes:**
    *   Viral infections, classically [[Epstein-Barr Virus]] (EBV) which causes [[Infectious Mononucleosis]].
    *   Following certain Vaccinations (e.g., smallpox).
    *   Drug reactions (e.g., [[Phenytoin]]).

*Mnemonic for causes of Paracortical Hyperplasia:* **VIP**
*   **V** - Vaccinations
*   **I** - Infections (Viral, especially Epstein-Barr Virus)
*   **P** - Phenytoin (Drug reactions)

#### 3. [[Sinus Histiocytosis]] (Reticular Hyperplasia)
This pattern represents a **macrophage response** and involves the lymphatic sinusoids.
*   **Pathology:** Noticeable expansion and distension of the subcapsular and trabecular lymphatic sinuses.
*   **Microscopic Features:**
    *   Marked hypertrophy of the lining Endothelial Cells.
    *   Significant increase in the number of [[Macrophages]] (Histiocytes) within the sinus spaces. These cells are derived from circulating Blood Monocytes and are actively recruited to engulf particulate matter or tumor antigens.
*   **Common Causes:**
    *   Characteristically seen in Lymph Nodes draining regional cancers (representing a reactive immune response to tumor products, antigens, and necrotic tissue debris).

### Summary of Reactive Lymphadenitis Patterns

| Pattern | Primary Compartment | Major Cell Type Involved | Common Associated Conditions |
| :--- | :--- | :--- | :--- |
| **Follicular Hyperplasia** | Cortex (Follicles) | B Lymphocytes, Tingible Body Macrophages | Rheumatoid Arthritis, Toxoplasmosis, Syphilis, HIV Infection |
| **Paracortical Hyperplasia** | Paracortex | T Lymphocytes (Immunoblasts) | Viral infections (Epstein-Barr Virus), Vaccinations, Phenytoin |
| **Sinus Histiocytosis** | Subcapsular & Trabecular Sinuses | Macrophages (Histiocytes), Endothelial Cells | Lymph Nodes draining cancers |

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
