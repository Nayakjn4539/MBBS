---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 174
---


# Severe Combined Immunodeficiency (SCID)

### Definition and Overview
Severe combined immunodeficiency (SCID) is a profound, life-threatening primary immunodeficiency characterized by a complete failure of both [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] and [[humoral immunity]]. Patients with SCID lack functional [[T lymphocytes]] and [[B lymphocytes]], leaving them highly vulnerable to virtually all types of environmental pathogens. 

### Etiopathogenesis and Genetics
The pathogenesis of SCID involves genetic mutations that disrupt the normal proliferation, maturation, and survival of [[lymphocytes]]. It is categorized broadly into two inheritance patterns: X-linked recessive inheritance and autosomal recessive inheritance.

**1. Cytokine Receptor Defects**
*   **Inheritance:** Primarily an X-linked recessive disorder.
*   **Mechanism:** Caused by a mutation in the common gamma chain of various [[cytokine receptors]]. 
*   **Pathology:** Normal cytokine signaling is strictly necessary for the proliferation and proper maturation of [[B cells]] and [[T cells]]. Without this receptor subunit, lymphocyte development halts.

**2. Adenosine Deaminase (ADA) Deficiency**
*   **Inheritance:** Typically an autosomal recessive disorder.
*   **Mechanism:** [[Adenosine Deaminase Deficiency|Adenosine deaminase]] is an essential enzyme required to deaminate [[adenosine]] and deoxyadenosine so they can be safely excreted as waste products.
*   **Pathology:** In the absence of ADA, deoxyadenosine and its derivatives accumulate intracellularly. This buildup is highly toxic to lymphocytes, leading to their widespread death and subsequent immunodeficiency.

**3. MHC Class II Deficiency**
*   **Mechanism:** An inability to express MHC class II molecules on the surface of [[Antigen Presenting Cells|antigen-presenting cells]].
*   **Pathology:** MHC class II is fundamentally necessary for the activation of CD4+ helper T cells. Without helper T-cell activation, essential cytokine production and subsequent B-cell stimulation fail, leading to combined immunodeficiency.

> [!warning] Diagram Alert
> Flowchart demonstrating the blockage of common myeloid-lymphoid progenitors differentiating into mature T and B cells due to cytokine receptor defects and ADA deficiency

### Clinical Features
Due to the absence of adaptive immunity, SCID presents very early in infancy with severe, recurrent, and often atypical clinical signs:
*   Extreme susceptibility to a broad spectrum of pathogens, including bacterial infections, viral infections, fungal infections, and protozoal infections.
*   High vulnerability to [[AIDS#Opportunistic Infections|opportunistic infections]].
*   Adverse, potentially fatal reactions to live vaccines (e.g., oral polio, rotavirus, BCG).
*   Classic mucocutaneous presentations include severe, non-resolving diaper rash and intractable [[Candidiasis-Oral|oral candidiasis]] (thrush).
*   Failure to thrive and chronic diarrhea.

### Management and Treatment
SCID is considered a pediatric medical emergency. 
*   **Supportive Care:** Immediate and strict sterile isolation is required to protect the infant from ambient microorganisms (historically giving rise to the term "bubble baby").
*   **Definitive Therapy:** [[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (bone marrow transplant) is the definitive treatment needed to reconstitute a functional immune system. 

### Mnemonic
To remember the key etiologies and features of **SCID**, use the word **SCID**:
*   **S**evere infections (bacterial, viral, fungal, protozoal)
*   **C**ytokine receptor defect (common gamma chain mutation, X-linked)
*   **I**solation necessary ("bubble baby" syndrome)
*   **D**eaminase deficiency (Adenosine deaminase deficiency, autosomal recessive)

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
