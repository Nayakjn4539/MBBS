---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 474
---

### Hyper-IgM Syndrome

**Overview**
Hyper-IgM syndrome is a profound inborn error of immunity (primary immunodeficiency) characterized by a defect in immunoglobulin class switching. This results in an inability of the immune system to switch its production from [[IgM]] antibodies to other immunoglobulin isotypes (such as [[IgG]], [[IgA]], and [[IgE]]). 

**Etiology and Pathophysiology**
*   **Most Common Cause:** The syndrome can result from multiple genetic causes, but the most frequent is a **CD40 ligand defect** (CD40L deficiency). 
*   **Inheritance:** CD40L deficiency is typically an **X-linked disorder**, primarily affecting boys.
*   **Mechanism:** CD40 ligand is a T cell receptor that normally binds to the CD40 receptor present on the surface of [[B cells]]. This critical interaction enables B cell proliferation and **isotype switching**. 
*   Because of this defect, the B cells are unable to class-switch and thus cannot produce IgG, IgA, or IgE. 
*   Furthermore, the CD40 ligand has other vital roles in host defense beyond just stimulating B cells. Its absence leads to a broader [[cellular immunodeficiency]] (unlike isolated antibody deficiencies such as [[X-linked agammaglobulinemia]]).

**Immunological Profile**
*   **B cells:** Normal numbers of circulating B cells.
*   **IgM:** Normal or elevated levels of serum IgM.
*   **Other Immunoglobulins:** Markedly low or absent levels of serum IgG, IgA, and IgE.

**Clinical Features**
Children with Hyper-IgM syndrome present with a profound susceptibility to both opportunistic and standard infections due to the combined humoral and cellular defects.
*   **Opportunistic Infections:** There is a markedly increased susceptibility to organisms like ***[[HIV  AIDS|Pneumocystis jirovecii]]*** (often presenting as Pneumocystis pneumonia) and ***Cryptosporidium parvum***. Patients characteristically fail to clear pathogens such as *[[Cryptosporidium]]*.
*   **Autoimmunity:** Some patients may present with associated autoimmune disorders.

**Complications and Prognosis**
Even with optimal immunoglobulin replacement therapy, the prognosis for children with Hyper-IgM syndrome is much poorer than in simple antibody deficiencies due to severe complications arising from the T-cell defect:
*   **Hepatobiliary Disease:** Patients have a high risk of developing **sclerosing cholangitis** which can ultimately progress to **liver failure**. This is frequently a result of chronic biliary infection with *Cryptosporidium*.
*   **Malignancy:** There is an increased risk of developing **malignancy**, particularly abdominal malignancies.

**Management and Treatment**
*   **Immunoglobulin Replacement:** Essential for replacing the missing IgG to prevent typical bacterial infections, but it does not correct the underlying defect in [[cellular immunity]].
*   **Definitive Therapy:** **[[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT)** is considered the treatment of choice for this significant cellular immunodeficiency to provide a definitive cure and prevent long-term complications.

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
