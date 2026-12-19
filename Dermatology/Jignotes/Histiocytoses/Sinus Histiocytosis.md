---
status: pending
tags: []
subject: Dermatology
topic: Histiocytoses
up: 308
---

# Sinus Histiocytosis

### Sinus Histiocytosis with Massive Lymphadenopathy (Rosai-Dorfman Disease)

#### Overview
*   Sinus histiocytosis with massive lymphadenopathy (SHML), more commonly referred to as Rosai-Dorfman disease, is a rare, benign non-Langerhans cell histiocytosis.
*   It typically presents as a systemic condition with pronounced lymph node enlargement, though isolated cutaneous forms frequently occur. 

#### Epidemiology
*   **Age of Onset:** Systemic disease usually appears in patients in the first or second decade of life. In contrast, patients with strictly cutaneous Rosai-Dorfman disease tend to be older, typically presenting between 40 to 60 years of age.
*   **Gender:** Males are affected more frequently than females.
*   **Race:** Black individuals are especially susceptible to developing the condition.

#### Clinical Features

**Systemic Manifestations**
*   **Lymphadenopathy:** Characterized by massive, painless, bilateral cervical lymphadenopathy.
*   **Constitutional Symptoms:** Often presents as a febrile illness.
*   **Extranodal involvement:** Occurs in approximately 40% of cases, with the skin being the single most common extranodal site.

**Cutaneous Manifestations**
*   Overall, about 10% of patients with SHML develop skin lesions.
*   Approximately 3% of patients have disease detectable *only* in the skin (termed cutaneous sinus histiocytosis or cutaneous Rosai-Dorfman disease).
*   **Morphology:** Lesions consist of isolated or disseminated yellow-brown papules, pustules, or nodules. 
*   **Other patterns:** May also manifest as macular erythema or large annular lesions that clinically mimic [[granuloma annulare]].

#### Laboratory Findings
Routine blood work often reveals non-specific but prominent hematologic and inflammatory abnormalities:
*   Polyclonal hyperglobulinemia
*   [[Leukocytosis]]
*   [[Definition and Classification of Anemia|Anemia]]
*   Elevated ESR (ESR)

#### Histopathology and Immunohistochemistry
Accurate diagnosis relies on identifying the characteristic cellular infiltrate on tissue biopsy. In some cutaneous cases, the histology can be somewhat nonspecific, and evaluation of lymph node involvement or other organs becomes necessary to clarify the diagnosis.

*   **Dermal Infiltrate:** Nodular and diffuse infiltration of the dermis by large, foamy histiocytes, accompanied by a dense background infiltrate of [[lymphocytes]] and plasma cells.
*   **Emperipolesis:** The most important diagnostic histologic hallmark. It is the active penetration and presence of intact lymphocytes (and occasionally plasma cells) within the cytoplasm of the histiocytic cells. *Note: While highly characteristic, emperipolesis is not strictly pathognomonic for this disease.*
*   **Lymphatic involvement:** Foamy histiocytes can frequently be observed packing the dermal lymphatic channels.

> [!warning] Diagram Alert
> histologic illustration showing emperipolesis with intact lymphocytes engulfed inside the cytoplasm of a large foamy histiocyte

**Immunophenotype and Electron Microscopy**

| Diagnostic Marker | Status in Rosai-Dorfman Disease |
| :--- | :--- |
| **[[Tumour Markers\|S-100]]** | Positive |
| **CD4** | Positive |
| **Factor XIIIa** | Positive |
| **[[Langerhans Cell Histiocytosis\|Birbeck granules]]** (on EM) | Negative |

#### Mnemonic for Rosai-Dorfman Disease
Remember the acronym **ROSAI**:
*   **R** - **R**ed/yellow-brown skin nodules & **R**aised erythrocyte sedimentation rate
*   **O** - **O**ur cells eaten intact (**Emperipolesis**)
*   **S** - **S-100** positive (and negative for **Birbeck granules**)
*   **A** - **A**denopathy (massive cervical lymphadenopathy)
*   **I** - **I**mmunoglobulins elevated (**Polyclonal hyperglobulinemia**)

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
