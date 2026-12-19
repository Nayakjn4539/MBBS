---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 478
---

### IgG Subclass Deficiency

**IgG subclass deficiency** is a form of Inborn Errors of Immunity (previously grouped under primary immunodeficiencies) characterized by a significant decrease in one or more of the four IgG subclasses, despite the patient often presenting with normal or even elevated total IgG levels. 

#### Functions of Normal IgG Subclasses
To understand the clinical manifestations of this deficiency, it is vital to know the specific roles of each IgG subclass:
*   **IgG1**: Provides protection against **bacterial pathogens**, particularly targeting protein antigens like those in [[diphtheria]] and [[tetanus]].
*   **IgG2**: Protects against **capsular polysaccharide antigens**. This is crucial for defense against encapsulated bacteria such as *Streptococcus pneumoniae* (pneumococci) and *Hemophilus influenzae*.
*   **IgG3**: Possesses primary **antiviral properties**.
*   **IgG4**: Exhibits **antiparasitic activity**.

> **Mnemonic for IgG Subclass Targets:**
> **B**ig **C**apsules **V**iolate **P**arasites 
> *   IgG**1**: **B**acteria (Proteins)
> *   IgG**2**: **C**apsules (Polysaccharides)
> *   IgG**3**: **V**iruses
> *   IgG**4**: **P**arasites

> [!warning] Diagram Alert
> table showing the 4 IgG subclasses correlated with their target pathogens and relative prevalence

#### Clinical Features and Pathogenesis
*   **Total [[IgG]]**: Children with a deficiency in one of these specific subclasses may still exhibit a normal, or sometimes elevated, total serum IgG level. This can make diagnosis tricky if specific subclasses are not measured.
*   **Recurrent Infections**: The clinical presentation heavily depends on which subclass is deficient. 
    *   Deficiencies in **IgG2** and **IgG4** strongly predispose the child to recurrent chest infections, particularly those caused by *Pneumococcus*.
*   **Association with [[IgA Deficiency]]**: IgG subclass deficiency frequently co-exists with IgA deficiency. Patients with isolated IgA deficiency may remain entirely asymptomatic, but if an IgG subclass deficiency is concurrently present, they are highly prone to developing recurrent mild respiratory infections.

#### Diagnosis
*   **Quantitative Immunoglobulin Estimation**: Initial screening showing normal total IgG does not rule out the condition. 
*   **IgG Subclass Assays**: Specific quantification of IgG1, IgG2, IgG3, and IgG4 levels must be performed and compared against age-matched normal ranges. 
*   **Specific Antibody Response**: Evaluating the immune response to protein antigens (e.g., anti-tetanus antibodies) and polysaccharide antigens (e.g., anti-pneumococcal antibodies) helps confirm functional deficits.

#### Management and Treatment
The therapeutic approach depends on the severity of the symptoms and the specific subclass involved:
*   **Prophylactic Antimicrobial Therapy**: Long-term prophylactic use of antibiotics, typically [[cotrimoxazole]] or [[azithromycin]], is indicated and required for some symptomatic children, especially those with **IgG1 deficiency** and **IgG3 deficiency**.
*   **Immunoglobulin Replacement Therapy**: For patients with severe or refractory disease, such as those with **IgG2 subclass deficiency** (or combined IgG subclass and IgA defects), regular replacement therapy is required. This can be administered as:
    *   **[[Immunoglobulins|Intravenous immunoglobulin]] (IVIg)**: Given every 3–4 weeks.
    *   **Subcutaneous immunoglobulin (SCIg)**: Given every week.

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
