---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 476
---


# Common Variable Immunodeficiency (CVID)

### Overview and Definition
Common variable immunodeficiency (CVID) is a heterogeneous group of inborn errors of immunity characterized by profound hypogammaglobulinemia. It is categorized as a predominantly antibody deficiency disorder. Unlike [[X-linked agammaglobulinemia]] (XLA), patients with CVID typically have a normal B cell number (CD19+ cells) but exhibit an inability of these cells to differentiate into mature, antibody-producing plasma cells, resulting in poor or absent specific antibody responses. Along with defective antibody production, variable defects in T cell number and T cell function may also be observed.

### Epidemiology and Onset
*   **Age of onset:** Symptoms can begin at any age, but presentation typically occurs after 2 years of age, most often becoming clinically apparent in later childhood (e.g., >5 to 10 years of age) or early adulthood.

### Etiopathogenesis
*   The precise etiology in most patients remains unknown, representing a polygenic or complex inheritance pattern.
*   However, with the advent of high-throughput genetic sequencing techniques, monogenic forms of CVID have been identified in approximately 20% of patients.
*   The core defect lies in the immune system's failure to mount proper humoral immune responses and maintain effective immune regulation.

### Clinical Manifestations
The clinical presentation of CVID is highly variable, encompassing an increased susceptibility to infections, immune dysregulation, and an elevated risk of neoplastic diseases.

#### 1. Recurrent Infections
*   **Respiratory Tract:** Recurrent or chronic sinopulmonary infections are the most common presentation. Repeated infections can eventually lead to chronic lung disease and [[bronchiectasis]]. Pathogens frequently include encapsulated bacteria (*Streptococcus pneumoniae*, *Haemophilus influenzae*) and *Mycoplasma*.
*   **Gastrointestinal Tract:** Patients frequently suffer from recurrent or persistent [[Epidemiology & control of acute diarrheal disease|diarrhea]] caused by organisms such as *Giardia lamblia*, *Salmonella*, and *Campylobacter jejuni*.

#### 2. Immune Dysregulation and Autoimmunity
*   **Autoimmune Disorders:** A significant proportion of patients develop [[autoimmune diseases]], most notably autoimmune cytopenias (e.g., autoimmune hemolytic anemia, [[Drug Induced Thrombocytopenia|thrombocytopenia]], and [[leukopenia]]). [[Arthritis]] is also commonly associated.
*   **Organomegaly:** Unlike patients with XLA (who have atrophic lymphoid tissue), children with CVID frequently show marked lymphadenopathy and [[Chronic Liver Disease|hepatosplenomegaly]].
*   **Granulomatous Disease:** Patients can develop granulomatous disease affecting the lungs, liver, and other organs, which can mimic sarcoidosis.

#### 3. Malignancy Risk
*   There is a significantly increased risk of developing lymphoreticular malignancies later in life, particularly B cell lymphoma.

> [!warning] Diagram Alert
> flowchart showing the clinical progression of cvid from recurrent sinopulmonary and gi infections to the development of bronchiectasis, autoimmune cytopenias, and eventual risk of b cell lymphoma

### Diagnostic Evaluation
The diagnosis is established based on clinical suspicion alongside specific immunological and genetic parameters:

| Diagnostic Parameter | Typical Findings in CVID |
| :--- | :--- |
| **Immunoglobulins** | Markedly low levels of total serum [[immunoglobulins]] (IgG, IgA, and often IgM). |
| **Specific Antibodies** | Poor or absent specific antibody responses to both protein and polysaccharide vaccine antigens. |
| **Lymphocyte Subsets** | Normal or near-normal B cell number (CD19+ cells). |
| **Cellular Immunity** | Low levels of lymphocyte proliferation may be seen following mitogen stimulation, indicating variable T cell defects. |
| **Genetic Testing** | Genetic sequencing is utilized to identify specific monogenic defects. |

### Management and Treatment
A multidisciplinary approach is essential for managing both infectious and non-infectious complications.

1.  **Immunoglobulin Replacement Therapy:** The mainstay of treatment is lifelong immunoglobulin replacement therapy to prevent severe infections and significantly improve quality of life. This can be administered as:
    *   Intravenous immunoglobulin (IVIg) every 3 to 4 weeks.
    *   Subcutaneous immunoglobulin (SCIg) given every week.
2.  **Antimicrobial Therapy:**
    *   Prompt and aggressive treatment of acute bacterial infections is required.
    *   Antibiotic prophylaxis is recommended for patients experiencing recurrent infections despite adequate immunoglobulin replacement.
3.  **Targeted Therapy:** If a specific molecular defect is identified via genetic sequencing, treatment may be tailored to the underlying genetic etiology.
4.  **Surveillance:** Routine monitoring for the development of bronchiectasis (via imaging and pulmonary function tests), autoimmune disorders, and [[lymphoma]].

### Mnemonic
To remember the key features of CVID, use the mnemonic **"CVID"**:
*   **C** - **C**ytopenias (autoimmune) & **C**apsulated organisms
*   **V** - **V**ariable T cell defects & **V**ariable age of onset (usually >2 years)
*   **I** - **I**mmunoglobulins are low (but normal B cells)
*   **D** - **D**iarrhea (Giardia/Salmonella) & **D**elayed diagnosis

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
