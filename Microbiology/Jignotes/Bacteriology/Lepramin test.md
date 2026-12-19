---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 141
---

# Lepramin test

# Lepromin Test

### Overview and Principle
The [[Lepramin test#Lepromin Test|Lepromin test]] is an intradermal skin test used to determine the immune status of an individual against **[[Mycobacterium leprae]]**, the causative agent of **[[Leprosy]]** (also known as **Hansen's disease**). 

*   **Principle:** It is based on **delayed hypersensitivity** (**[[Type IV hypersensitivity reaction]]**). 
*   **Antigen Used:** It utilizes **lepromin**, which is a standardized, sterilized extract of **lepromatous tissue** containing killed *Mycobacterium leprae* bacilli (traditionally extracted from infected human tissue or nine-banded armadillos).
*   **Primary Indicator:** It specifically assesses the host's **[[Cell Mediated Immunity]]** (CMI) against the bacilli.

> [!warning] Diagram Alert
> flowchart showing the intradermal injection of lepromin antigen leading to either a positive cell mediated immune response with granuloma formation or a negative anergic response

### Types of Reactions
When the lepromin antigen is injected intradermally, two types of reactions can be observed in a sensitized individual:

1.  **Fernandez reaction (Early Reaction):**
    *   **Time of reading:** 48 to 72 hours.
    *   **Presentation:** Erythema and induration at the site of injection.
    *   **Significance:** Indicates prior exposure to *Mycobacterium leprae* (similar to the tuberculin test).
2.  **Mitsuda reaction (Late Reaction):**
    *   **Time of reading:** 21 days (3 weeks).
    *   **Presentation:** A nodular infiltration or granuloma formation at the injection site.
    *   **Significance:** Indicates the capability of the host to mount a strong **cell-mediated immune response** against the pathogen. It is the more clinically relevant reading for determining the patient's immune status and prognosis.

> **Mnemonic:** 
> * **F**ast **F**ernandez (read in a **F**ew days)
> * **M**itsuda takes a **M**onth (read in 3-4 weeks/21 days)

### Interpretation in the Leprosy Spectrum
The results of the Lepromin test directly correlate with the **Ridley-Jopling classification** of leprosy, reflecting the inverse relationship between **Cell Mediated Immunity** and bacterial load.

| **Leprosy Type** | **Clinical Form** | **Cell-Mediated Immunity (CMI)** | **Lepromin Test Result** |
| :--- | :--- | :--- | :--- |
| **TT** | **Tuberculoid leprosy** | Intact / Highly Active | **Strongly Positive** (+++) |
| **BT** | **Borderline tuberculoid leprosy** | Moderate | **Positive** (+ or ++) |
| **BB** | **Mid-borderline leprosy** | Variable | **Variable / Negative** (+ or -) |
| **BL** | **Borderline lepromatous leprosy** | Poor | **Negative** (-) |
| **LL** | **Lepromatous leprosy** | Grossly Impaired / Deficient | **Strongly Negative** (-) |

### Clinical Utility
It is highly critical to understand what the Lepromin test is used for, and what it is *not* used for in clinical practice.

**What it IS used for:**
*   **Classification:** Helps classify the disease spectrum (differentiating Tuberculoid leprosy from Lepromatous leprosy).
*   **Prognosis:** 
    *   A **positive test** indicates a *good prognosis* because it shows the patient has intact **Cell Mediated Immunity** capable of localizing the infection.
    *   A **negative test** indicates a *poor prognosis* because the patient lacks the cellular immune response, allowing for disseminated disease and uncontrolled bacterial multiplication.
*   **Assessment of Resistance:** Measures the immunological resistance of individuals residing in endemic areas.

**What it is NOT used for:**
*   **Diagnosis:** The Lepromin test is **never used for diagnosis**. 
    *   *Reason 1:* Healthy individuals in endemic regions may test positive simply due to prior environmental exposure without active disease.
    *   *Reason 2:* Patients with active, severe **Lepromatous leprosy** will test completely negative due to immune anergy to the bacillus. Using it as a diagnostic tool would lead to false negatives in the most infectious patients.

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
