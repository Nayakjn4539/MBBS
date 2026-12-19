---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 477
---

# IgA deficiency

### Overview and Epidemiology
IgA deficiency is one of the most common forms of primary immunodeficiency (part of the inborn errors of immunity). It is defined by decreased or absent levels of serum [[IgA#Immunoglobulin A|Immunoglobulin A]] (IgA) in the presence of normal levels of IgG and IgM. 
*   **Normal Physiology**: Secretory IgA is a crucial component of the adaptive immune system and acts as the primary defense mechanism on mucosal surfaces (respiratory, gastrointestinal, and genitourinary tracts), where it provides antiviral and antibacterial activity. 
*   **Developmental Note**: IgA is the latest antibody to be produced in children. Normal IgA producing plasma cells are typically not found in significant numbers until around 5 years of age.

### Clinical Features
The majority of affected individuals do not have a clinically significant [[Acquired Immunodeficiency Syndrome|immunodeficiency]] and may remain entirely **asymptomatic** throughout their lives. When symptoms do occur, they usually involve mucosal surfaces.

| System / Category | Key Clinical Manifestations |
| :--- | :--- |
| **Respiratory** | Recurrent mild upper respiratory tract infections and sinopulmonary infections. |
| **Gastrointestinal** | Recurrent or persistent [[giardiasis]] (infection by *[[Giardia lamblia]]*), chronic diarrhea. |
| **Autoimmune/Allergic** | Increased incidence of [[autoimmune diseases]] (especially [[celiac disease]], [[systemic lupus erythematosus]], and [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]) and atopic conditions (like [[allergic rhinitis]] and [[asthma]]). |
| **Progression** | May occasionally evolve into [[Common Variable Immunodeficiency]] (CVID) later in life. |

*Note: Clinical manifestations tend to be more severe if an associated [[IgG subclass deficiency]] (especially IgG2 or IgG4) is concurrently present.*

### Diagnostic Evaluation
Diagnosis is established through serological testing and careful interpretation.
*   **Quantitative Immunoglobulins**: Reveals profoundly low or absent serum IgA. Serum IgG and IgM levels remain within the normal range.
*   **B-cell and T-cell function**: Usually normal. Normal numbers of circulating B cells (CD19+) and T cells (CD3+). 
*   **Celiac Disease Screening Caution**: Patients with IgA deficiency will have **false-negative results** on standard IgA-based serological tests for celiac disease (such as IgA anti-tissue transglutaminase antibodies (IgA tTGA) or IgA anti-endomysial antibodies (IgA EMA)). 
    *   *Correction*: IgG tTGA and/or IgG EMA serological tests must be carried out to accurately screen for celiac disease in these patients.

> [!warning] Diagram Alert
> Flowchart depicting the diagnostic approach to suspected IgA deficiency, including when to check IgG subclasses and how to modify Celiac disease screening protocols.

### Management and Precautions
Patients who are asymptomatic do not require any specific therapy or routine immunoglobulin replacement therapy. 

*   **Infection Management**: Prompt use of appropriate antibiotics for respiratory or gastrointestinal infections. Prophylactic antibiotics may be considered if the patient has a concurrent IgG subclass deficiency leading to frequent, severe infections.
*   **Blood Products and Immunoglobulins**: Patients with complete IgA deficiency can form anti-IgA antibodies upon exposure to foreign IgA. 
    *   Administration of blood products containing IgA, such as standard Human Normal Immunoglobulin or Diphtheria Antitoxin, is **contraindicated** due to the high risk of severe anaphylactoid reactions or [[anaphylaxis]].
    *   If blood transfusions are absolutely necessary, **washed red blood cells** or blood from an IgA-deficient donor should be used.

### Easy to Remember Mnemonic
**The 6 A's of IgA Deficiency:**
*   **A**symptomatic (most common presentation)
*   **A**irway infections (recurrent sinopulmonary)
*   **A**limentary tract infections (especially Giardia)
*   **A**utoimmune diseases (Celiac, SLE)
*   **A**topy/Allergy (Asthma, eczema)
*   **A**naphylaxis (risk during blood/IVIg transfusions)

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
