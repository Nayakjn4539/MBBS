---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 472
---

# DiGeorge Syndrome

### Overview and Genetics
DiGeorge syndrome is a primary immunodeficiency disorder and a multisystem genetic condition caused by a microdeletion on the long arm of chromosome 22 (specifically chromosome 22q11.2). It has an estimated incidence of 1 in 3000 live births. 
*   **Inheritance**: It typically occurs as a sporadic *de novo* mutation but can follow an autosomal dominant inheritance pattern.
*   **Pathophysiology**: The genetic deletion leads to a failure of migration of [[neural crest cells]] into the third pharyngeal pouch and fourth pharyngeal pouch during early embryological life. This defective embryogenesis results in the maldevelopment or absence of the thymus gland and [[parathyroid glands]], alongside anomalies of the aortic arch and facial structures.

> [!warning] Diagram Alert
> Flowchart illustrating the failure of neural crest cell migration into the 3rd and 4th pharyngeal pouches and the resulting multi-organ anomalies in DiGeorge Syndrome

### Clinical Features
The clinical presentation is highly variable but classically affects multiple organ systems. 

**1. Immunological Manifestations**
*   **Thymic hypoplasia or Aplasia**: Results in defective T-cell function and impaired [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]].
*   **Infection Susceptibility**: Patients have a variable T-cell defect ranging from a mildly increased susceptibility to viral and fungal infections to a profound [[severe combined immunodeficiency]] (SCID)-like picture. 
*   **Humoral Immunity**: While immunoglobulin levels may be normal, specific antibody production can be reduced due to the lack of T-helper cell function.
*   **Autoimmunity**: There is an increased risk of developing associated [[autoimmune diseases]].

**2. Endocrinological Manifestations**
*   **[[Hypoparathyroidism]]**: The parathyroid glands may be absent or hypoplastic, resulting in decreased secretion of [[parathyroid hormone]] (PTH).
*   **[[Hypocalcemia]]**: Low PTH leads to low serum calcium and elevated serum phosphate levels.
*   **Clinical Signs**: Often presents in the neonatal period as neonatal hypocalcemia, leading to tetany, jitteriness, or [[seizures]]. It may be transient and improve with age, but requires close monitoring.

**3. Cardiovascular Anomalies**
[[Congenital heart disease]] is present in a large majority of cases, particularly conotruncal cardiac anomalies (malformations of the outflow tracts). Common defects include:
*   [[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]]
*   Interrupted aortic arch
*   Truncus arteriosus
*   [[Ventricular septal defect]] (VSD)

**4. Craniofacial Dysmorphism**
Affected children often exhibit a characteristic facial appearance (facies):
*   Hypertelorism and an antimongoloid slant of the eyes
*   [[Micrognathia]] (small jaw) and short philtrum
*   Low-set, malformed ears with a notched pinna
*   Fish-shaped mouth
*   Cleft palate, high-arched palate, or bifid uvula

**5. Other Associations**
*   Associated with Pierre Robin syndrome / sequence (cleft palate, micrognathia, and airway obstruction).
*   Increased likelihood of [[sensorineural deafness]] or [[conductive deafness]]; all patients require audiological follow-up.

### Mnemonic for Clinical Features
To remember the core features of DiGeorge syndrome, use the mnemonic **CATCH-22**:
*   **C** - **C**ardiac abnormalities (e.g., Tetralogy of Fallot, interrupted aortic arch)
*   **A** - **A**bnormal facies
*   **T** - **T**hymic hypoplasia/aplasia (leading to T-cell deficiency)
*   **C** - **C**left palate
*   **H** - **H**ypocalcemia (due to hypoparathyroidism)
*   **22** - Chromosome 22q11.2 microdeletion

### Investigations and Diagnosis

| Category | Investigation | Expected Findings in DiGeorge Syndrome |
| :--- | :--- | :--- |
| **Genetics** | [[Fluorescence in situ hybridization]] (FISH) or Chromosomal microarray | Confirms the chromosome 22q11.2 deletion. |
| **Biochemistry** | Serum electrolytes and hormones | Low serum calcium, elevated serum phosphate, and inappropriately low parathyroid hormone. |
| **Immunology** | Lymphocyte subsets and [[Immunoglobulins]] | Reduced absolute lymphocyte count (specifically [[T Cells\|T-cells]]/CD3+); immunoglobulins may be normal but specific antibody responses may be blunted. |
| **Imaging** | Chest X-ray | Absent or reduced thymic shadow in the anterior mediastinum. |
| **Cardiology** | Echocardiography | Identifies specific congenital heart defects (e.g., truncus arteriosus, VSD). |

### Management 
The management of DiGeorge syndrome requires a multidisciplinary approach involving immunology, endocrinology, cardiology, and allied therapies.

*   **Management of Immunodeficiency**:
    *   **Infection Prophylaxis**: Administration of prophylactic antibiotics or antifungals may be necessary depending on the degree of T-cell defect.
    *   **Vaccines**: **Avoid** all live-attenuated vaccines in patients with severe T-cell deficiency.
    *   **Blood Transfusions**: If blood products are required, strictly use **irradiated blood products** to prevent fatal [[Hematopoetic Stem cell Transplantation|graft-versus-host disease]] (GVHD). 
    *   **Severe Cases**: Patients with profound [[cellular immunodeficiency]] (resembling SCID) may require thymus transplantation or hematopoietic stem cell transplantation. Normally, a degree of spontaneous immunological recovery can take place over time in milder cases.
*   **Management of Endocrine Defects**:
    *   Acute symptomatic hypocalcemia (seizures/tetany) requires intravenous calcium gluconate.
    *   Long-term maintenance involves oral [[calcium supplements]] and active [[Vitamin D]] analogs (e.g., calcitriol).
*   **Management of Cardiac Defects**:
    *   Surgical correction or palliation of the underlying congenital heart disease (e.g., VSD closure, repair of Tetralogy of Fallot). The nature and severity of the cardiac lesion largely determine the overall prognosis.
*   **Supportive Therapy**:
    *   Speech and language therapy for cleft palate and feeding issues.
    *   Routine screening for [[hearing loss]].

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
